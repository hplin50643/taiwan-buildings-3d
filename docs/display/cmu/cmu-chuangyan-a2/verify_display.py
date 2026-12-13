from pathlib import Path
from hashlib import sha256
from io import BytesIO
from PIL import Image,features,__version__ as pillow_version
import json,numpy as np
D=Path(__file__).resolve().parent;q=json.loads((D/'render-proof.json').read_text());M=D/q['package_relative']
h=lambda x:sha256(x.read_bytes()).hexdigest()
for f,v in q['locks'].items():assert h(M/f)==v,f
for d,n in [(M,46),(D,11)]:
 lines=(d/'SHA256SUMS').read_text().splitlines();assert len(lines)==n
 for l in lines:
  v,f=l.split(maxsplit=1);assert h(d/f)==v,f
a=json.loads((M/'MANIFEST.json').read_text());assert len(a['files'])==45 and a['explicit_allowlist_enforced']
assert {str(f.relative_to(M)) for f in M.rglob('*') if f.is_file()}=={f['path'] for f in a['files']}|{'MANIFEST.json','SHA256SUMS'}
for x in a['files']:
 p=M/x['path'];assert h(p)==x['sha256'] and p.stat().st_size==x['bytes']
b=json.loads((M/'qa/package-verification.json').read_text());assert b['all_checks_passed'] and b['preview_count']==9
tsha={'previews/'+p['file']:p['sha256'] for p in b['previews']}
for f,v in q['views'].items():
 p=M/f;z=D/v['thumb'];assert h(p)==v['source_sha256']==tsha[f] and h(z)==v['webp_sha256'] and z.stat().st_size==v['webp_bytes'],f
 orig=Image.open(p).convert('RGBA');t=Image.open(z)
 assert sha256(orig.tobytes()).hexdigest()==v['rgba_sha256'] and orig.size==(1200,900) and t.size==(640,480) and t.format=='WEBP'
 raw=orig.resize(t.size,Image.Resampling.LANCZOS);m=np.abs(np.array(raw,dtype=np.int16)-np.array(t.convert('RGBA'),dtype=np.int16))
 assert round(float(m[:,:,:3].mean()),8)==round(v['webp_mean_RGB_error'],8)<3 and not m[:,:,3].any(),f
 if (pillow_version,features.version('webp'))==(q['encoder']['pillow'],q['encoder']['libwebp']):
  out=BytesIO();raw.save(out,'WEBP',quality=92,method=6,exact=True);assert out.getvalue()==z.read_bytes()
print('45 exact allowlist files, 46 original + 11 display checksum rows, all 9 current approved PNG and WebP identities PASS.')
