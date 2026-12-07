"""Verify dated render evidence and present WebP bytes; check an isolated replay."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--replay',type=Path);p.add_argument('--replay-front',type=Path);a=p.parse_args()
def sha(b):return hashlib.sha256(b).hexdigest()
def rgba(p,fmt):
 with Image.open(p) as im:
  assert im.format==fmt,p
  return list(im.size),sha(im.convert('RGBA').tobytes())
d=json.loads((A/'display/preview-proof.json').read_text())
for path,h in d['model_sha256'].items():assert sha((A/path).read_bytes())==h,path
for name,v in d['views'].items():
 source='previews/'+name+'.png';assert v['source_path']==source and not (A/source).exists(),source
 large='previews/'+name+'.webp';small='display/'+name+'-640.webp';assert set(v['files'])=={large,small}
 expected=(v['source_size'],v['source_rgba_sha256'])
 for path,x in v['files'].items():
  b=(A/path).read_bytes();assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and len(b)==x['bytes'] and sha(b)==x['sha256'],path
  wh,px=rgba(A/path,'WEBP');assert wh==x['size'],path
  if path==large:assert x['lossless'] and (wh,px)==expected,path
  else:assert not x['lossless'] and max(wh)==640,path
 if a.replay:assert rgba(a.replay/source,'PNG')==expected,source
 if a.replay_front and name=='front':assert rgba(a.replay_front,'PNG')==expected,'Reopened scene pixels differ from released WebP'
print(f"Verified {len(d['views'])} image pairs and source locks")

