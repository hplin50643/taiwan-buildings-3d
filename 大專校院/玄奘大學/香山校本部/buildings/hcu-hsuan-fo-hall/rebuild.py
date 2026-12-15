"""Rebuild geometry plus five actual-mesh views in a clean directory and compare geometry bytes and preview RGBA."""
from pathlib import Path
import argparse,subprocess,shutil,sys,tempfile
from preview_pixels import check_view
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--blender',default='blender');p.add_argument('--threads',default='4');args=p.parse_args();R=args.output.resolve()
assert R!=A and not R.exists(), 'Use a new output directory, never the delivered model directory'
core=['model.stl','model.3mf','mesh.json','palette.json']
views=['front','rear','elevation','top','left_oblique']
with tempfile.TemporaryDirectory(prefix='hcu-rebuild-') as tmp:
 stage=Path(tmp)
 (stage/'previews').mkdir();(stage/'qa').mkdir()
 for n in ['build_model.py','render_model.py']:shutil.copy2(A/n,stage/n)
 subprocess.run([sys.executable,str(stage/'build_model.py')],check=True)
 subprocess.run([args.blender,'-b','-t',args.threads,'--python-exit-code','1','--python',str(stage/'render_model.py')],check=True)
 for n in core:
  if (stage/n).read_bytes()!=(A/n).read_bytes():raise ValueError(f'Core file differs: {n}')
 for n in views:check_view(n,stage/'previews'/(n+'.png'))
 R.mkdir(exist_ok=False);(R/'previews').mkdir()
 for n in core+['scene.blend']:shutil.copy2(stage/n,R/n)
 for n in views:shutil.copy2(A/'previews'/(n+'.webp'),R/'previews'/(n+'.webp'))
print('Four independently rebuilt core files and five independently rendered RGBA arrays match the release.')
