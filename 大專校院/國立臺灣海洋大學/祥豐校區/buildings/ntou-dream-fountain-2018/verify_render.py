"""Reopen the delivered scene and verify the front camera against published WebP pixels."""
import bpy,os,subprocess,tempfile
from pathlib import Path
A=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(A/'scene.blend'))
with tempfile.TemporaryDirectory(prefix='dream-fountain-front-') as d:
    f=Path(d)/'front.png';bpy.context.scene.render.filepath=str(f);bpy.ops.render.render(write_still=True)
    subprocess.run([os.environ.get('MODEL_VERIFY_PYTHON','python3'),'-B',str(A/'preview_pixels.py'),str(f),'front'],check=True)
print('Verified saved Blender front against published pixels.')
