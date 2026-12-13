from pathlib import Path
from hashlib import sha256
from PIL import Image
import json,numpy as np
D=Path(__file__).resolve().parent;M=D.parent
h=lambda x:sha256(x.read_bytes()).hexdigest()
q=json.loads((D/'render-proof.json').read_text())
for f,v in q['locks'].items():assert h(M/f)==v,f
for d,n in [(M,51),(D,13)]:
 lines=(d/'SHA256SUMS').read_text().splitlines();assert len(lines)==n
 for l in lines:
  v,f=l.split(maxsplit=1);assert h(d/f)==v,f
a=json.loads((M/'NO-TEXT-QA.json').read_text());b=json.loads((M/'DELIVERY-QA.json').read_text())
assert a['status']==b['status']=='PASS';assert a['images_sha256']==b['images_sha256'];assert set(a['images_sha256'])==set(q['views'])
for f,v in q['views'].items():
 p=M/f;z=D/v['thumb'];assert h(p)==v['source_sha256']==a['images_sha256'][f] and h(z)==v['webp_sha256'] and z.stat().st_size==v['webp_bytes'],f
 orig=Image.open(p).convert('RGBA');t=Image.open(z)
 assert sha256(orig.tobytes()).hexdigest()==v['rgba_sha256'] and orig.size==(1200,900) and t.size==(640,480) and t.format=='WEBP'
 m=np.abs(np.array(orig.resize(t.size,Image.Resampling.LANCZOS),dtype=np.int16)-np.array(t.convert('RGBA'),dtype=np.int16))
 assert round(float(m[:,:,:3].mean()),8)==round(v['webp_mean_RGB_error'],8)<3 and not m[:,:,3].any(),f
print('51 original and 13 display checksum rows, 10 exactly identified source images and derived thumbnails PASS.')
