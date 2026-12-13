import hashlib as h,json,sys
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parent;j=json.loads((D/'render-proof.json').read_bytes());M=D/j['package_relative']
sha=lambda p:h.sha256(p.read_bytes()).hexdigest()
def ledger(root):
 a=(root/'SHA256SUMS').read_text().splitlines()
 for line in a:
  d,p=line.split(maxsplit=1);assert sha(root/p)==d,(root,p)
 return len(a)
assert ledger(M)==45 and ledger(D)==12
f=json.loads((M/'FREEZE-MANIFEST.json').read_bytes())['files'];assert len(f)==46
older=j['historical_freeze_overrides'];assert len(older)==15
for r in f:
 p=M/r['path']
 if r['path'] in older:
  assert not p.is_file() or p.stat().st_size!=r['bytes'] or sha(p)!=r['sha256']
  if len(sys.argv)<2:continue
  p=Path(sys.argv[1])/r['path']
 assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],p
assert len(j['views'])==10
qa=json.loads((M/'DELIVERY-QA.json').read_bytes())['images_sha256']
for name,v in j['views'].items():
 p=M/name;q=D/v['webp'];assert sha(p)==v['approved_sha256']==qa[name] and sha(q)==v['webp_sha256']
 im=Image.open(p).convert('RGBA');assert h.sha256(im.tobytes()).hexdigest()==v['decoded_rgba_sha256']
 assert im.size==(1200,900) and Image.open(q).size==(640,480)
assert sha(M/'scene.blend')==j['native']['scene_sha256'] and sha(M/'color-mesh.npz')==j['native']['npz_sha256']
print('45 current + 12 display checksums, freeze 31 current + 15 historical' if len(sys.argv)>1 else '45 current + 12 display checksum, freeze 31 live and 15 separately pinned')
