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
 proof=json.loads((A/'display/preview-proof.json').read_text())['views']['front']
 assert len(clean)==proof['png_bytes'] and hashlib.sha256(clean).hexdigest()==proof['png_sha256']
 frozen=json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']
 assert hashlib.sha256(clean).hexdigest()==frozen
 if (A/'previews/front.png').is_file(): assert clean==(A/'previews/front.png').read_bytes()
print('Reopened Blender render matches the frozen PNG evidence.')
