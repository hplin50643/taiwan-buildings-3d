"""Reopen delivered scene; deterministic all-five-view byte comparison."""
import bpy,json,struct,hashlib,tempfile
from pathlib import Path
from mathutils import Vector
A=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(A/'scene.blend'))
results={}
with tempfile.TemporaryDirectory() as td:
 for r in json.loads((A/'qa/render-manifest.json').read_text())['files']:
  scene=bpy.context.scene;cam=scene.camera;cam.location=r['camera'];cam.rotation_euler=(Vector(r['target'])-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=r['ortho_scale'];bpy.context.view_layer.update()
  p=Path(td)/Path(r['path']).name;scene.render.filepath=str(p);bpy.ops.render.render(write_still=True)
  raw=p.read_bytes();clean=raw[:8];pos=8
  while pos<len(raw):
   n=struct.unpack('>I',raw[pos:pos+4])[0];kind=raw[pos+4:pos+8]
   if kind not in [b'tEXt',b'zTXt',b'iTXt',b'eXIf']:clean+=raw[pos:pos+n+12]
   pos+=n+12
  assert hashlib.sha256(clean).hexdigest()==r['sha256'] and len(clean)==r['bytes'],r['path'];results[r['path']]=hashlib.sha256(clean).hexdigest()
signed=json.loads((A/'qa/render-reopen-validation.json').read_text())
assert signed['all_five_camera_reopen_render_exact'] and results==signed['files_identical']
current=json.loads((A/'display/lossless-proof.json').read_text())['views']
assert results=={x['original_png']:x['png_sha256'] for x in current.values()}
print('Reopened delivered scene: native bytes match all five historical PNG hashes without overwriting the package.')
