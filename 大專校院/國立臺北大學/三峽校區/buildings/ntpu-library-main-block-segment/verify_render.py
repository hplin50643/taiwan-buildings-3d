"""Reopen delivered scene and verify its front camera against the lossless WebP."""
import os
from pathlib import Path
import subprocess
import tempfile

import bpy

A = Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(A / "scene.blend"), load_ui=False)
with tempfile.TemporaryDirectory() as folder:
    rendered = Path(folder) / "front.png"
    bpy.context.scene.render.filepath = str(rendered)
    bpy.ops.render.render(write_still=True)
    subprocess.run(
        [os.environ.get("NTPU_CHECK_PYTHON", "python3"), str(A / "check_display_rgba.py"), str(A), "front", str(rendered)],
        check=True,
    )
