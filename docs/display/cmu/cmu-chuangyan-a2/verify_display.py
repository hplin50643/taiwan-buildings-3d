from pathlib import Path
from hashlib import sha256
from io import BytesIO
from PIL import Image,features,__version__ as pillow_version
import json,numpy as np
D=Path(__file__).resolve().parent;q=json.loads((D/'render-proof.json').read_text());M=D/q['package_relative']
h=lambda x:sha256(x.read_bytes()).hexdigest()
# The unchanged source PNG and original locks are recorded in the historical proof.
# The active package verifier independently validates every current payload and archive-derived RGBA.
import subprocess,sys
subprocess.run([sys.executable,str(M/'source/verify_package.py'),'--out',str(M)],check=True)
for line in (D/'SHA256SUMS').read_text().splitlines():
 value,name=line.split(maxsplit=1);assert h(D/name)==value,name
proof=json.loads((M/'qa/webp-preview-verification.json').read_text())
assert set(proof['views'])==set(q['views']) and len(proof['views'])==9
for f,v in q['views'].items():
 w=proof['views'][f];p=M/w['webp_file'];z=D/v['thumb']
 assert w['archived_png_sha256']==v['source_sha256'] and h(p)==w['webp_sha256']
 assert h(z)==v['webp_sha256'] and z.stat().st_size==v['webp_bytes'],f
 orig=Image.open(p).convert('RGBA');t=Image.open(z)
 assert sha256(orig.tobytes()).hexdigest()==w['rgba_sha256']==v['rgba_sha256']
 assert orig.size==(1200,900) and t.size==(640,480) and t.format=='WEBP'
 raw=orig.resize(t.size,Image.Resampling.LANCZOS);m=np.abs(np.array(raw,dtype=np.int16)-np.array(t.convert('RGBA'),dtype=np.int16))
 assert round(float(m[:,:,:3].mean()),8)==round(v['webp_mean_RGB_error'],8)<3 and not m[:,:,3].any(),f
 if (pillow_version,features.version('webp'))==(q['encoder']['pillow'],q['encoder']['libwebp']):
  out=BytesIO();raw.save(out,'WEBP',quality=92,method=6,exact=True);assert out.getvalue()==z.read_bytes()
print('Both current manifests and all 9 archived-PNG-derived full WebP pixels and thumbnail hashes PASS.')
