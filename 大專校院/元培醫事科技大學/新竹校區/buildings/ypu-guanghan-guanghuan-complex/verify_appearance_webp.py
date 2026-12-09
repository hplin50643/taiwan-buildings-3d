from pathlib import Path
import argparse, hashlib, json
from PIL import Image
root = Path(__file__).resolve().parent
def sha(data):
    return hashlib.sha256(data).hexdigest()
def need(test, label):
    if not test:
        raise ValueError(label)
def rgba(path):
    with Image.open(path) as im:
        return im.convert('RGBA')
parser = argparse.ArgumentParser(description='Verify WebP file hashes and pixel identity against optional clean Blender renders.')
parser.add_argument('--renders', type=Path, help='Directory containing the seven newly rebuilt PNG files.')
a = parser.parse_args()
v = json.loads((root/'appearance/webp-manifest.json').read_text(encoding='utf-8'))['views']
need(len(v) == len({x['view'] for x in v}) == 7, 'distinct view count')
for x in v:
    for k in ('webp', 'thumbnail'):
        f = root/x[k]
        need(sha(f.read_bytes()) == x[k+'_sha256'], str(f))
    image, thumb = rgba(root/x['webp']), rgba(root/x['thumbnail'])
    need(list(image.size) == x['size'] and sha(image.tobytes()) == x['rgba_sha256'], x['view']+' full size')
    need(thumb.size == (640, 569), x['view']+' thumbnail size')
    need(thumb.getchannel('A').tobytes() == image.resize(thumb.size, Image.Resampling.LANCZOS).getchannel('A').tobytes(), x['view']+' alpha')
    if a.renders is not None:
        out = rgba(a.renders/Path(x['original']).name)
        need(out.size == image.size and sha(out.tobytes()) == x['rgba_sha256'], x['view']+' independent render')
print(f'Verified {len(v)} WebP pairs'+(' and independent renders' if a.renders else ''))
