"""Verify current preview file checksums and pixels from an isolated Blender run."""
from hashlib import sha256
import json
from pathlib import Path
import sys

from PIL import Image

def fingerprint(path):
    with Image.open(path) as im:
        return list(im.size), sha256(im.convert("RGBA").tobytes()).hexdigest()

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python display/verify-rendered.py REPLAY_DIR")
    root = Path(__file__).resolve().parents[1]
    proof = json.loads((root / "display/render-proof.json").read_text(encoding="utf-8"))
    for name, row in proof["views"].items():
        image = root / row["asset"]
        expected = (row["dimensions"], row["rgba_sha256"])
        if (sha256(image.read_bytes()).hexdigest() != row["asset_sha"]
                or fingerprint(image) != expected
                or fingerprint(Path(sys.argv[1]) / f"{name}.png") != expected):
            raise SystemExit(f"Preview verification failed: {name}")
        print(f"OK {name}")

if __name__ == "__main__":
    main()
