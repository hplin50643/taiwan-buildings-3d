from pathlib import Path
import hashlib,json,sys
from PIL import Image
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((P/'display'/'preview-proof.json').read_text())
assert len(m['views'])==10
for n,h in m['source_model_sha256'].items():
 assert sha((P/n).read_bytes())==h,n
for n,v in m['views'].items():
 for mode in ('thumbnail','lossless'):
  b=(P/v[mode]).read_bytes()
  assert sha(b)==v[mode+'_sha256'] and len(b)==v[mode+'_bytes'],n
 for q in [P/v['lossless']]+([Path(sys.argv[1])/n] if len(sys.argv)>1 else []):
  with Image.open(q) as i:
   assert list(i.size)==v['rgba_dimensions'] and sha(i.convert('RGBA').tobytes())==v['rgba_sha256'],n
print('10 exact full-size lossless WebP and original model bindings')
