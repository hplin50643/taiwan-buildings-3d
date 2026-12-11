from pathlib import Path
from PIL import Image
import hashlib,json
P=Path(__file__).resolve().parent
M=json.loads((P/'display/preview-proof.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for n,h in M['model_sha256'].items():assert sha(P/n)==h,n
for n,x in M['views'].items():
 for key in ('thumb','lossless'):
  p=P/'display'/x[key]
  if key=='thumb' and 'thumb_repo_path' in x:
   p=P.parents[4]/x['thumb_repo_path']
  assert sha(p)==x[key+'_sha256'] and p.stat().st_size==x[key+'_bytes']
  with Image.open(p) as i:assert i.format=='WEBP' and list(i.size)==x['thumb_pixels' if key=='thumb' else 'pixels']
 with Image.open(P/'display'/x['lossless']) as i:
  assert list(i.size)==x['pixels'] and hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()==x['model_rgba_sha256']
manifest=json.loads((P/'MANIFEST.json').read_text())
for x in manifest['files']:
 f=P/x['file']
 assert f.stat().st_size==x['bytes'] and sha(f)==x['sha256']
print('10 WebP preview sets and model bindings exact')
