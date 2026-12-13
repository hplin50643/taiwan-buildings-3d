"""Validate immutable approved PNG derivatives served by the display gallery."""
from pathlib import Path
from hashlib import sha256
import json
from PIL import Image
import numpy as np
from io import BytesIO
D=Path(__file__).resolve().parent; M=D.parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
p=json.loads((D/'preview-proof.json').read_text())
assert p['native_linux_diagnostics']['different_pixels_passed_as_exact'] is False
for f,expected in p['release_artifacts'].items():assert digest(M/f)==expected,f
signed=json.loads((M/'previews/render-manifest.json').read_text())
records={v['file']:v['sha256'] for v in signed['views']}
assert set(records)==set(p['views']) and len(records)==10
for f,row in p['views'].items():
 source=M/f; assert digest(source)==records[f]==row['png_sha256'],f
 im=Image.open(source).convert('RGBA'); expected=im.tobytes()
 assert list(im.size)==row['dimensions'] and sha256(expected).hexdigest()==row['approved_rgba_sha256']
 for fmt,key in [('thumbnail','thumbnail')]:
  item=row[key]; b=(D/item['path']).read_bytes()
  assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and len(b)==item['bytes'] and sha256(b).hexdigest()==item['sha256']
  with Image.open(BytesIO(b)) as i:
   assert i.format=='WEBP' and list(i.size)==item['dimensions']
   assert max(i.size)==640,item['path']
   im.thumbnail((640,640),Image.Resampling.LANCZOS); a=np.asarray(im).astype(np.int16); rg=np.asarray(i.convert('RGBA')).astype(np.int16); delta=abs(a-rg); assert np.array_equal(a[:,:,3],rg[:,:,3]); assert round(float(delta[:,:,:3].mean()),8)==round(item['mean_abs_rgb_from_approved_downsample'],8)<3.0,item['path']
for ln in (D/'SHA256SUMS.txt').read_text().splitlines():
 d,f=ln.split(maxsplit=1);assert digest(D/f)==d,f
print('10 checksum-locked source PNGs → 10 bounded WebP thumbnails; both original checksum records unchanged.')
