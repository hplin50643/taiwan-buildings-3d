"""Check current gallery and isolated Blender renders against the manifest."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from PIL import Image

def fp(p):
    with Image.open(p) as im:
        return list(im.size), sha256(im.convert("RGBA").tobytes()).hexdigest()

if len(sys.argv) != 2:
    raise SystemExit("Usage: python display/verify-rendered.py REPLAY_DIR")
root = Path(__file__).resolve().parents[1]
proof = json.loads((root / "display/render-proof.json").read_text())
for f, h in proof["source_objects"].items():
    if sha256((root / f).read_bytes()).hexdigest() != h:
        raise SystemExit(f"Source checksum mismatch: {f}")
for n, v in proof["views"].items():
    a = root / v["asset"]
    t = root / "display" / v["thumb"]
    expected = (v["dimensions"], v["rgba_sha256"])
    if (sha256(a.read_bytes()).hexdigest() != v["asset_sha"]
        or sha256(t.read_bytes()).hexdigest() != v["thumb_sha"]
        or fp(a) != expected or fp(Path(sys.argv[1]) / f"{n}.png") != expected):
        raise SystemExit(f"Preview verification failed: {n}")
    print(f"OK {n}")
