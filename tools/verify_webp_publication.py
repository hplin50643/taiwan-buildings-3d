#!/usr/bin/env python3
"""Verify the published WebP previews and optionally their pinned PNG sources."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess

from rebuild_webp_previews import read_webp


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "tools" / "webp-publication.json"
SHA256 = re.compile(r"[0-9a-f]{64}")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def relative_path(value):
    path = PurePosixPath(value)
    if (
        path.is_absolute()
        or not path.parts
        or ".." in path.parts
        or path.as_posix() != value
        or "\\" in value
        or ":" in value
        or any(ord(char) < 32 for char in value)
    ):
        raise ValueError(f"Invalid repository path: {value!r}")
    return path


def read_manifest(path):
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 1:
        raise ValueError("Unsupported WebP publication manifest version")
    original_commit = manifest["original_commit"]
    if not re.fullmatch(r"[0-9a-f]{40}", original_commit):
        raise ValueError("The PNG source commit must be a full Git object ID")
    images = manifest["images"]
    if not images:
        raise ValueError("The WebP publication manifest is empty")
    images_by_png = set()
    images_by_webp = set()
    for entry in images:
        png = relative_path(entry["png"])
        webp = relative_path(entry["webp"])
        if png.suffix.lower() != ".png" or webp.suffix.lower() != ".webp":
            raise ValueError(f"Invalid PNG and WebP pairing: {png} / {webp}")
        if png in images_by_png or webp in images_by_webp:
            raise ValueError(f"Duplicate image path in the manifest: {png} / {webp}")
        images_by_png.add(png)
        images_by_webp.add(webp)
        for key in ("png_sha256", "webp_sha256", "rgba_sha256"):
            if not SHA256.fullmatch(entry[key]):
                raise ValueError(f"{webp}: invalid {key}")
        if any(
            type(entry[key]) is not int or not 1 <= entry[key] <= 16383
            for key in ("width", "height")
        ):
            raise ValueError(f"{webp}: invalid dimensions")
    original_documents = manifest.get("original_documents", [])
    for entry in original_documents:
        relative_path(entry["path"])
        if not SHA256.fullmatch(entry["sha256"]):
            raise ValueError(f"{entry['path']}: invalid original document SHA-256")
    return original_commit, images, original_documents


def verify_webps(root, images):
    for entry in images:
        path = (root / entry["webp"]).resolve(strict=True)
        if not path.is_relative_to(root):
            raise ValueError(f"WebP path escapes the repository: {entry['webp']}")
        data = path.read_bytes()
        if sha256(data) != entry["webp_sha256"]:
            raise ValueError(f"{entry['webp']}: encoded WebP SHA-256 mismatch")
        image = read_webp(data)
        if image.size != (entry["width"], entry["height"]):
            raise ValueError(f"{entry['webp']}: dimensions changed")
        if sha256(image.rgba) != entry["rgba_sha256"]:
            raise ValueError(f"{entry['webp']}: decoded RGBA SHA-256 mismatch")


def verify_originals(root, commit, images, documents):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1")
    originals = [(entry["png"], entry["png_sha256"]) for entry in images]
    originals.extend((entry["path"], entry["sha256"]) for entry in documents)
    with subprocess.Popen(
        ["git", "cat-file", "--batch"],
        cwd=root,
        env=env,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
    ) as git:
        for path, expected in originals:
            name = commit + ":" + path
            git.stdin.write((name + "\n").encode("utf-8"))
            git.stdin.flush()
            header = git.stdout.readline().split()
            if len(header) != 3 or header[1] != b"blob":
                raise ValueError(f"{path}: source blob unavailable in {commit}")
            size = int(header[2])
            data = git.stdout.read(size)
            if len(data) != size or git.stdout.read(1) != b"\n":
                raise ValueError(f"{path}: incomplete source blob")
            if sha256(data) != expected:
                raise ValueError(f"{path}: pinned source SHA-256 mismatch")
        git.stdin.close()
        if git.wait() != 0:
            raise ValueError("Git failed to read the pinned PNG source commit")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--verify-originals",
        action="store_true",
        help="Also check the exact PNG bytes in the locally available pinned Git commit.",
    )
    args = parser.parse_args()
    try:
        commit, images, documents = read_manifest(args.manifest)
        root = args.root.resolve(strict=True)
        verify_webps(root, images)
        if args.verify_originals:
            verify_originals(root, commit, images, documents)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Verified {len(images)} published lossless WebP files.")
    if args.verify_originals:
        print(f"Verified {len(images)} original PNGs and {len(documents)} original documentation blobs in {commit}.")


if __name__ == "__main__":
    main()
