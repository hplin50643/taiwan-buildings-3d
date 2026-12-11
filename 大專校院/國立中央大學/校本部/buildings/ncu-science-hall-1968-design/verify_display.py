from pathlib import Path
from PIL import Image
import argparse, hashlib, json

p = argparse.ArgumentParser()
p.add_argument('--rerenders', type=Path)
args = p.parse_args()
base = Path(__file__).resolve().parent / 'display'
views = json.loads((base / 'preview-proof.json').read_text())['views']
assert len(views) == 10
sha = lambda b: hashlib.sha256(b).hexdigest()
for name, v in views.items():
    for key, dim in (('lossless', v['size']), ('thumb', v['thumb_size'])):
        f = base / v[key]
        im = Image.open(f)
        assert im.format == 'WEBP' and list(im.size) == dim, name
        assert sha(f.read_bytes()) == v[key + '_file']['sha256'], name
        rgba = im.convert('RGBA')
        assert rgba.getchannel('A').getextrema() == (255, 255), name
        if key == 'lossless':
            assert sha(rgba.tobytes()) == v['rgba_sha256'], name
    if args.rerenders:
        fresh = Image.open(args.rerenders / name).convert('RGBA')
        assert list(fresh.size) == v['size'], name
        assert sha(fresh.tobytes()) == v['rgba_sha256'], name
print(f'Checked {len(views)} display views; rerenders checked: {args.rerenders is not None}')
