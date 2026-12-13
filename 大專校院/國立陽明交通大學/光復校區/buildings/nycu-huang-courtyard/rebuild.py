"""Rebuild the signed core and verify all five official previews in a new directory."""
from pathlib import Path
import argparse,hashlib,json,os,shutil,subprocess,sys
sys.dont_write_bytecode=True
from preview_pixels import A,validate
if not __debug__:raise SystemExit('Run with validation assertions enabled.')
p=argparse.ArgumentParser()
p.add_argument('--output',type=Path,required=True)
p.add_argument('--blender',default='blender')
p.add_argument('--threads',default='8')
args=p.parse_args();r=args.output.resolve()
assert r!=A and A not in r.parents and not r.exists(),'Use a new directory outside the delivered package.'
r.mkdir(parents=True);(r/'previews').mkdir();(r/'qa').mkdir()
for n in ('build_model.py','render_model.py'):shutil.copy2(A/n,r/n)
subprocess.run([sys.executable,str(r/'build_model.py')],check=True)
subprocess.run([args.blender,'-b','-t',args.threads,'--python-exit-code','1','--python',str(r/'render_model.py')],check=True,env=os.environ|{'BLENDER_USER_CONFIG':str(r/'blender-user')})
core=('model.stl','model.3mf','mesh.json','palette.json')
for n in core:assert (r/n).read_bytes()==(A/n).read_bytes(),n
validate(r)
hashes={n:hashlib.sha256((r/n).read_bytes()).hexdigest() for n in core}
(r/'qa/current-lossless-rebuild.json').write_text(json.dumps({'core_bytes_identical':hashes,'five_png_archive_digests_verified':True,'five_webp_rgba_equal':True},indent=2)+'\n')
print('PASS: four core files byte-exact; five PNG archive digests and corresponding lossless WebP RGBA verified.')

