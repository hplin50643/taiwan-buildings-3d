"""Reopen delivered scene and rerender saved front camera; compare RGBA to the released WebP."""
import bpy,json,struct,hashlib,tempfile,subprocess,sys
from pathlib import Path
A=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(A/'scene.blend'))
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/'front.png';bpy.context.scene.render.filepath=str(p);bpy.ops.render.render(write_still=True)
 raw=p.read_bytes();clean=raw[:8];pos=8
 while pos<len(raw):
  n=struct.unpack('>I',raw[pos:pos+4])[0];kind=raw[pos+4:pos+8]
  if kind not in [b'tEXt',b'zTXt',b'iTXt',b'eXIf']:clean+=raw[pos:pos+n+12]
  pos+=n+12
 expected=json.loads((A/'qa/lossless-preview-proof.json').read_text())['views']['front']['historical_png_sha256']
 if hashlib.sha256(clean).hexdigest()!=expected:
  raise ValueError('Reopened front render differs from the unchanged historical PNG proof')
 args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
 subprocess.run([args[0] if args else 'python3',str(A/'preview_pixels.py'),'front',str(p)],check=True)
print('Saved scene front matches historical bytes and current WebP decoded RGBA; original proof unchanged.')
