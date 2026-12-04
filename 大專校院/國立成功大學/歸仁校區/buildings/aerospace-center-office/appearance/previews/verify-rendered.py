from hashlib import sha256
from pathlib import Path
from PIL import Image
import json
import sys

root = Path(__file__).resolve().parents[2]
proof = json.loads((root / 'appearance/previews/render-proof.json').read_text())
def fingerprint(file):
    with Image.open(file) as im:
        return (list(im.size), sha256(im.convert('RGBA').tobytes()).hexdigest())
for p, digest in proof['source_files'].items():
    assert sha256((root / p).read_bytes()).hexdigest() == digest, p
for n, v in proof['views'].items():
    a = root / 'appearance' / v['asset']
    b = root / 'appearance' / v['thumb']
    target = v['dimensions'], v['rgba_sha256']
    assert sha256(a.read_bytes()).hexdigest() == v['asset_sha'], n
    assert sha256(b.read_bytes()).hexdigest() == v['thumb_sha'], n
    assert fingerprint(a) == target == fingerprint(Path(sys.argv[1]) / v.get('legacy', v['asset'])), n
    print('OK', n)
