"""Reopen delivered scene and rerender saved front camera; check sealed front output and the corresponding WebP."""
import bpy,json,struct,hashlib,tempfile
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
 proof=json.loads((A/'DISPLAY-WEBP.json').read_text())
 front=next(v for v in proof['views'] if v['name']=='front')
 assert hashlib.sha256((A/'scene.blend').read_bytes()).hexdigest()==proof['model']['scene.blend']
 assert hashlib.sha256((A/front['full']).read_bytes()).hexdigest()==front['full_sha256']
 assert hashlib.sha256(clean).hexdigest()==front['old_png_sha256']
print('Saved front camera still reproduces the PNG bytes tied to the WebP conversion.')
