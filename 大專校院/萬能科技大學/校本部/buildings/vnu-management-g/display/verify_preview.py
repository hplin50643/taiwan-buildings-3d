"""Verify current Management Building WebP pixels, optionally against re-rendered PNGs."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from PIL import Image

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--render-dir', type=Path, help='Temporary directory produced by render_current_preview.py')
args = parser.parse_args()
display = Path(__file__).resolve().parent
model = display.parent
sha = lambda p: sha256(p.read_bytes()).hexdigest()
proof = json.loads((display / 'render-proof.json').read_text())
assert sha(model / proof['model']['path']) == proof['model']['sha256']
for view in proof['captures']:
    path = model / view['full_webp']
    assert sha(path) == view['full_webp_sha256'], path
    with Image.open(path) as im:
        assert im.format == 'WEBP' and list(im.size) == view['image_size'], path
        rgba = im.convert('RGBA').tobytes()
        assert sha256(rgba).hexdigest() == view['rgba_sha256'], path
        if args.render_dir:
            with Image.open(args.render_dir / view['rendered_png_basename']) as ref:
                assert ref.size == im.size and ref.convert('RGBA').tobytes() == rgba, path
    print(path.name, 'OK')
