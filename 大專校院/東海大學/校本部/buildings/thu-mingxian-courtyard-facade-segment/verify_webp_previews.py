"""Check the distributed previews and optionally render a fresh independent reference."""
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
        raise SystemExit(f"Check failed: {label}")

def pixels(path, row):
    with Image.open(path) as image:
        require(list(image.size) == row["dimensions"], f"{path}: size")
        require(digest(image.convert("RGBA").tobytes()) == row["rgba_sha256"], f"{path}: RGBA")

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--rebuild", action="store_true", help="Render in an isolated temporary folder")
    mode = cli.parse_args()
    proof = json.loads((ROOT / "webp-preview-proof.json").read_text(encoding="utf-8"))
    for file, expected in proof["inputs"].items():
        require(digest((ROOT / file).read_bytes()) == expected, f"{file}: SHA-256")
    for row in proof["images"]:
        file = ROOT / row["webp"]
        data = file.read_bytes()
        require(data[:4] == b"RIFF" and data[8:16] == b"WEBPVP8L", f"{file}: lossless WebP")
        require(digest(data) == row["webp_sha256"] and len(data) == row["webp_size"], f"{file}: file signature")
        pixels(file, row)
    if mode.rebuild:
        with tempfile.TemporaryDirectory(prefix="thu-mingxian-previews-") as tmp:
            out = Path(tmp)
            for name in ("mesh-data.npz", "editable-parts.json", "construction-parts.json"):
                shutil.copyfile(ROOT / name, out / name)
            subprocess.run(["blender", "-b", "-t", "4", "--python-exit-code", "1", "--python",
                            str(ROOT / "render_model.py"), "--", "--out", tmp], check=True, cwd=out)
            for row in proof["images"]:
                pixels(out / row["png"], row)
    print(f"Verified {len(proof['images'])} lossless full-resolution previews" +
          (" against fresh Blender renders." if mode.rebuild else "."))

if __name__ == "__main__":
    main()
