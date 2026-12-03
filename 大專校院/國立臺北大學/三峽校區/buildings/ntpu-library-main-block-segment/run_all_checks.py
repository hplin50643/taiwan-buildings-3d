"""Run final QA in order; no publication side effects."""
import os
from pathlib import Path
import subprocess
import sys

A = Path(__file__).resolve().parent
for name in ("qa_model.py", "check_features.py", "check_cavities.py", "verify_exchange.py"):
    subprocess.run([sys.executable, str(A / name)], check=True)
env = dict(os.environ, NTPU_CHECK_PYTHON=sys.executable)
for name in ("verify_scene.py", "verify_render.py"):
    subprocess.run(["blender", "-b", "-t", "4", "--python-exit-code", "1", "--python", str(A / name)], check=True, env=env)
print("ALL MODEL CHECKS PASSED; inspect retained thin warnings; not publication approval")
