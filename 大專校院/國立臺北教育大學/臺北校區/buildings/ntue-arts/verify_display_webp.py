import argparse, hashlib, json
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
def require(a,msg):
    if not a:raise ValueError(msg)
def rgba(p):
    with Image.open(p) as im:return im.convert('RGBA')
parser=argparse.ArgumentParser(description='Verify current WebP pairs and optionally match clean PNG reconstruction.')
parser.add_argument('--renders',type=Path)
a=parser.parse_args()
proof=json.loads((root/'DISPLAY-WEBP.json').read_text(encoding='utf-8'))
for name,expected in proof['model'].items():require(sha((root/name).read_bytes())==expected,name)
views=proof['views']
require(len(views)==len({v['view'] for v in views})==7,'distinct view count')
for v in views:
    f=root/v['full']; t=root/v['thumb']; n=v['view']
    require(sha(f.read_bytes())==v['full_sha256'] and sha(t.read_bytes())==v['thumb_sha256'],n+' WebP bytes')
    im=rgba(f);thumb=rgba(t)
    require(list(im.size)==v['size'] and sha(im.tobytes())==v['rgba_sha256'],n+' main RGBA')
    require(thumb.size==(640,569) and thumb.getchannel('A').tobytes()==im.resize(thumb.size,Image.Resampling.LANCZOS).getchannel('A').tobytes(),n+' thumb geometry and alpha')
    if a.renders is not None:
        x=rgba(a.renders/Path(v['source']).name)
        require(x.size==im.size and sha(x.tobytes())==v['rgba_sha256'],n+' clean reconstruction')
print(f'Verified {len(views)} WebP pairs'+(' with clean reconstruction' if a.renders else ''))





