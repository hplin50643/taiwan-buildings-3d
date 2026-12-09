"""Verify current WebP previews or reproduce their exact RGBA from Blender."""
from pathlib import Path
from PIL import Image
import argparse,hashlib,json,shutil,subprocess,tempfile
d=Path(__file__).resolve().parent
proof=json.loads((d/'appearance/display/preview-proof.json').read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def pix(p):
    with Image.open(p) as z:
        return list(z.size),hashlib.sha256(z.convert('RGBA').tobytes()).hexdigest()
opt=argparse.ArgumentParser(description=__doc__)
opt.add_argument('--rebuild',action='store_true')
opt.add_argument('--blender',default='blender')
args=opt.parse_args()
for name,hash_ in proof['models'].items():
    if sha(d/name)!=hash_: raise ValueError(name)
for key,v in proof['views'].items():
    if (sha(d/v['webp'])!=v['webp_sha256'] or sha(d/v['thumbnail'])!=v['thumbnail_sha256'] or pix(d/v['webp'])!=(v['size'],v['rgba_sha256']) or pix(d/v['thumbnail'])[0]!=v['thumbnail_size']):
        raise ValueError(key)
if args.rebuild:
    with tempfile.TemporaryDirectory(prefix='preview-') as a:
        a=Path(a)
        for name in ['scene.blend','model.stl','build_appearance.py']:shutil.copyfile(d/name,a/name)
        subprocess.run([args.blender,'-b','-t','1','--python-exit-code','19','-P','build_appearance.py'],cwd=a,check=True)
        for key,v in proof['views'].items():
            if pix(a/v['source_path'])!=(v['size'],v['rgba_sha256']): raise ValueError(key)
        for name in ['appearance.3mf','appearance-materials.json','render-cameras.json']:
            if sha(a/name)!=proof['models'][name]: raise ValueError(name)
print(f'{len(proof["views"])} WebP previews verified.')
