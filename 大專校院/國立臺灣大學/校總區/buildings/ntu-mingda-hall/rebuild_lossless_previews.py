"""Generate exact core and pixels in an isolated directory; frozen generators are unchanged."""
from pathlib import Path
import argparse,subprocess,sys,shutil,zipfile,os
from verify_lossless_previews import verify
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--blender',default='blender');p.add_argument('--threads',default='4')
a=p.parse_args();D=a.output.resolve()
assert not D.exists() and D!=A and A not in D.parents
D.mkdir(parents=True)
F=D/'fresh';F.mkdir()
E=os.environ|{'TMPDIR':str(D)}
bl=[a.blender,'-Y','-b','-t',a.threads,'--python-exit-code','1','--python']
names=('build_model.py','colorize_model.py','export_appearance.py','validate_color.py')
for n in names+('render_color.py',):shutil.copy2(A/n,F/n)
for n in names:subprocess.run([sys.executable,str(F/n)],cwd=F,env=E,check=True)
for n in ('model.stl','model.obj','color-mesh.npz','palette.json','appearance-materials.json'):
    assert (F/n).read_bytes()==(A/n).read_bytes(),n
with zipfile.ZipFile(F/'appearance.3mf') as x, zipfile.ZipFile(A/'appearance.3mf') as y:
    assert x.testzip() is None and y.testzip() is None
    assert x.namelist()==y.namelist() and all(x.read(n)==y.read(n) for n in x.namelist())
subprocess.run(bl+[str(F/'render_color.py')],cwd=F,env=E,check=True)
assert (F/'FRAMING-QA.json').read_bytes()==(A/'FRAMING-QA.json').read_bytes()
S=D/'original-scene-check'
S.mkdir()
for n in ('scene.blend','color-mesh.npz','palette.json','verify_color_scene.py'):
    shutil.copy2(A/n,S/n)
subprocess.run(bl+[str(S/'verify_color_scene.py')],cwd=S,check=True)
assert (S/'SCENE-QA.json').read_bytes()==(A/'SCENE-QA.json').read_bytes()
ret=D/'saved-front.png'
subprocess.run(bl+[str(A/'render_saved_front.py'),'--',str(A/'scene.blend'),str(ret)],cwd=D,check=True)
verify(F,ret)
print('True independent five core files byte-exact and all 3MF members exact, ten camera pixels and original saved-scene front exact.')
