#!/usr/bin/env python3
"""Verify the published WebP previews and optionally their pinned PNG sources."""

import argparse
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess

from rebuild_webp_previews import read_png, read_webp


ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = PurePosixPath("tools/webp-publication.json")
SHA256 = re.compile(r"[0-9a-f]{64}")
GIT_ENV = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")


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


def read_manifest(data):
    manifest = json.loads(data)
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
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


def read_file(root, name):
    path = (root / relative_path(name)).resolve(strict=True)
    if not path.is_relative_to(root):
        raise ValueError(f"Publication path escapes the repository: {name}")
    return path.read_bytes()


def verify_webps(read, images):
    for entry in images:
        path = entry["webp"]
        data = read(path)
        if sha256(data) != entry["webp_sha256"]:
            raise ValueError(f"{path}: encoded WebP SHA-256 mismatch")
        try:
            image = read_webp(data)
        except (OSError, ValueError) as error:
            raise ValueError(f"{path}: {error}") from error
        if image.size != (entry["width"], entry["height"]):
            raise ValueError(f"{path}: dimensions changed")
        if sha256(image.rgba) != entry["rgba_sha256"]:
            raise ValueError(f"{path}: decoded RGBA SHA-256 mismatch")


def git_output(root, *args):
    result = subprocess.run(
        ["git", *args], cwd=root, env=GIT_ENV, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    if result.returncode != 0:
        raise ValueError(result.stderr.decode("utf-8", errors="replace").strip() or "Git could not read the publication")
    return result.stdout


def require_git_root(root):
    top = Path(git_output(root, "rev-parse", "--show-toplevel").decode("utf-8").rstrip("\r\n"))
    if top.resolve() != root:
        raise ValueError("Git publication snapshots must be verified from the repository root")


def git_paths(root, ref=None):
    require_git_root(root)
    if ref is None:
        records = git_output(root, "ls-files", "--stage", "-z")
    else:
        commit = git_output(root, "rev-parse", "--verify", "--end-of-options", f"{ref}^{{commit}}").strip().decode("ascii")
        records = git_output(root, "ls-tree", "-r", "-z", "--full-tree", commit)
    paths = {}
    for record in records.split(b"\0"):
        if not record:
            continue
        metadata, name = record.split(b"\t", 1)
        mode, second, third = metadata.split()
        path = name.decode("utf-8", errors="surrogateescape")
        if ref is None and third != b"0":
            raise ValueError(f"Unmerged Git index entry: {path!r}")
        oid = second if ref is None else third
        paths[path] = oid.decode("ascii") if mode in (b"100644", b"100755") else None
    return paths


def require_png_free(paths, location):
    pngs = sorted(path for path in paths if path.lower().endswith(".png"))
    if pngs:
        raise ValueError(f"{location} contains {len(pngs)} PNG path(s), including {pngs[0]!r}")


def filesystem_paths(root):
    def on_error(error):
        raise error

    for folder, directories, files in os.walk(root, onerror=on_error):
        if ".git" in directories:
            directories.remove(".git")
        for name in files:
            yield (Path(folder) / name).relative_to(root).as_posix()


@contextmanager
def git_blobs(root):
    with subprocess.Popen(
        ["git", "cat-file", "--batch"],
        cwd=root,
        env=GIT_ENV,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
    ) as git:
        def read(name):
            git.stdin.write((name + "\n").encode("utf-8"))
            git.stdin.flush()
            header = git.stdout.readline().split()
            if len(header) != 3 or header[1] != b"blob":
                raise ValueError(f"Git blob unavailable: {name}")
            size = int(header[2])
            data = git.stdout.read(size)
            if len(data) != size or git.stdout.read(1) != b"\n":
                raise ValueError(f"Incomplete Git blob: {name}")
            return data

        try:
            yield read
        except BaseException:
            git.kill()
            raise
        else:
            git.stdin.close()
            if git.wait() != 0:
                raise ValueError("Git failed to read publication blobs")


def verify_originals(root, commit, images, documents):
    require_git_root(root)
    with git_blobs(root) as read:
        for entry in images:
            path = entry["png"]
            data = read(f"{commit}:{path}")
            if sha256(data) != entry["png_sha256"]:
                raise ValueError(f"{path}: pinned source SHA-256 mismatch")
            try:
                original = read_png(data)
            except (OSError, ValueError) as error:
                raise ValueError(f"{path}: {error}") from error
            if original.size != (entry["width"], entry["height"]):
                raise ValueError(f"{path}: pinned PNG dimensions differ from the WebP")
            if sha256(original.rgba) != entry["rgba_sha256"]:
                raise ValueError(f"{path}: pinned PNG decoded RGBA differs from the WebP")
        for entry in documents:
            path = entry["path"]
            if sha256(read(f"{commit}:{path}")) != entry["sha256"]:
                raise ValueError(f"{path}: pinned source SHA-256 mismatch")


def package_entries(manifest, package):
    commit, images, documents = read_manifest(manifest)
    if package is not None:
        prefix = relative_path(package)
        images = [entry for entry in images if prefix in PurePosixPath(entry["webp"]).parents]
        documents = [entry for entry in documents if prefix in PurePosixPath(entry["path"]).parents]
        if not images:
            raise ValueError(f"No published WebP files in package {prefix}")
    return commit, images, documents


def verify_publication(root, manifest, *, allow_legacy_png=False, git_index=False, git_ref=None, package=None):
    if not git_index and git_ref is None:
        if not allow_legacy_png:
            require_png_free(filesystem_paths(root), "Publication directory")
            if (root / ".git").exists():
                require_png_free(git_paths(root), "Git index")
        data = manifest.read_bytes() if manifest is not None else read_file(root, MANIFEST_PATH.as_posix())
        commit, images, documents = package_entries(data, package)
        verify_webps(lambda name: read_file(root, name), images)
        return commit, images, documents

    paths = git_paths(root, git_ref)
    location = "Git index" if git_index else f"Git commit {git_ref!r}"
    if not allow_legacy_png:
        require_png_free(paths, location)
    manifest_path = manifest.absolute().relative_to(root).as_posix() if manifest is not None else MANIFEST_PATH.as_posix()
    with git_blobs(root) as read_blob:
        def read(name):
            oid = paths.get(name)
            if oid is None:
                raise ValueError(f"{location}: expected a file at {name}")
            return read_blob(oid)

        commit, images, documents = package_entries(read(manifest_path), package)
        verify_webps(read, images)
    return commit, images, documents


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--manifest", type=Path, help=f"Manifest path, default: <root>/{MANIFEST_PATH}")
    parser.add_argument("--package", help="Verify manifest files under this repository-relative package directory")
    snapshot = parser.add_mutually_exclusive_group()
    snapshot.add_argument("--git-index", action="store_true", help="Verify staged paths and their exact Git blobs")
    snapshot.add_argument("--git-ref", help="Verify paths and exact Git blobs at a named commit")
    parser.add_argument("--allow-legacy-png", action="store_true", help="Preflight a previous snapshot that still tracks PNG originals")
    parser.add_argument(
        "--verify-originals",
        action="store_true",
        help="Also verify pinned PNG bytes, independently decoded RGBA, and original documents",
    )
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        commit, images, documents = verify_publication(
            root, args.manifest, allow_legacy_png=args.allow_legacy_png,
            git_index=args.git_index, git_ref=args.git_ref, package=args.package,
        )
        if args.verify_originals:
            verify_originals(root, commit, images, documents)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Verified {len(images)} published lossless WebP files.")
    if args.verify_originals:
        print(f"Verified {len(images)} original PNG byte and pixel checks and {len(documents)} documentation blobs in {commit}.")


if __name__ == "__main__":
    main()
