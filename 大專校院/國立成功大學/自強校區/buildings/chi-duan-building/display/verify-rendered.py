"""Compare isolated Blender renders to the published full-size previews."""
import hashlib
import json
from pathlib import Path
import sys

from PIL import Image


def fingerprint(path):
    with Image.open(path) as image:
        return list(image.size), hashlib.sha256(image.convert("RGBA").tobytes()).hexdigest()


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python display/verify-rendered.py REPLAY_DIR")
    root = Path(__file__).resolve().parents[1]
    proof = json.loads((root / "display/render-proof.json").read_text(encoding="utf-8"))
    replay_dir = Path(sys.argv[1])
    for name, view in proof["views"].items():
        asset = root / view["asset"]
        expected = (view["dimensions"], view["rgba_sha256"])
        if (hashlib.sha256(asset.read_bytes()).hexdigest() != view["asset_sha"]
                or fingerprint(asset) != expected
                or fingerprint(replay_dir / f"{name}.png") != expected):
            raise SystemExit(f"Preview verification failed: {name}")
        print(f"OK {name}")


if __name__ == "__main__":
    main()
