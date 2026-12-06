"""Verify rendered outputs, current model inputs, and optional same-configuration replay."""
import argparse,hashlib,json,re
from pathlib import Path
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--replay',type=Path);a=p.parse_args()
R=a.root
def h(b):return hashlib.sha256(b).hexdigest()
q=json.loads((R/'display/preview-proof.json').read_text())
C=q['camera'];assert C['current_3mf_and_blend_match'] and C['historical_npz_to_current_blend_indices']==[637,652,759,774,881,896]
for f,v in C['model_sha256'].items():assert h((R/f).read_bytes())==v,f
assert set(q['views'])==set(C['views'])=={'front','rear','elevation','left','right','top','band-undersides-detail'}
def pixel(im):return h(im.convert('RGBA').tobytes())
for n,v in q['views'].items():
 assert re.fullmatch('[0-9a-f]{64}',v['archive_sha256']) and not (R/v['archive_path']).is_file()
 assert set(v['files'])=={'display/'+n+'-640.webp','previews/'+n+'.webp'}
 for f,row in v['files'].items():
  b=(R/f).read_bytes(); assert len(b)==row['bytes'] and h(b)==row['sha256'] and b[:4]==b'RIFF' and b[8:12]==b'WEBP',f
  with Image.open(R/f) as im:
   assert im.format=='WEBP' and list(im.size)==row['size'],f
   if row['lossless']:assert row['size']==v['size'] and pixel(im)==v['current_rgba_sha256'],f
 if a.replay:
  with Image.open(a.replay/v['replay_png']) as im:assert im.format=='PNG' and list(im.size)==v['size'] and pixel(im)==v['current_rgba_sha256'],n
print('Verified 7 current WebP views, 7 thumbnails and exact model inputs.')

