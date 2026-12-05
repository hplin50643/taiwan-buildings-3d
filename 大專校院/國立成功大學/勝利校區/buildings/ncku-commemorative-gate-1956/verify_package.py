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
top=proof['views']['top']
original_top='previews/top.png'
current_top='previews/top.webp'
assert top['asset']==current_top and top['legacy']==original_top
assert {r['path'] for r in records}=={f'previews/{name}.png' for name in ('front','rear','elevation','left_oblique','top')}
assert len(records)==5
for r in records:
    if r['path']==original_top:
        assert top['old_qa']==r
        assert top['legacy_sha256']==r['sha256'] and top['source_bytes']==r['bytes']
        assert sha(current_top)==top['asset_sha'] and (A/current_top).stat().st_size==top['asset_bytes']
        with Image.open(A/current_top) as im:
            assert im.format=='WEBP' and list(im.size)==top['dimensions']
            assert hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()==top['rgba_sha256']
    else:
        assert sha(r['path'])==r['sha256']
expected_png={Path(r['path']).name for r in records if r['path']!=original_top}
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==sha('previews/front.png')
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert sha(name)==h
assert not list(A.rglob('*.pyc'))
assert {p.name for p in (A/'previews').glob('*.png')}==expected_png
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))
print('QA verified: four original PNGs, lossless WebP top, and no reference JPEGs.')
