"""Verify STUST covered court display WebP and optional freshly regenerated PNGs."""
import argparse,hashlib,json
from pathlib import Path
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--rebuild-out',type=Path);a=p.parse_args()
r=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
d=json.loads((r/'DISPLAY-WEBP.json').read_text())
for k,v in d['model'].items(): assert H((r/k).read_bytes())==v,k
for v in d['views']:
 for t in ('full','thumb'): assert H((r/v[t]).read_bytes())==v[t+'_sha256'],v[t]
 with Image.open(r/v['full']) as raw:
  im=raw.convert('RGBA')
  assert list(im.size)==v['dimensions'] and H(im.tobytes())==v['rgba_sha256'],v['name']
 alpha=im.copy();alpha.thumbnail((640,640),Image.Resampling.LANCZOS)
 with Image.open(r/v['thumb']) as w:
  assert w.size==alpha.size and w.convert('RGBA').getchannel('A').tobytes()==alpha.getchannel('A').tobytes(),v['name']
 if a.rebuild_out is not None:
  with Image.open(a.rebuild_out/v['source']) as new:
   assert new.size==im.size and new.convert('RGBA').tobytes()==im.tobytes(),v['name']
for ln in (r/'SHA256SUMS').read_text().splitlines():
 h,k=ln.split('  ',1); assert H((r/k).read_bytes())==h,k
print(len(d['views']),'views exact to recorded RGBA; regenerated PNG verified:',a.rebuild_out is not None)


