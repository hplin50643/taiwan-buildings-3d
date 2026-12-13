"""Blender entrypoint: reopen the delivered scene without altering it, then render one temp PNG."""
from pathlib import Path
import bpy,sys
args=sys.argv[sys.argv.index('--')+1:]
assert len(args)==2
scene,dst=map(lambda s:Path(s).resolve(),args)
assert scene.is_file() and not dst.exists() and dst.suffix.lower()=='.png' and scene.parent not in dst.parents
bpy.ops.wm.open_mainfile(filepath=str(scene))
s=bpy.context.scene
assert s.camera and not s.render.use_stamp and not bpy.data.libraries
assert s.render.image_settings.file_format=='PNG'
s.render.filepath=str(dst)
bpy.ops.render.render(write_still=True)
assert dst.is_file()
