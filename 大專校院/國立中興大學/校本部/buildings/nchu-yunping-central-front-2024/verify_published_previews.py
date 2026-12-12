"""Verify current lossless WebP and its unchanged source/camera bindings."""
from pathlib import Path
import argparse,hashlib,json
from PIL import Image
p=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--rerender',type=Path,help='Separate scratch directory of newly rendered PNG views')
args=ap.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
proof=json.loads((p/'display/full-resolution-proof.json').read_text())['views']
manifest=json.loads((p/'render-manifest.json').read_text())
assert len(proof)==len(manifest['views'])==6
for v in manifest['views']:
 name=v['name'];f=proof[name+'.png']; side=json.loads((p/'previews'/f'{name}.render.json').read_text())
 assert (v['camera'],v['target'],v['ortho_scale'])==(side['camera'],side['target'],side['ortho_scale'])
 assert sha((p/'mesh-data.npz').read_bytes())==side['mesh_sha256']
 assert sha((p/'render_model.py').read_bytes())==side['renderer_script_sha256']
 assert side['png_sha256']==f['png_sha256']
 path=p/f['webp_path'];data=path.read_bytes()
 assert data[12:16]==b'VP8L' and sha(data)==f['full_webp_sha256'] and len(data)==f['full_webp_bytes']
 with Image.open(path) as im:
  assert im.format=='WEBP' and list(im.size)==side['resolution']==f['size']
  pix=im.convert('RGBA').tobytes();assert sha(pix)==f['raw_sha256']
 if args.rerender:
  with Image.open(args.rerender/(name+'.png')) as q:
   assert q.format=='PNG' and list(q.size)==f['size'] and q.convert('RGBA').tobytes()==pix
print('PASS: six current lossless views with active mesh/camera bindings')
