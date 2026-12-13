from pathlib import Path
import json
from hashlib import sha256
from PIL import Image
import numpy as np
D=Path(__file__).resolve().parent
M=D.parent
def sha(p):return sha256(p.read_bytes()).hexdigest()
a=json.loads((D/'render-proof.json').read_text())
for p,d in a['published_model_locks'].items():assert sha(M/p)==d,p
for ln in (M/'SHA256SUMS').read_text().splitlines():
 d,p=ln.split(maxsplit=1);assert sha(M/p)==d,p
n=json.loads((M/'NO-TEXT-QA.json').read_text())
assert n['status']=='PASS' and len(n['images_sha256'])==10
assert set(a['views'])==set(n['images_sha256'])
for path,v in a['views'].items():
 p=M/path;q=D/v['path']
 assert sha(p)==v['source_sha256']==n['images_sha256'][path],path
 assert sha(q)==v['webp_sha256'] and q.stat().st_size==v['webp_bytes']
 with Image.open(p) as full,Image.open(q) as mini:
  assert list(full.size)==[1200,900] and mini.format=='WEBP' and mini.size==(640,480)
  im=full.convert('RGBA')
  assert sha256(im.tobytes()).hexdigest()==v['source_rgba_sha256']==v['native_rgba_sha256']==v['source_rebuilt_rgba_sha256']
  expected=im.resize(mini.size,Image.Resampling.LANCZOS)
  delta=abs(np.asarray(expected,dtype=np.int16)-np.asarray(mini.convert('RGBA'),dtype=np.int16))
  assert np.count_nonzero(delta[:,:,3])==0 and round(float(delta[:,:,:3].mean()),8)==round(v['mean_abs_rgb_error'],8)<3.0,path
for ln in (D/'SHA256SUMS').read_text().splitlines():
 d,f=ln.split(maxsplit=1);assert sha(D/f)==d,f
print('10 approved/reproduced PNG links and their lightweight model WebPs passed; one current shared school cover reused; original package preserved.')
