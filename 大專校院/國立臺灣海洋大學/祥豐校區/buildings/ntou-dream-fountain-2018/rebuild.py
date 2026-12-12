"""Rebuild independently without modifying released files or historical receipts."""
from pathlib import Path
import argparse,shutil,subprocess,sys,tempfile
sys.dont_write_bytecode=True
from preview_pixels import A,VIEWS,CORE,encode,compare,sha,records
a=argparse.ArgumentParser();a.add_argument('--output',type=Path,required=True);a.add_argument('--blender',default='blender');a.add_argument('--threads',default='8'); x=a.parse_args()
out=x.output.resolve()
if out.exists() or A in out.parents:raise ValueError('Choose a new output directory outside the package.')
with tempfile.TemporaryDirectory(prefix='dream-fountain-rebuild-') as tmp:
    d=Path(tmp);(d/'previews').mkdir();(d/'qa').mkdir();(d/'webp').mkdir()
    for n in ('build_model.py','render_model.py'):shutil.copy2(A/n,d/n)
    subprocess.run([sys.executable,'-B',str(d/'build_model.py')],cwd=d,check=True)
    for n in CORE:assert (d/n).read_bytes()==(A/n).read_bytes(),n
    subprocess.run([x.blender,'-b','-t',x.threads,'--python-exit-code','1','--python',str(d/'render_model.py')],cwd=d,check=True)
    for n,r in records().items():
        png=d/'previews'/(n+'.png');w=d/'webp'/(n+'.webp')
        compare(png,n);encode(png,w)
        assert sha(w)==r['webp_sha256'],n
    out.mkdir(parents=True);shutil.copytree(d/'webp',out/'previews')
    for n in (*CORE,'scene.blend'):shutil.copy2(d/n,out/n)
print('Verified four exact core files and all five decoded preview pixel hashes.')
