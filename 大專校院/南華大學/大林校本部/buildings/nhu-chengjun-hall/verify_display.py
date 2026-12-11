from pathlib import Path
from PIL import Image
import hashlib,json,sys
p=Path(__file__).resolve().parent
m=json.loads((p/'display/preview-proof.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
for n,h in m['models_and_inputs_sha256'].items(): assert sha((p/n).read_bytes())==h,n
for n,x in m['views'].items():
 for k in ('thumb','lossless'):
  b=(p/x[k]).read_bytes()
  assert len(b)==x[k+'_bytes'] and sha(b)==x[k+'_sha256'],(n,k)
 paths=[p/x['lossless']]+([Path(sys.argv[1])/n] if len(sys.argv)>1 else [])
 for f in paths:
  with Image.open(f) as i: assert list(i.size)==x['size'] and sha(i.convert('RGBA').tobytes())==x['rgba_sha256'],f
print('Verified',len(m['views']),'lossless WebP displays and unchanged model files')
