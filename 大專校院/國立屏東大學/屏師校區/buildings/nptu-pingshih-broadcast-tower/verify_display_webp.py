"""Verify this public gallery and optionally reproduce it from isolated Blender PNG outputs."""
from pathlib import Path
import argparse
import hashlib
import json
from PIL import Image

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--package', type=Path, default=Path(__file__).resolve().parent)
p.add_argument('--rerender', type=Path, help='Root of a separate Blender output, containing previews/ and render-manifest.json')
a = p.parse_args()
base = a.package
proof = json.loads((base/'display-proof.json').read_text())
sha = lambda b: hashlib.sha256(b).hexdigest()
digest = lambda f: sha(f.read_bytes())
manifest = json.loads((base/'render-manifest.json').read_text())
expected = {v['name']: v for v in manifest['views']}
rows = proof['views']
assert set(expected) == {r['angle'] for r in rows} and len(expected) == len(rows) == 6
assert proof['model'] == 'mesh-data.npz' and digest(base / proof['model']) == proof['model_sha256']
assert proof['script'] == 'render_model.py' and digest(base / proof['script']) == proof['script_sha256']
if a.rerender:
    assert json.loads((a.rerender/'render-manifest.json').read_text()) == manifest
for r in rows:
    name = r['angle']
    full = base/'display'/f'{name}.webp'
    thumb = base/'display'/f'{name}-640.webp'
    with Image.open(full) as f, Image.open(thumb) as t:
        assert f.format == t.format == 'WEBP'
        assert digest(full) == r['lossless_sha256'] and full.stat().st_size == r['lossless_bytes']
        assert digest(thumb) == r['thumbnail_sha256'] and thumb.stat().st_size == r['thumbnail_bytes']
        im = f.convert('RGBA')
        assert list(im.size) == r['size'] and sha(im.tobytes()) == r['decoded_rgba_sha256']
        scaled = im.copy()
        scaled.thumbnail((640, 640), Image.Resampling.LANCZOS)
        assert t.size == scaled.size and t.convert('RGBA').getchannel('A').tobytes() == scaled.getchannel('A').tobytes()
    if a.rerender:
        png = a.rerender/'previews'/f'{name}.png'
        rec = json.loads(png.with_suffix('.render.json').read_text())
        assert rec['png_sha256'] == digest(png) and rec['mesh_sha256'] == proof['model_sha256'] and rec['renderer_script_sha256'] == proof['script_sha256']
        assert all(rec[k] == expected[name][k] for k in ('camera', 'target', 'ortho_scale'))
        with Image.open(png) as im:
            assert rec['resolution'] == r['size'] == list(im.size)
            assert sha(im.convert('RGBA').tobytes()) == r['decoded_rgba_sha256']
print(f'{len(rows)} views verified' + (' against isolated Blender renderings' if a.rerender else ''))
