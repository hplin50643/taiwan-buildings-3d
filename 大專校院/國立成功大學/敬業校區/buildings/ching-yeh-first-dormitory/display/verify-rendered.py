from hashlib import sha256
from pathlib import Path
from PIL import Image
import json
import sys

def fingerprint(path):
    with Image.open(path) as i:
        return list(i.size), sha256(i.convert('RGBA').tobytes()).hexdigest()

if len(sys.argv) != 2:
    raise SystemExit('Usage: python display/verify-rendered.py REPLAY_DIR')
root = Path(__file__).resolve().parents[1]
proof = json.loads((root / 'display/render-proof.json').read_text())
for path, digest in proof['source_objects'].items():
    if sha256((root / path).read_bytes()).hexdigest() != digest:
        raise SystemExit(f'Source hash mismatch: {path}')
for name, v in proof['views'].items():
    a = root / v['asset']
    thumb = root / 'display' / v['thumb']
    wanted = (v['dimensions'], v['rgba_sha256'])
    if (sha256(a.read_bytes()).hexdigest() != v['asset_sha']
        or sha256(thumb.read_bytes()).hexdigest() != v['thumb_sha']
        or fingerprint(a) != wanted
        or fingerprint(Path(sys.argv[1]) / (name + '.png')) != wanted):
        raise SystemExit(f'Preview mismatch: {name}')
    print('OK', name)
