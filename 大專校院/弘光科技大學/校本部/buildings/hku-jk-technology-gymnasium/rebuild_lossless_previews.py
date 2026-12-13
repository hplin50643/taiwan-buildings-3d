"""Run the unchanged native package, 10 camera views and saved-scene verifier in private scratch."""
from pathlib import Path
import argparse,subprocess,sys,shutil,zipfile,os
from verify_lossless_previews import verify
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--blender',default='blender');p.add_argument('--threads',default='4')
x=p.parse_args();D=x.output.resolve(); assert not D.exists() and D!=A and A not in D.parents
D.mkdir(parents=True); env=os.environ|{'TMPDIR':str(D)}
G=D/'geometry';N=D/'native';S=D/'saved-scene'
for q in (G,N,S):(q/'qa-continuous-walls').mkdir(parents=True)
z=A/'rebuild-continuous-canopyends.zip'
with zipfile.ZipFile(z) as f:
 assert f.testzip() is None
 for n in f.namelist():
  assert n==Path(n).name and n not in ('.','..')
  b=f.read(n)
  if n!='REBUILD.txt':assert b==(A/n).read_bytes(),n
  (G/n).write_bytes(b)
def cli(n):
 subprocess.run([sys.executable,'-B',str(G/n)],cwd=G,env=env,check=True)
cli('build_continuous_canopyends.py')
for n in ('model.stl','color-mesh.npz','palette.json','appearance.3mf'):assert (G/n).read_bytes()==(A/n).read_bytes(),n
cli('verify_continuous_exchange.py')
M='qa-continuous-walls/'
assert (G/M/'exchange-validation.json').read_bytes()==(A/M/'exchange-validation.json').read_bytes()
for n in ('render_continuous_canopyends.py','color-mesh.npz','palette.json'):shutil.copy2(A/n,N/n)
bl=[x.blender,'-Y','-b','-t',x.threads,'--python-exit-code','1','--python']
subprocess.run(bl+[str(N/'render_continuous_canopyends.py')],cwd=N,env=env,check=True)
for n in ('verify_continuous_scene.py','scene.blend','palette.json','appearance.3mf'):shutil.copy2(A/n,S/n)
shutil.copy2(N/'preview.png',S/'preview.png')
subprocess.run(bl+[str(S/'verify_continuous_scene.py')],cwd=S,env=env,check=True)
verify(N,S/M/'scene-validation.json')
print('True independent four exact core bytes, ten fresh PNGs and original saved-scene render exact.')
