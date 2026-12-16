"""Validate current lossless WebP previews and the separately archived PNG evidence."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from shutil import copy2, copytree
from subprocess import run
from tempfile import TemporaryDirectory
import json
import os
import sys

from PIL import Image

ROOT = Path(__file__).resolve().parent
VIEWS = frozenset(("front", "front_elevation", "rear", "north_end", "south_elevation", "top", "canopy_detail"))


def require(value, message):
    if not value:
        raise SystemExit(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check_ledger(folder):
    for line in (folder / "SHA256SUMS").read_text().splitlines():
        digest_expected, name = line.split("  ", 1)
        require(digest(folder / name) == digest_expected, f"Current file SHA-256 mismatch: {name}")


def image_hash(file, fmt, size):
    raw = file.read_bytes()
    with Image.open(file) as img:
        require(img.format == fmt and img.size == tuple(size) and getattr(img, "n_frames", 1) == 1,
                f"Image format, dimensions or frame count mismatch: {file.name}")
        if fmt == "WEBP":
            require(raw[:4] == b"RIFF" and raw[8:16] == b"WEBPVP8L", f"Not lossless VP8L: {file.name}")
        return sha256(img.convert("RGBA").tobytes()).hexdigest()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--historical-previews", type=Path, required=True,
                        help="previews directory from the fixed historical PNG commit linked in display/README.md")
    parser.add_argument("--blender", default="blender", help="Blender 4.3.2 executable")
    args = parser.parse_args()
    archive = args.historical_previews.resolve()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    new = json.loads((ROOT / "display/full-size-webp-proof.json").read_text())
    require(set(new["views"]) == VIEWS, "Unexpected view set")
    require({p.stem for p in (ROOT / "previews").glob("*.webp")} == VIEWS, "Incomplete WebP set")
    require(not list((ROOT / "previews").glob("*.png")), "Legacy PNGs must stay outside the current package")
    check_ledger(ROOT)
    check_ledger(ROOT / "display")

    with TemporaryDirectory(prefix="ncku-grandstand-preview-") as path:
        scratch = Path(path)
        staged = scratch / "historical-check"
        copytree(ROOT, staged)
        fresh = scratch / "fresh"
        fresh.mkdir()
        for filename in ("mesh-data.npz", "editable-parts.json", "construction-parts.json"):
            copy2(ROOT / filename, fresh)

        for name, r in new["views"].items():
            png = archive / f"{name}.png"
            webp = ROOT / "previews" / f"{name}.webp"
            legacy_binding = json.loads((ROOT / "previews" / f"{name}.render.json").read_text())
            require(png.stat().st_size == r["original_bytes"] and
                    digest(png) == r["original_sha256"] == legacy_binding["png_sha256"],
                    f"Archived original byte digest mismatch: {name}")
            require(webp.stat().st_size == r["webp_bytes"] and digest(webp) == r["webp_sha256"],
                    f"Current WebP byte digest mismatch: {name}")
            require(image_hash(png, "PNG", r["size"]) ==
                    image_hash(webp, "WEBP", r["size"]) == r["rgba_sha256"],
                    f"Archived PNG and WebP RGBA differ: {name}")
            copy2(png, staged / "previews")

        run([sys.executable, str(staged / "verify_render_bindings.py")], cwd=staged, check=True, env=env)
        require((staged / "RENDER-BINDING-QA.json").read_bytes() ==
                (ROOT / "RENDER-BINDING-QA.json").read_bytes(), "Original PNG binding report changed")
        run([args.blender, "-b", "-t", "4", "--python-exit-code", "1",
             "--python", str(ROOT / "render_model.py"), "--", "--out", str(fresh)],
            cwd=fresh, check=True, env=env)
        for name, r in new["views"].items():
            require(image_hash(fresh / "previews" / f"{name}.png", "PNG", r["size"]) == r["rgba_sha256"],
                    f"Fresh model render differs from checked WebP: {name}")
    print("Seven WebP files, archived encoded PNGs, original bindings, and fresh RGBA renders verified.")


if __name__ == "__main__":
    main()
