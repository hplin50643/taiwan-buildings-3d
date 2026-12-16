"""Reopen delivered scene and rerender saved front camera; compare PNG pixels/bytes."""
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
 witness=json.loads((A/'qa/isolated-rebuild.json').read_text(encoding='utf-8'))
 if hashlib.sha256(clean).hexdigest()!=witness['files_identical']['previews/front.png']:
  raise ValueError('Reopened front camera render does not match the verified original PNG')
print('REOPENED SCENE FRONT CAMERA: EXACT ORIGINAL PNG SHA-256')
