from pathlib import Path
from PIL import Image
from hashlib import sha256
import json,sys
R=Path(__file__).resolve().parent
plan=json.loads((R/'display/preview-proof.json').read_text())
qa=json.loads((R/'SOURCE-VISUAL-QA.json').read_text())
sha=lambda b:sha256(b).hexdigest()
old=plan['old_path']; assert not (R/old).exists(),old
assert any(isinstance(x,dict) and x.get(old)==plan['source_sha256'] for x in qa.values())
for p,h in plan['model_sha256'].items(): assert sha((R/p).read_bytes())==h,p
for p,r in plan['files'].items():
 b=(R/p).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'],p
 with Image.open(R/p) as im:
  assert im.format=='WEBP' and list(im.size)==r['size']
  if r['lossless']: assert sha(im.convert('RGBA').tobytes())==plan['source_rgba_sha256']
if len(sys.argv)>1:
 with Image.open(Path(sys.argv[1])/old) as im:
  assert list(im.size)==plan['source_size'] and sha(im.convert('RGBA').tobytes())==plan['source_rgba_sha256']
print('Verified current WebP and original render identity')
