from pathlib import Path
from PIL import Image
import hashlib,json,sys
P=Path(__file__).resolve().parent
d=json.loads((P/'display/preview-proof.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
for n,x in d['model_sha256'].items():assert sha((P/n).read_bytes())==x,n
for n,x in d['views'].items():
 for k in ('thumb','lossless'):
  b=(P/'display'/x[k]).read_bytes()
  assert len(b)==x[k+'_bytes'] and sha(b)==x[k+'_sha256'],n
 for f in [P/'display'/x['lossless']]+([Path(sys.argv[1])/x['source']] if len(sys.argv)>1 else []):
  with Image.open(f) as im:assert list(im.size)==x['pixels'] and sha(im.convert('RGBA').tobytes())==x['model_rgba_sha256'],n
print('10 lossless WebP views bound to unchanged current model')
