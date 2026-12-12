from pathlib import Path
from PIL import Image
import hashlib,json,sys
P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
meta=json.loads((P/'display/preview-proof.json').read_text())
for n,h in meta['unchanged_model'].items():assert sha((P/n).read_bytes())==h,n
for v in meta['views']:
 full=P/v['lossless_webp']; small=P/v['thumbnail_webp']
 for f,k in ((full,'lossless'),(small,'thumbnail')):
  assert f.stat().st_size==v[k+'_bytes'] and sha(f.read_bytes())==v[k+'_sha256'],f
 with Image.open(full) as im:
  assert list(im.size)==v['dimensions'] and sha(im.convert('RGBA').tobytes())==v['decoded_rgba_sha256'],full
 if len(sys.argv)>1:
  with Image.open(Path(sys.argv[1])/v['historical_png']) as im:
   assert list(im.size)==v['dimensions'] and sha(im.convert('RGBA').tobytes())==v['decoded_rgba_sha256'],full
print('10 full-size WebP images, exact RGBA and original model identifiers verified')
