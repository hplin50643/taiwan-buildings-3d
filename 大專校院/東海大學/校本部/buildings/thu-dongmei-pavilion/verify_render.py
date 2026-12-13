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
 claim=json.loads((A/'display/lossless-proof.json').read_text())['views']['front']
 assert len(clean)==claim['source_bytes'] and hashlib.sha256(clean).hexdigest()==claim['source_sha256']
receipt=json.loads((A/'qa/render-reopen-validation.json').read_text())
assert receipt['scene_front_camera_reopen_render_exact'] and receipt['front_sha256']==hashlib.sha256(clean).hexdigest()
print('Saved Blender scene regenerates the originally signed native front PNG bytes.')
