import hashlib,json,sys
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((P/'display/preview-proof.json').read_text())
for k,h in m['model_sha256'].items(): assert sha((P/k).read_bytes())==h,k
for v,x in m['views'].items():
 for k in ('thumb','lossless'):
  b=(P/x[k]).read_bytes();assert len(b)==x[k+'_bytes'] and sha(b)==x[k+'_sha256'],(v,k)
 for f in [P/x['lossless']]+([Path(sys.argv[1])/x['source']] if len(sys.argv)>1 else []):
  with Image.open(f) as i:assert list(i.size)==x['size'] and sha(i.convert('RGBA').tobytes())==x['rgba_sha256'],f
print(f"{len(m['views'])} full-size lossless WebP and model bindings validated")
