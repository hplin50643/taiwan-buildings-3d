from pathlib import Path
from PIL import Image
import hashlib,json,sys
R=Path(__file__).resolve().parent
P=json.loads((R/'display/preview-proof.json').read_text())
F=json.loads((R/'SOURCE-REVIEW-RECONCILIATION-FREEZE-MANIFEST.json').read_text())
Q=json.loads((R/'DELIVERY-QA.json').read_text())
old={r['path']:r for r in F['files'] if r['path'] in Q['images_sha256']}
assert len(P['views'])==len(old)==10 and {v+'.png' for v in P['views']}==set(old)
h=lambda b:hashlib.sha256(b).hexdigest()
for file,k in P['model_sha256'].items(): assert h((R/file).read_bytes())==k,file
for v,z in P['views'].items():
 png=v+'.png'
 assert not (R/png).exists() and z['source']['sha256']==old[png]['sha256']==Q['images_sha256'][png] and z['source']['bytes']==old[png]['size'],v
 for key,path,size in (('full',z['full_path'],(1200,900)),('thumb',z['thumbnail'],(640,480))):
  f=R/path
  assert f.stat().st_size==z[key]['bytes'] and h(f.read_bytes())==z[key]['sha256'],(v,key)
  with Image.open(f) as i:
   assert i.format=='WEBP' and i.size==size and i.convert('RGBA').getchannel('A').getextrema()==(255,255)
   if key=='full': assert h(i.convert('RGBA').tobytes())==z['rgba_sha256'],v
 if len(sys.argv)>1:
  with Image.open(Path(sys.argv[1])/png) as i:
   assert i.format=='PNG' and i.size==(1200,900) and h(i.convert('RGBA').tobytes())==z['rgba_sha256'],v
print('Verified ten WebP views, frozen source, checksum and RGBA pixels')
