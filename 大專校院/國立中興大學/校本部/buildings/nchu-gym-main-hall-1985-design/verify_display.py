from pathlib import Path
from PIL import Image
import argparse,hashlib,json
P=Path(__file__).resolve().parent
M=json.loads((P/'display/preview-proof.json').read_text())
q=argparse.ArgumentParser();q.add_argument('--check-rendered',type=Path);a=q.parse_args()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for n,h in M['model_sha256'].items():assert sha(P/n)==h,n
for n,x in M['views'].items():
 for k in ('thumb','lossless'):
  p=P/'display'/x[k]
  if k=='thumb' and 'thumb_repo_path' in x:p=P.parents[4]/x['thumb_repo_path']
  assert sha(p)==x[k+'_sha256'] and p.stat().st_size==x[k+'_bytes']
 with Image.open(P/'display'/x['lossless']) as i:
  assert list(i.size)==x['pixels'] and hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()==x['model_rgba_sha256']
 if a.check_rendered:
  with Image.open(a.check_rendered/x['source']) as i:
   assert list(i.size)==x['pixels'] and hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()==x['model_rgba_sha256']
print('10 WebP views model and pixel bindings exact')


