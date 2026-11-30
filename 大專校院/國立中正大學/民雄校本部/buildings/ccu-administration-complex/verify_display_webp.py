"""Verify the published WebP previews and optionally independent Blender output."""
import argparse, hashlib, json
from pathlib import Path
from PIL import Image

def sha(b):
    return hashlib.sha256(b).hexdigest()

def match_file(path, tag):
    b = path.read_bytes()
    if (len(b), sha(b)) != tuple(tag):
        raise ValueError(f'Byte validation failed: {path}')

def verify(package, rerender=None):
    proof = json.loads((package / 'DISPLAY-PROOF.json').read_text())
    for name, tag in proof['bindings'].items():
        match_file(package / name, tag)
    for row in proof['views']:
        k = row['view']
        full = package / 'display' / (k + '.webp')
        small = package / 'display' / (k + '-640.webp')
        match_file(full, row['full'])
        match_file(small, row['thumb'])
        with Image.open(full) as im:
            rgba = im.convert('RGBA')
        if list(rgba.size) != row['dimensions'] or sha(rgba.tobytes()) != row['rgba_sha256']:
            raise ValueError(f'RGBA validation failed: {full}')
        if rerender is not None:
            with Image.open(rerender / 'appearance' / (k + '.png')) as im:
                other = im.convert('RGBA')
            if other.size != rgba.size or other.tobytes() != rgba.tobytes():
                raise ValueError(f'Independent render does not match: {k}')
        rgba.thumbnail((640, 640), Image.Resampling.LANCZOS)
        with Image.open(small) as im:
            if im.size != rgba.size or im.convert('RGBA').getchannel('A').tobytes() != rgba.getchannel('A').tobytes():
                raise ValueError(f'Thumbnail alpha validation failed: {small}')
    return len(proof['views'])

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--package', type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument('--rerender', type=Path)
    args = ap.parse_args()
    print(f'{verify(args.package, args.rerender)} display views verified')
