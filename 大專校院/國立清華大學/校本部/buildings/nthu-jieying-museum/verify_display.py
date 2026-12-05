#!/usr/bin/env python3
"""Verify the currently published WebPs and, optionally, newly rendered PNGs."""
from pathlib import Path
from hashlib import sha256
from PIL import Image
import argparse,json
h=lambda b:sha256(b).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--replay',type=Path);a=p.parse_args()
R=a.root; idx=json.loads((R/'display/preview-proof.json').read_text()); historical=json.loads((R/'qa/clean-public-rebuild-validation.json').read_text())
source={v['file']:v['sha256'] for v in historical['previews']}
assert len(idx['views'])==len(source)==10 and {v['source_path'] for v in idx['views'].values()}==set(source)
for k,v in idx['model_sha256'].items():assert h((R/k).read_bytes())==v,k
out=[]
for name,v in idx['views'].items():
 old=v['source_path'];assert not (R/old).exists() and v['source_sha256']==source[old],old
 for path,data in v['files'].items():
  f=R/path; b=f.read_bytes();assert h(b)==data['sha256'] and len(b)==data['bytes'],path
  with Image.open(f) as im:
   assert im.format=='WEBP' and list(im.size)==data['size']
   if data['lossless']:assert h(im.convert('RGBA').tobytes())==v['source_rgba_sha256']
 row={'view':name,'current_webp_checked':True,'historical_source_sha256':source[old]}
 if a.replay:
  f=a.replay/old;assert h(f.read_bytes())==source[old] and len(f.read_bytes())==v['source_bytes'],old
  with Image.open(f) as im:
   assert im.format=='PNG' and list(im.size)==v['source_size'] and h(im.convert('RGBA').tobytes())==v['source_rgba_sha256'],old
  row.update({'newly_rendered_png_bytes_match_archived_source':True,'pixels_match_lossless_webp':True})
 out.append(row)
print(json.dumps({'preview_count':len(out),'previews':out},indent=2))
