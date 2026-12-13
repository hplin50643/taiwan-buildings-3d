"""Verify exact current full-size WebP and optional isolated native reproduction."""
from pathlib import Path
from PIL import Image
from hashlib import sha256
import argparse,json,shutil,subprocess as sp,tempfile
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--rebuild',action='store_true');ap.add_argument('--blender',default='blender');a=ap.parse_args()
proof=json.loads((p/'display/full/lossless-proof.json').read_text())
sha=lambda q:sha256(q.read_bytes()).hexdigest()
def pix(q):
 with Image.open(q) as im:return list(im.size),sha256(im.convert('RGBA').tobytes()).hexdigest()
for h,q in (x.split(maxsplit=1) for x in (p/'SHA256SUMS').read_text().splitlines()):assert sha(p/q)==h,q
for q,h in proof['models'].items():assert sha(p/q)==h,q
def compare(v,q):assert pix(q)==(v['size'],v['rgba_sha256']),q
for v in proof['views'].values():
 q=p/v['webp'];assert not (p/v['source_path']).exists()
 assert q.read_bytes()[12:16]==b'VP8L' and sha(q)==v['webp_sha256'];compare(v,q)
 assert sha(p/v['thumbnail'])==v['thumbnail_sha256']
if a.rebuild:
 assert sp.check_output([a.blender,'--version'],text=True).splitlines()[0]=='Blender 4.3.2'
 with tempfile.TemporaryDirectory(prefix='ntue-dormitory-1-full-') as d:
  t=Path(d); sh=lambda names:[shutil.copyfile(p/q,t/q) for q in names]
  sh(('render_color.py','color-mesh.npz','palette.json','verify_color_scene.py'))
  def native(f):sp.run([a.blender,'-Y','--factory-startup','-b','-t','4','--python-exit-code','1','-P',str(t/f)],cwd=t,check=True)
  native('render_color.py')
  for v in proof['views'].values():compare(v,t/v['source_path'])
  expected=sha(p/'SCENE-QA.json')
  native('verify_color_scene.py');assert sha(t/'SCENE-QA.json')==expected
  sh(('scene.blend',));native('verify_color_scene.py');assert sha(t/'SCENE-QA.json')==expected
print('Verified',len(proof['views']),'lossless current full-size assets; isolated native rebuild:',a.rebuild)
