import bpy, json, sys
from pathlib import Path
from mathutils import Vector
from collections import Counter
p=Path(bpy.data.filepath).resolve()
qa=json.loads((p.parent/'framing-QA.json').read_text())
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(parents=True,exist_ok=True)
s=bpy.context.scene; cam=s.camera
assert Counter(f.material_index for f in bpy.data.objects['Printable_VNU'].data.polygons)=={0:1624,1:90}
assert s.render.engine=='BLENDER_WORKBENCH'
for key in ('after-right-overview','after-right-wall-detail'):
 q=qa[key];cam.location=q['camera_location'];cam.rotation_euler=(Vector(q['camera_aim'])-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=q['orthographic_scale']
 bpy.context.view_layer.update()
 s.render.filepath=str(out/(key+'.png'));bpy.ops.render.render(write_still=True)
