from pathlib import Path
import argparse,hashlib,json,subprocess,tempfile,shutil
from PIL import Image
D=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--rebuild', action='store_true');p.add_argument('--blender',default='blender');a=p.parse_args()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def px(p):
 with Image.open(p) as im:return list(im.size),hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()
for h,n in (line.split(maxsplit=1) for line in (D/'SHA256SUMS').read_text().splitlines()):assert sha(D/n)==h,n
j=json.loads((D/'display/lossless-proof.json').read_text())
for n,h in j['models'].items():assert sha(D/n)==h,n
for v in j['views']:
 q=D/v['webp'];assert not (D/v['original']).exists()
 assert q.read_bytes()[12:16]==b'VP8L' and sha(q)==v['webp_sha256'] and q.stat().st_size==v['webp_bytes']
 assert px(q)==(v['resolution'],v['rgba_sha256'])
 assert sha(D/v['thumb'])==v['thumb_sha256']
if a.rebuild:
 b=subprocess.check_output([a.blender,'--version'],text=True)
 assert b.splitlines()[0]=='Blender 4.3.2',b.splitlines()[0]
 with tempfile.TemporaryDirectory() as t:
  T=Path(t)
  for n in ('scene.blend','model.stl','build_appearance.py'):shutil.copyfile(D/n,T/n)
  o=subprocess.check_output([a.blender,'-Y','--factory-startup','-b','-t','2','--python-exit-code','1','-P',str(T/'build_appearance.py')],cwd=T,text=True)
  assert 'APPEARANCE_DONE' in o
  for v in j['views']:
   q=T/v['original'];assert sha(q)==v['original_sha256'] and px(q)==(v['resolution'],v['rgba_sha256'])
  for n in ('appearance.3mf','appearance-materials.json'):assert sha(T/n)==j['models'][n],n
print('Verified seven full-size VP8L previews; isolated native rebuild:',a.rebuild)
