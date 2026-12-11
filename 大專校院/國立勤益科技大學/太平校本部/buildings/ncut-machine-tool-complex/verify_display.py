from pathlib import Path
from PIL import Image
import hashlib,json
P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
d=json.loads((P/'display/preview-proof.json').read_text())
for n,h in d['native_scene'].items():assert sha((P/n).read_bytes())==h,n
for k,v in d['views'].items():
 p=P/v['source_png']; w=P/v['webp_thumb']
 assert p.stat().st_size==v['source_bytes'] and sha(p.read_bytes())==v['source_sha256'],k
 with Image.open(p) as im:assert list(im.size)==v['dimensions'] and sha(im.convert('RGBA').tobytes())==v['decoded_rgba_sha256'],k
 assert w.stat().st_size==v['webp_thumb_bytes'] and sha(w.read_bytes())==v['webp_thumb_sha256'],k
print('10 current WebP thumbnails and exact retained PNG/scene bindings')
