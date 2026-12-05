"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile
from PIL import Image
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
records=json.loads((A/'qa/render-manifest.json').read_text())['files']
proof=json.loads((A/'previews/render-proof.json').read_text())
migrated=('top', 'elevation', 'rear', 'left_oblique', 'front')
assert {r['path'] for r in records}=={f'previews/{name}.png' for name in ('front','rear','elevation','left_oblique','top')}
assert len(records)==5
expected_png=set()
for r in records:
    name=Path(r['path']).stem
    if name in migrated:
        current=f'previews/{name}.webp'
        view=proof['views'][name]
        assert view['asset']==current and view['legacy']==r['path'] and view['old_qa']==r
        assert view['legacy_sha256']==r['sha256'] and view['source_bytes']==r['bytes']
        assert sha(current)==view['asset_sha'] and (A/current).stat().st_size==view['asset_bytes']
        with Image.open(A/current) as im:
            assert im.format=='WEBP' and list(im.size)==view['dimensions']
            assert hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()==view['rgba_sha256']
    else:
        assert sha(r['path'])==r['sha256'] and (A/r['path']).stat().st_size==r['bytes']
        expected_png.add(Path(r['path']).name)
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==proof['views']['front']['legacy_sha256']
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert sha(name)==h
assert not list(A.rglob('*.pyc'))
assert {p.name for p in (A/'previews').glob('*.png')}==expected_png
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))
print('QA verified: original render records, preview files, and lossless WebP RGBA.')
