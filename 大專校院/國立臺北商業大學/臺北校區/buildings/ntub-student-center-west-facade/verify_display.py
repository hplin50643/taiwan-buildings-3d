from pathlib import Path
from PIL import Image
import hashlib,json,sys
P=Path(__file__).resolve().parent
m=json.loads((P/'display/preview-proof.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
assert m['status']=='PASS' and len(m['views'])==10
for k,h in m['model_sha256'].items():assert sha((P/k).read_bytes())==h,k
for n,a in m['views'].items():
 for k in ('thumb','lossless'):
  f=P/a[k];assert f.stat().st_size==a[k+'_bytes'] and sha(f.read_bytes())==a[k+'_sha256'],n
 with Image.open(P/a['lossless']) as im:
  assert list(im.size)==a['pixels'] and sha(im.convert('RGBA').tobytes())==a['model_rgba_sha256'],n
 if len(sys.argv)>1:
  with Image.open(Path(sys.argv[1])/a['source']) as im:
   assert list(im.size)==a['pixels'] and sha(im.convert('RGBA').tobytes())==a['model_rgba_sha256'],n
print('Ten exact full-size WebP views and unchanged model/QA files')
