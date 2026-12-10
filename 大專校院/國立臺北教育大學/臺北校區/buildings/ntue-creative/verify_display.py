"""Validate current WebP against SHA-256 or regenerate PNGs in isolated temp with Blender."""
from pathlib import Path
from PIL import Image
import argparse,hashlib,json,shutil,subprocess,tempfile
d=Path(__file__).resolve().parent
proof=json.loads((d/'appearance/display/preview-proof.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def pix(p):
 with Image.open(p) as z:return list(z.size),hashlib.sha256(z.convert('RGBA').tobytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--rebuild',action='store_true');ap.add_argument('--blender',default='blender');a=ap.parse_args()
for n,h in proof['models'].items():assert sha(d/n)==h,n
for k,v in proof['views'].items():
 assert pix(d/v['webp'])==(v['size'],v['rgba_sha256']),k
 assert sha(d/v['webp'])==v['webp_sha256'] and sha(d/v['thumbnail'])==v['thumbnail_sha256'],k
 assert pix(d/v['thumbnail'])[0]==v['thumbnail_size'],k
if a.rebuild:
 with tempfile.TemporaryDirectory(prefix='preview-') as z:
  z=Path(z)
  (z/'qa-continuous-column').mkdir()
  for n in ('continuous-column-source/render_continuous.py','scene.blend','color-mesh.npz','palette.json'):
   (z/n).parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(d/n,z/n)
  subprocess.run([a.blender,'-b','-t','2','--python-exit-code','1','-P','continuous-column-source/render_continuous.py'],cwd=z,check=True)
  for k,v in proof['views'].items():assert pix(z/v['source_path'])==(v['size'],v['rgba_sha256']),k
print(len(proof['views']),'current previews verified')
