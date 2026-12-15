"""Compare current lossless WebP with the decoded RGBA of a local fresh render."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
PROOF = ROOT / "qa/lossless-preview-proof.json"

def digest(data):
    return hashlib.sha256(data).hexdigest()

def pixels(path, expected_format):
    with Image.open(path) as image:
        if image.format != expected_format:
            raise ValueError(f"Unexpected image format: {path}")
        return list(image.size), digest(image.convert("RGBA").tobytes())

def check_view(name, render=None):
    record = json.loads(PROOF.read_text())["views"][name]
    webp = ROOT / "previews" / (name + ".webp")
    data = webp.read_bytes()
    expected = (record["dimensions"], record["rgba_sha256"])
    if len(data) != record["webp_bytes"] or digest(data) != record["webp_sha256"]:
        raise ValueError(f"WebP file differs: {name}")
    if pixels(webp, "WEBP") != expected:
        raise ValueError(f"WebP pixels differ: {name}")
    if render is not None and pixels(render, "PNG") != expected:
        raise ValueError(f"Fresh render pixels differ: {name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    parser.add_argument("render", type=Path, nargs="?")
    args = parser.parse_args()
    check_view(args.name, args.render)
