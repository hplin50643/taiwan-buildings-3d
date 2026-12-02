import bpy,sys,json
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
out.mkdir(parents=True, exist_ok=True)
s=bpy.context.scene
qa=json.loads((root/'side-color-20261120/framing-QA.json').read_text())
s.render.engine='BLENDER_WORKBENCH'
s.display.shading.light='STUDIO';s.display.shading.studiolight_rotate_z=.35;s.display.shading.color_type='MATERIAL'
s.display.shading.show_shadows=False;s.display.shading.show_cavity=False;s.display.shading.cavity_type='BOTH'
s.display.shading.curvature_ridge_factor=1.5;s.display.shading.curvature_valley_factor=1.2
s.display.shading.show_specular_highlight=True;s.display.shading.background_type='WORLD'
s.world.color=(.70,.70,.70);s.view_settings.view_transform='Standard';s.render.dither_intensity=0
s.render.resolution_x=1000;s.render.resolution_y=750;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.film_transparent=False
cam=s.camera;cam.data.type='ORTHO'
for name,q in qa.items():
 cam.location=q['camera'];cam.rotation_euler=(Vector(q['look_at'])-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=q['orthographic_scale']
 s.render.filepath=str(out/(name+'.png'));bpy.ops.render.render(write_still=True)
