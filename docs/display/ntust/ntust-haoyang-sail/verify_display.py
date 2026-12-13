from pathlib import Path
from hashlib import sha256
from io import BytesIO
from PIL import Image,features,__version__ as pillow_version
import json,numpy as np
D=Path(__file__).resolve().parent;q=json.loads((D/'render-proof.json').read_text());M=D/q['package_relative']
h=lambda x:sha256(x.read_bytes()).hexdigest()
for f,v in q['locks'].items():assert h(M/f)==v,f
for d,n in [(M,49),(D,12)]:
 lines=(d/'SHA256SUMS').read_text().splitlines();assert len(lines)==n
 for l in lines:
  v,f=l.split(maxsplit=1);assert h(d/f)==v,f
assert len((M/'SHA256SUMS.txt').read_text().splitlines())==20
for f,n in [('FREEZE-MANIFEST.json',49),('PUBLICATION-SUPPLEMENT-MANIFEST.json',51)]:
 rows=json.loads((M/f).read_text())['files'];assert len(rows)==n
 assert sorted(x['path'] for x in rows if h(M/x['path'])!=x['sha256'])==q['historical_freeze_mismatches_preserved']
a,b=[json.loads((M/f).read_text()) for f in ('NO-TEXT-QA.json','DELIVERY-QA.json')]
assert a['status']==b['status']=='PASS' and a['images_sha256']==b['images_sha256'] and len(a['images_sha256'])==10
for f,v in q['views'].items():
 p=M/f;z=D/v['thumb'];assert h(p)==v['source_sha256']==a['images_sha256'][f] and h(z)==v['webp_sha256'] and z.stat().st_size==v['webp_bytes'],f
 orig=Image.open(p).convert('RGBA');t=Image.open(z)
 assert sha256(orig.tobytes()).hexdigest()==v['rgba_sha256'] and orig.size==(1200,900) and t.size==(640,480) and t.format=='WEBP'
 raw=orig.resize(t.size,Image.Resampling.LANCZOS);m=np.abs(np.array(raw,dtype=np.int16)-np.array(t.convert('RGBA'),dtype=np.int16))
 assert round(float(m[:,:,:3].mean()),8)==round(v['webp_mean_RGB_error'],8)<3 and not m[:,:,3].any(),f
 if (pillow_version,features.version('webp'))==(q['encoder']['pillow'],q['encoder']['libwebp']):
  out=BytesIO();raw.save(out,'WEBP',quality=92,method=6,exact=True);assert out.getvalue()==z.read_bytes()
print('49 active + 12 display SHA rows, both immutable historical ledgers with exact known gaps, all 10 approved source PNG/WebP identities PASS.')
