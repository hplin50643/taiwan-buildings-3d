"""Verify current lossless WebP previews, with optional independent native render."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from PIL import Image

ROOT = Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(ok, label):
    if not ok:
        raise SystemExit(f"Preview verification failed: {label}")

def check_pixels(path, record):
    with Image.open(path) as image:
        require(list(image.size) == record["size"], f"{path}: dimensions")
        require(digest(image.convert("RGBA").tobytes()) == record["rgba_sha256"], f"{path}: RGBA")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rebuild", action="store_true", help="Render native PNGs in an isolated temporary directory")
    args = parser.parse_args()
    proof = json.loads((ROOT / "qa/webp-preview-proof.json").read_text(encoding="utf-8"))
    for filename, recorded in proof["model_input_sha256"].items():
        require(digest((ROOT / filename).read_bytes()) == recorded, f"{filename}: SHA-256")
    for image in proof["images"]:
        file = ROOT / image["webp"]
        data = file.read_bytes()
        require(len(data) == image["webp_bytes"] and digest(data) == image["webp_sha256"], f"{file}: file SHA-256 and size")
        require(data[:4] == b"RIFF" and data[8:16] == b"WEBPVP8L", f"{file}: lossless WebP")
        check_pixels(file, image)
    if args.rebuild:
        with tempfile.TemporaryDirectory(prefix="nuk-humanities-c-previews-") as scratch:
            out = Path(scratch)
            for name in ("mesh-data.npz", "editable-parts.json", "construction-parts.json"):
                shutil.copyfile(ROOT / name, out / name)
            subprocess.run(["blender", "-b", "-t", "4", "--python-exit-code", "1", "--python",
                            str(ROOT / "render_model.py"), "--", "--out", scratch], check=True, cwd=out)
            for image in proof["images"]:
                check_pixels(out / image["png"], image)
    print(f"Verified {len(proof['images'])} lossless full-resolution previews" + (" and fresh render." if args.rebuild else "."))

if __name__ == "__main__":
    main()
