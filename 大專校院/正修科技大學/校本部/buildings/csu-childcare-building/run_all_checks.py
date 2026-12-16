"""Run current WebP and native CSU package checks without writing historical QA."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

A = Path(__file__).resolve().parent
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('--lib3mf-python', required=True)
cli.add_argument('--blender', default='blender')
args = cli.parse_args()

subprocess.run([sys.executable, str(A/'verify_webp_previews.py')], check=True)
with tempfile.TemporaryDirectory(prefix='csu-childcare-qa-') as temp:
    scratch = Path(temp)/'package'
    shutil.copytree(A, scratch)
    for name in ['qa_model.py', 'check_features.py']:
        subprocess.run([sys.executable, str(scratch/name)], check=True)
    env = dict(os.environ, BUILD_PYTHON=sys.executable)
    subprocess.run([args.lib3mf_python, str(scratch/'verify_exchange.py')], env=env, check=True)
    for name in ['verify_scene.py', 'verify_render.py']:
        subprocess.run([args.blender, '-b', '-t', '4', '--python-exit-code', '1',
                        '--python', str(scratch/name)], check=True)
print('CSU CHILDCARE WEBP / RAW MESH / EXCHANGE / SCENE / RENDER CHECKS PASS; NO PHYSICAL PRINT CLAIM')
