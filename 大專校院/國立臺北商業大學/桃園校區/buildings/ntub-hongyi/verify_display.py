from pathlib import Path
from PIL import Image
import hashlib,json,sys
P=Path(__file__).resolve().parent
q=json.loads((P/'display/preview-proof.json').read_text())
sha=lambda x:hashlib.sha256(x).hexdigest()
for n,h in q['files_unchanged'].items():assert sha((P/n).read_bytes())==h,n
for n,e in q['views'].items():
 b=(P/e['webp']).read_bytes();assert len(b)==e['webp_bytes'] and sha(b)==e['webp_sha256'],n
 for f in [P/e['original']]+([Path(sys.argv[1])/e['original']] if len(sys.argv)>1 else []):
  assert f.stat().st_size==e['original_bytes'] and sha(f.read_bytes())==e['original_sha256'],n
  with Image.open(f) as im:assert list(im.size)==e['pixels'] and sha(im.convert('RGBA').tobytes())==e['original_rgba_sha256'],n
print('10 current preview thumbnails and unchanged raw PNG QA')
