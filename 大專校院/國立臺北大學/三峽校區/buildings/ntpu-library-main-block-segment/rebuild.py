"""Rebuild in a new directory and compare four core files and five decoded views."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

from check_display_rgba import compare_view

A = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--blender", default="blender")
parser.add_argument("--threads", default="4")
args = parser.parse_args()
R = args.output.resolve()
if R == A or R.exists():
    parser.error("Use a new output directory, never the delivered model directory")
R.mkdir(parents=True)
(R / "previews").mkdir()
(R / "qa").mkdir()
generators = ("build_model.py", "render_model.py")
for name in generators:
    shutil.copy2(A / name, R / name)
subprocess.run([sys.executable, str(R / generators[0])], check=True)
subprocess.run([args.blender, "-b", "-t", args.threads, "--python-exit-code", "1", "--python", str(R / generators[1])], check=True)
files = {}
for name in ("model.stl", "model.3mf", "mesh.json", "palette.json"):
    expected = (A / name).read_bytes()
    if (R / name).read_bytes() != expected:
        raise ValueError(f"{name}: core file bytes mismatch")
    files[name] = hashlib.sha256(expected).hexdigest()
rgba = {name: compare_view(A, name, R / "previews" / (name + ".png")) for name in ("front", "rear", "elevation", "top", "left_oblique")}
(R / "qa/current-rebuild.json").write_text(json.dumps(
    {"core_files_exact_sha256": files, "display_views_exact_rgba_sha256": rgba,
     "generator_sha256": {name: hashlib.sha256((A / name).read_bytes()).hexdigest() for name in generators}},
    indent=2,
) + "\n")
print("INDEPENDENT REBUILD: FOUR CORE FILES BYTE-EXACT; FIVE LOSSLESS WEBP VIEWS RGBA-EXACT")
