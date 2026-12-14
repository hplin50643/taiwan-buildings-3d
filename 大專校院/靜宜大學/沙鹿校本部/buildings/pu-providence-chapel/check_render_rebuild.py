"""Verify public WebP against a fresh render from the exact delivered STL."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import tempfile

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parent

def sha(b):
    return hashlib.sha256(b).hexdigest()

proof = json.loads((R / 'render-proof-webp.json').read_text(encoding='utf-8'))
assert proof['schema'] == 'current-display-webp-v1'
stl = sha((R / 'model.stl').read_bytes())
render = sha((R / 'render_preview.py').read_bytes())
assert (stl, render) == (proof['stl_sha256'], proof['render_script_sha256'])
assert {row['view'] for row in proof['views']} == {'front', 'rear', 'left', 'right', 'top', 'elevation', 'aerial'} and len(proof['views']) == 7
rows = []
with tempfile.TemporaryDirectory() as work:
    T = Path(work)
    for f in ('model.stl', 'render_preview.py'):
        shutil.copyfile(R / f, T / f)
    subprocess.run(['blender', '-b', '--factory-startup', '--disable-autoexec', '-t', '4', '-P', str(T / 'render_preview.py')], check=True, capture_output=True)
    for row in proof['views']:
        name = row['view']
        assert row['full_webp'] == f'previews/{name}.webp'
        assert row['display_webp'] == f'display/{name}-640.webp'
        p, d = R / row['full_webp'], R / row['display_webp']
        with Image.open(p) as raw:
            assert raw.format == 'WEBP'
            a = np.asarray(raw.convert('RGBA'))
        with Image.open(d) as thumb:
            assert thumb.format == 'WEBP' and thumb.size == tuple(row['display_dimensions'])
        with Image.open(T / 'previews' / f'{name}.png') as img:
            b = np.asarray(img.convert('RGBA'))
        checks = {
            'dimensions_1200x900': a.shape == (900, 1200, 4),
            'nonblank': len(np.unique(a[:, :, :3].reshape(-1, 3), axis=0)) > 100,
            'full_webp_file_matches': p.stat().st_size == row['full_bytes'] and sha(p.read_bytes()) == row['full_sha256'],
            'display_webp_file_matches': d.stat().st_size == row['display_bytes'] and sha(d.read_bytes()) == row['display_sha256'],
            'archive_rgba_matches': sha(a.tobytes()) == row['rgba_sha256'],
            'independent_render_pixels_identical': bool(np.array_equal(a, b)),
        }
        assert all(checks.values()), (name, checks)
        rows.append({'view': name, 'file': row['full_webp'], 'sha256': row['full_sha256'], 'pixel_sha256': row['rgba_sha256'], 'checks': checks})
report = {'passed': True, 'checks': {'seven_actual_stl_images_verified': len(rows) == 7, 'all_independent_pixel_rebuilds_match': all(r['checks']['independent_render_pixels_identical'] for r in rows)}, 'stl_sha256': stl, 'render_script_sha256': render, 'views': rows, 'limits': 'Pixel identity verifies rendering of the delivered STL, not architecture or printability.'}
(R / 'render-manifest-webp.generated.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
print(json.dumps(report, indent=2))
