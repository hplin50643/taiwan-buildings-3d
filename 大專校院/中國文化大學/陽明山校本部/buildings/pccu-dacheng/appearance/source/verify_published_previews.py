"""Check current full-resolution WebP, or compare with fresh native PNG renders."""
import argparse, hashlib, json
from pathlib import Path
from PIL import Image

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--rerender',type=Path,help='Scratch directory containing Blender-generated PNG views')
args=parser.parse_args()
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'display/full-resolution-proof.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
for f in manifest['views']:
    target=root/f['full']
    data=target.read_bytes()
    assert data[12:16]==b'VP8L' and len(data)==f['full_bytes'] and sha(data)==f['full_sha256'],target
    with Image.open(target) as im:
        assert im.format=='WEBP' and list(im.size)==f['original_dimensions'],target
        rgba=im.convert('RGBA').tobytes()
    assert sha(rgba)==f['original_rgba_sha256'],target
    if args.rerender:
        native=args.rerender/Path(f['original']).name
        assert sha(native.read_bytes())==f['sha256'],native
        with Image.open(native) as im:
            assert list(im.size)==f['original_dimensions'] and im.convert('RGBA').tobytes()==rgba,native
print('PASS: four published full-resolution WebP views', '(fresh PNG match)' if args.rerender else '')
