"""Verify full-size display images against immutable review and optional native renders."""
from pathlib import Path
from hashlib import sha256
from PIL import Image
import json,sys
R=Path(__file__).resolve().parent
plan=json.loads((R/'display/lossless-proof.json').read_text())
def sha(b):return sha256(b).hexdigest()
for n,h in plan['frozen_sha256'].items():assert sha((R/n).read_bytes())==h,n
qa=json.loads((R/'SOURCE-VISUAL-QA.json').read_text())['bound_files']
for n,v in plan['views'].items():
 assert qa[n]==v['png_sha256'] and not (R/n).exists(),n
 f=R/v['webp']
 assert len(f.read_bytes())==v['webp_bytes'] and sha(f.read_bytes())==v['webp_sha256'],n
 with Image.open(f) as im:
  assert im.format=='WEBP' and list(im.size)==v['size'] and sha(im.convert('RGBA').tobytes())==v['rgba_sha256'],n
 if len(sys.argv)>1:
  q=Path(sys.argv[1])/n
  with Image.open(q) as im:
   assert list(im.size)==v['size'] and sha(im.convert('RGBA').tobytes())==v['rgba_sha256'],n
print('All five full-size current WebPs match the approved source pixels; legacy front is verified by verify_display.py.')
