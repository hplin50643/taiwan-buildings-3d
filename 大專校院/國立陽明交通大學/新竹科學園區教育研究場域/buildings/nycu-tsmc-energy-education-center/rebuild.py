"""Rebuild in a new directory, validating core bytes, five full-size views and saved scene."""
from pathlib import Path
import argparse,subprocess,shutil,sys
from verify_previews import load_proof,check_rerender,sha
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
p.add_argument('--blender',default='blender')
p.add_argument('--threads',default='8')
args=p.parse_args(); R=args.output.resolve()
assert R!=A and A not in R.parents and not R.exists(),'Use a fresh output directory outside the delivered package'
R.mkdir(parents=True);(R/'previews').mkdir();(R/'qa').mkdir()
for n in ('build_model.py','render_model.py'): shutil.copy2(A/n,R/n)
subprocess.run([sys.executable,str(R/'build_model.py')],check=True)
b=[args.blender,'-Y','-b','-t',args.threads,'--python-exit-code','1','--python']
subprocess.run(b+[str(R/'render_model.py')],check=True)
proof,rows=load_proof()
for n in ('model.stl','model.3mf','mesh.json','palette.json'):
    source=(A/n).read_bytes()
    assert sha(source)==proof['core'][n] and (R/n).read_bytes()==source,n
for row in rows:check_rerender(row,(R/row['png']).read_bytes())
reopen=R/'reopened-front.png'
subprocess.run(b+[str(A/'verify_render.py'),'--',str(reopen)],check=True)
check_rerender(rows[0],reopen.read_bytes())
print('INDEPENDENT REBUILD: four core files byte-exact; five lossless previews and saved scene front pixel- and historical-PNG-exact')
