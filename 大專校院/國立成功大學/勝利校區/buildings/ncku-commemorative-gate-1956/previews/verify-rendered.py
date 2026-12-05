from hashlib import sha256
from pathlib import Path
from PIL import Image
import json
import sys

def fingerprint(path):
    with Image.open(path) as im:
        return list(im.size), sha256(im.convert('RGBA').tobytes()).hexdigest()

root = Path(__file__).resolve().parents[1]
proof = json.loads((root / 'previews/render-proof.json').read_text())
for path, digest in proof['source_objects'].items():
    assert sha256((root / path).read_bytes()).hexdigest() == digest, path
for name, v in proof['views'].items():
    asset = root / v['asset']
    thumb = asset.parent / v['thumb']
    want = (v['dimensions'], v['rgba_sha256'])
    assert sha256(asset.read_bytes()).hexdigest() == v['asset_sha'], name
    assert sha256(thumb.read_bytes()).hexdigest() == v['thumb_sha'], name
    assert fingerprint(asset) == want == fingerprint(Path(sys.argv[1]) / v.get('legacy', v['asset'])), name
    print('OK', name)
