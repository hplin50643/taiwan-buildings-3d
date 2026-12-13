"""Rerender the original saved camera without overwriting any published artifact."""
from pathlib import Path
import bpy,os,subprocess,tempfile
A=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(A/'scene.blend'))
with tempfile.TemporaryDirectory(prefix='rolling-saved-front-') as t:
    p=Path(t)/'front.png'
    bpy.context.scene.render.filepath=str(p)
    bpy.ops.render.render(write_still=True)
    subprocess.run([os.environ.get('MODEL_VERIFY_PYTHON','python3'),'-B',str(A/'preview_pixels.py'),'--reopened',str(p)],check=True)
