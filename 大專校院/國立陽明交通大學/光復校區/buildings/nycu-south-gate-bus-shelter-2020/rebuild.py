"""Rebuild geometry plus five actual-mesh views in a clean directory and compare bytes."""
from pathlib import Path
import argparse,subprocess,shutil,hashlib,json,sys
from PIL import Image
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--blender',default='blender');p.add_argument('--threads',default='8');args=p.parse_args();R=args.output.resolve()
assert R!=A and not R.exists(), 'Use a new output directory, never the delivered model directory'
R.mkdir(parents=True);(R/'previews').mkdir();(R/'qa').mkdir()
for n in ['build_model.py','render_model.py']:shutil.copy2(A/n,R/n)
subprocess.run([sys.executable,str(R/'build_model.py')],check=True)
subprocess.run([args.blender,'-b','-t',args.threads,'--python-exit-code','1','--python',str(R/'render_model.py')],check=True)
for n in ['model.stl','model.3mf','mesh.json','palette.json']:
 assert (R/n).read_bytes()==(A/n).read_bytes(),n
proof=json.loads((A/'display/lossless-proof.json').read_text())
for n,v in proof['views'].items():
 raw=(R/n).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==v['png_sha256'],n
 with Image.open(R/n) as i, Image.open(A/v['webp']) as w:
  assert list(i.size)==list(w.size)==v['size'],n
  assert hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()==v['rgba_sha256']
  assert i.convert('RGBA').tobytes()==w.convert('RGBA').tobytes(),n
print('INDEPENDENT REBUILD: four native artifacts byte-exact; five regenerated PNG and delivered WebP pixel-exact')
