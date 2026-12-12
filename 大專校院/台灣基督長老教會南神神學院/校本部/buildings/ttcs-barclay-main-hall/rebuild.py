"""Rebuild geometry plus five actual-mesh views in a clean directory and compare bytes."""
from pathlib import Path
import argparse,subprocess,shutil,hashlib,json,sys
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--blender',default='blender');p.add_argument('--threads',default='4');args=p.parse_args();R=args.output.resolve()

from importlib.metadata import version
actual={n:version(n) for n in {'numpy': '2.3.5', 'trimesh': '5.1.1', 'manifold3d': '3.5.4', 'shapely': '2.1.2', 'rtree': '1.4.1', 'scipy': '1.17.0', 'Pillow': '13.0.0'}}
assert actual=={'numpy': '2.3.5', 'trimesh': '5.1.1', 'manifold3d': '3.5.4', 'shapely': '2.1.2', 'rtree': '1.4.1', 'scipy': '1.17.0', 'Pillow': '13.0.0'},actual
assert sys.version_info[:3]==(3,12,16),sys.version
assert args.threads=='4',args.threads
assert subprocess.check_output([args.blender,'--version'],text=True).splitlines()[0].rstrip()=='Blender 4.3.2'
assert R!=A and not R.exists(), 'Use a new output directory, never the delivered model directory'
R.mkdir(parents=True);(R/'previews').mkdir();(R/'qa').mkdir()
for n in ['build_model.py','render_model.py']:shutil.copy2(A/n,R/n)
subprocess.run([sys.executable,str(R/'build_model.py')],check=True)
subprocess.run([args.blender,'-b','-t',args.threads,'--python-exit-code','1','--python',str(R/'render_model.py')],check=True)
for n in ('model.stl','model.3mf','mesh.json','palette.json'):
 assert (R/n).read_bytes()==(A/n).read_bytes(),n
subprocess.run([sys.executable,str(A/'verify_full_webp.py'),'--strict-retired','--fresh',str(R)],check=True)
print('INDEPENDENT REBUILD ALL FOUR CORE AND FIVE ORIGINAL PNG HASHES / WEBP RGBA EXACT')
