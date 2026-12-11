from pathlib import Path
import argparse, hashlib, json
from PIL import Image
P=Path(__file__).resolve().parent
M=json.loads((P/'display/preview-proof.json').read_text())
V=json.loads((P/'render-manifest.json').read_text())['views']
q=argparse.ArgumentParser()
q.add_argument('--check-rendered',action='store_true')
a=q.parse_args()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def pix(p):
 with Image.open(p) as i:
  return list(i.size),hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()
for k,v in M['models'].items():
 if a.check_rendered and k=='scene.blend':continue
 assert sha(P/k)==v,k
assert set(M['views'])=={v['name'] for v in V}
for row in V:
 n=row['name']; x=M['views'][n]; flavor='previews/'+n
 bind=json.loads((P/(flavor+'.render.json')).read_text())
 assert all(bind[k]==row[k] for k in ('camera','target','ortho_scale'))
 assert bind['mesh_sha256']==M['models']['mesh-data.npz']
 assert bind['renderer_script_sha256']==M['models']['render_model.py']
 assert bind['resolution']==x['size']
 if a.check_rendered:
  source=P/(flavor+'.png')
  assert sha(source)==bind['png_sha256']
  assert pix(source)==(x['size'],x['rgba_sha256'])
 else:
  assert bind['png_sha256']==x['source_sha256']
 full=P/x['webp']; thumb=P/x['thumbnail']
 assert sha(full)==x['webp_sha256']
 assert pix(full)==(x['size'],x['rgba_sha256'])
 if thumb.exists():
  assert sha(thumb)==x['thumbnail_sha256'] and pix(thumb)[0]==x['thumbnail_size']
 else:
  assert x['thumbnail'].startswith('../')
print(len(V),'WebP previews and render bindings verified')

