"""Verify a fresh PNG render against its published lossless WebP and recorded RGBA."""
from hashlib import sha256
from pathlib import Path
import json

from PIL import Image

def compare_view(package, view, render):
    display = Path(package) / "display"
    record = json.loads((display / "render-proof.json").read_text())["views"][view]
    full, thumb = (display / record[k] for k in ("full", "thumb"))
    for asset, key in ((full, "full_sha256"), (thumb, "thumb_sha256")):
        if sha256(asset.read_bytes()).hexdigest() != record[key]:
            raise ValueError(f"{view}: {asset.name} file SHA-256 mismatch")
    with Image.open(full) as image, Image.open(render) as fresh:
        current, replay = image.convert("RGBA"), fresh.convert("RGBA")
        if image.format != "WEBP" or current.size != (1200, 1200) or current.size != replay.size:
            raise ValueError(f"{view}: unexpected image format or dimensions")
        pixels = current.tobytes()
        digest = sha256(pixels).hexdigest()
        if digest != record["rgba_sha256"] or pixels != replay.tobytes():
            raise ValueError(f"{view}: decoded RGBA mismatch")
    return digest

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("view")
    parser.add_argument("render", type=Path)
    args = parser.parse_args()
    print(f"{args.view}: RGBA {compare_view(args.package, args.view, args.render)}")
