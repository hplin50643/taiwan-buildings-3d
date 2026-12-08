from pathlib import Path
import json,hashlib,argparse
from PIL import Image
def h(b):return hashlib.sha256(b).hexdigest()
def rgba(p):
    with Image.open(p) as im: return im.convert('RGBA')
def verify(folder,renders=None):
    proof=json.loads((folder/'DISPLAY-WEBP.json').read_text())
    for name,expected in proof['source_model'].items():
        if h((folder/name).read_bytes())!=expected: raise ValueError(f"Model digest mismatch: {name}")
    for v in proof['files']:
        for key in ('full','thumb'):
            if h((folder/v[key]).read_bytes())!=v[key+'_sha256']: raise ValueError(f"File digest mismatch: {v[key]}")
        im=rgba(folder/v['full'])
        if list(im.size)!=v['dimensions'] or h(im.tobytes())!=v['rgba_sha256']: raise ValueError(f"Pixel mismatch: {v['source']}")
        if renders is not None:
            src=rgba(renders/v['source'])
            if src.size!=im.size or src.tobytes()!=im.tobytes(): raise ValueError(f"Re-render mismatch: {v['source']}")
            src.thumbnail((640,640), Image.Resampling.LANCZOS)
            thumb=rgba(folder/v['thumb'])
            if src.size!=thumb.size or src.getchannel('A').tobytes()!=thumb.getchannel('A').tobytes(): raise ValueError(f"Thumbnail alpha mismatch: {v['source']}")
    return len(proof['files'])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--renders',type=Path)
    o=p.parse_args()
    print(f"Verified {verify(Path(__file__).resolve().parent,o.renders)} full WebP / thumbnail pairs.")

