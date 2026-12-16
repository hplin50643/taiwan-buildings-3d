"""Run current WebP and native MUST package checks without writing historical QA."""
from pathlib import Path
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

A = Path(__file__).resolve().parent
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('--exchange-python', default=sys.executable)
cli.add_argument('--blender', default='blender')
cli.add_argument('--rebuild-dir', type=Path)
args = cli.parse_args()

subprocess.run([sys.executable, str(A/'verify_webp_previews.py')], check=True)
with tempfile.TemporaryDirectory(prefix='must-fountain-qa-') as temp:
    scratch = Path(temp)/'package'
    shutil.copytree(A, scratch)
    for name in ['qa_model.py', 'check_features.py']:
        subprocess.run([sys.executable, str(scratch/name)], check=True)
    env = dict(os.environ, BUILD_PYTHON=sys.executable)
    subprocess.run([args.exchange_python, str(scratch/'verify_exchange.py')], env=env, check=True)
    for name in ['verify_scene.py', 'verify_render.py']:
        subprocess.run([args.blender, '-b', '-t', '4', '--python-exit-code', '1',
                        '--python', str(scratch/name)], check=True)
if args.rebuild_dir:
    subprocess.run([sys.executable, str(A/'rebuild.py'), '--output', str(args.rebuild_dir),
                    '--blender', args.blender, '--threads', '4'], check=True)
print('MUST FOUNTAIN WEBP / RAW MESH / EXCHANGE / SCENE / RENDER CHECKS PASS; NO PHYSICAL PRINT CLAIM')
