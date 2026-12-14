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
 expected=json.loads((A/'qa/preview-webp.json').read_text())['views']['front']['archive_png_sha256']
 if hashlib.sha256(clean).hexdigest()!=expected:
  raise ValueError('Saved scene front no longer reproduces archived PNG bytes.')
print('Saved scene front reproduces archived PNG bytes; run verify_package.py to verify current WebP bytes and pixels.')
