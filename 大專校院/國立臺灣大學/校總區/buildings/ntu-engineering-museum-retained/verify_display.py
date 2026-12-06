from pathlib import Path
from hashlib import sha256
import argparse,json
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--replay',type=Path);a=p.parse_args(); r=a.root
sha=lambda b:sha256(b).hexdigest()
d=json.loads((r/'display/preview-proof.json').read_text())
assert set(d['views'])=={'front','rear','top','elevation'}
for n,h in d['model_sha256'].items():assert sha((r/n).read_bytes())==h,n
for n,v in d['views'].items():
 p=f'appearance/previews/{n}.png';assert v['source_path']==p and not (r/p).exists(),p
 if a.replay:
  with Image.open(a.replay/p) as im:assert list(im.size)==v['source_size'] and sha(im.convert('RGBA').tobytes())==v['source_rgba_sha256'],p
 full=f'appearance/previews/{n}.webp';thumb=f'display/{n}-640.webp'
 assert set(v['files'])=={full,thumb}
 for f,x in v['files'].items():
  b=(r/f).read_bytes();assert x['lossless']==(f==full) and len(b)==x['bytes'] and sha(b)==x['sha256'],f
  with Image.open(r/f) as im:
   assert im.format=='WEBP' and list(im.size)==x['size'],f
   if f==full:assert list(im.size)==v['source_size'] and sha(im.convert('RGBA').tobytes())==v['source_rgba_sha256'],f
print('PASS: four full WebP pixel locks, four thumbnail file locks and model locks')
