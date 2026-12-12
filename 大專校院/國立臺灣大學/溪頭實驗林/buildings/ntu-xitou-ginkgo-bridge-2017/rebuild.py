"""Independently rebuild this model into a non-existent isolated output directory."""
from pathlib import Path
from importlib.metadata import version
import argparse,json,os,shutil,subprocess,sys
a=argparse.ArgumentParser();a.add_argument('--output',type=Path,required=True);a.add_argument('--blender',default='blender');a.add_argument('--threads',type=int,default=8);p=a.parse_args()
A=Path(__file__).resolve().parent; O=p.output.resolve()
expected={'numpy':'2.3.5','trimesh':'5.1.1','manifold3d':'3.5.4','shapely':'2.1.2','rtree':'1.4.1','scipy':'1.17.0','Pillow':'13.0.0'}
assert sys.version_info[:3]==(3,12,16),sys.version
actual={n:version(n) for n in expected};assert actual==expected,actual
assert subprocess.check_output([p.blender,'--version'],text=True).splitlines()[0].strip()=='Blender 4.3.2'
assert p.threads>0, 'thread count must be positive'
assert not O.exists() and not O.is_relative_to(A),'choose a fresh directory outside the delivered package'
for d in ('qa','previews'):(O/d).mkdir(parents=True,exist_ok=True)
for n in ('build_model.py','render_model.py'):shutil.copy2(A/n,O/n)
subprocess.run([sys.executable,'-B',str(O/'build_model.py')],check=True,env=os.environ|{'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
env={k:v for k,v in os.environ.items() if k not in {'PYTHONPATH','PYTHONHOME','PYTHONUSERBASE'}}
subprocess.run([p.blender,'-b','-t',str(p.threads),'--python-exit-code','19','-P',str(O/'render_model.py')],check=True,env=env)
for n in ('model.stl','model.3mf','mesh.json','palette.json','qa/render-manifest.json'):
 assert (A/n).read_bytes()==(O/n).read_bytes(),n
subprocess.run([sys.executable,'-B',str(A/'verify_full_webp.py'),'--strict-retired','--fresh',str(O)],check=True)
print('Four clean model artifacts, native camera manifest and all five reconstructed original PNGs match.')
