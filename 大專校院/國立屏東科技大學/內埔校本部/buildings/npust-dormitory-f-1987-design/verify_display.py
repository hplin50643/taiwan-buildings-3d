from pathlib import Path
import hashlib, json
from PIL import Image
R=Path(__file__).resolve().parent
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
proof=json.loads((R/'display/preview-proof.json').read_text())
for path,h in proof['model_sha256'].items():assert sha(R/path)==h,path
for n,x in proof['views'].items():
 for k in ('lossless','thumbnail'):assert sha(R/x[k])==x[k+'_sha256'],x[k]
 with Image.open(R/x['lossless']) as im:
  assert list(im.size)==x['dimensions'] and hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()==x['rgba_sha256'],n
 with Image.open(R/x['thumbnail']) as im:assert im.size==(640,480),n
print(f"{len(proof['views'])} exact full-size lossless WebP and unchanged model/QA files verified")
