from pathlib import Path
from PIL import Image
import hashlib,json,sys
P=Path(__file__).resolve().parent
m=json.loads((P/'display/preview-proof.json').read_text()); sha=lambda b:hashlib.sha256(b).hexdigest()
for n,h in (m['model_sha256']|m['input_qa']).items():assert sha((P/n).read_bytes())==h,n
for k,x in m['views'].items():
 for fk in ('thumb','lossless'):
  f=P/'display'/x[fk];assert f.stat().st_size==x[fk+'_bytes'] and sha(f.read_bytes())==x[fk+'_sha256'],k
 with Image.open(P/'display'/x['lossless']) as i:
  assert list(i.size)==x['pixels'] and sha(i.convert('RGBA').tobytes())==x['model_rgba_sha256'],k
 if len(sys.argv)>1:
  with Image.open(Path(sys.argv[1])/x['source']) as i:assert list(i.size)==x['pixels'] and sha(i.convert('RGBA').tobytes())==x['model_rgba_sha256'],k
print('10 exact full-size WebP displays and original geometry/checksum bindings')
