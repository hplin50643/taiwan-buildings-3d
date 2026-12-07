"""Verify current WebP and optional re-rendered originals of the current views."""
import argparse,hashlib,json
from pathlib import Path
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--replay',type=Path);a=p.parse_args();R=a.root
def h(b):return hashlib.sha256(b).hexdigest()
d=json.loads((R/'display/preview-proof.json').read_text())
for p,q in d['model_sha256'].items():assert h((R/p).read_bytes())==q,p
assert set(d['views']) in tuple({'front','rear','elevation','side','top','back-elevation','underside'}|t for t in ({'right','cap-front','cap-rear'},{'left','band-front','band-rear'},{'right','roof-front','roof-rear'}))
for name,v in d['views'].items():
 f=v['source_path'];assert f=='previews/'+name+'.png' and not (R/f).exists(),f
 assert set(v['files'])=={'previews/'+name+'.webp','display/'+name+'-640.webp'}
 for p,m in v['files'].items():
  g=R/p;b=g.read_bytes();assert len(b)==m['bytes'] and b[:4]==b'RIFF' and b[8:12]==b'WEBP' and h(b)==m['sha256'],p
  with Image.open(g) as im:
   assert im.format=='WEBP' and list(im.size)==m['size'],p
   if m['lossless']:assert h(im.convert('RGBA').tobytes())==v['source_rgba_sha256'],p
 if a.replay:
  with Image.open(a.replay/f) as im: assert im.format=='PNG' and list(im.size)==v['source_size'] and h(im.convert('RGBA').tobytes())==v['source_rgba_sha256'],f
print('Lossless WebP views, thumbnails and current model locks verified.')

