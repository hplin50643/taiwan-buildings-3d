from pathlib import Path
from hashlib import sha256
from PIL import Image
import json,sys
D=Path(__file__).resolve().parent
q=json.loads((D/'display/lossless-proof.json').read_text())
sha=lambda b:sha256(b).hexdigest()
for p,h in q['frozen_sha256'].items():assert sha((D/p).read_bytes())==h,p
raws=json.loads((D/'SOURCE-VISUAL-QA.json').read_text())['bound_files']
for p,v in q['views'].items():
 assert not (D/p).exists() and raws[p]==v['png_sha256'],p
 f=D/v['webp'];b=f.read_bytes();assert len(b)==v['webp_bytes'] and sha(b)==v['webp_sha256'],p
 with Image.open(f) as im:
  assert im.format=='WEBP' and list(im.size)==v['size'] and sha(im.convert('RGBA').tobytes())==v['rgba_sha256'],p
 if len(sys.argv)>1:
  with Image.open(Path(sys.argv[1])/p) as im:assert list(im.size)==v['size'] and sha(im.convert('RGBA').tobytes())==v['rgba_sha256'],p
print('Verified five full-size lossless WebP views against immutable approved source pixel hashes.')
