"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile
from PIL import Image
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
proof=json.loads((A/'display/render-proof.json').read_text())
assert proof['scene']['scene']==sha('scene.blend')
assert proof['scene']['proof']==sha('qa/render-manifest.json')
views={v['original_path']:v for v in proof['images']}
records={r['path']:r for r in json.loads((A/'qa/render-manifest.json').read_text())['files']}
migrated={f'previews/{n}.png' for n in ('front','rear','top','left_oblique')}
expected={f'previews/{v}.png' for v in ('front','top','rear','elevation','left_oblique')}
assert len(proof['images'])==len(views)==5 and set(views)==set(records)==expected
for n,r in records.items():
    v=views[n]
    assert r['sha256']==v['png_sha256'] and sha(v['thumb_path'])==v['thumb_sha256']
    if n in migrated:
        current=n.removesuffix('.png')+'.webp'
        assert v['current_path']==current and sha(current)==v['current_sha256']
        assert (A/current).stat().st_size==v['current_bytes']
        with Image.open(A/current) as im:
            assert im.format=='WEBP' and list(im.size)==v['dimensions']
            assert hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()==v['rgba_sha256']
    else:
        assert sha(n)==r['sha256'] and (A/n).stat().st_size==r['bytes']
def historical_sha(n):
    return records[n]['sha256'] if n in migrated else sha(n)
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==historical_sha('previews/front.png')
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert historical_sha(name)==h
review=json.loads((A/'qa/source-visual-review.json').read_text());assert review['status'].startswith('PASS'),review['status']
for name,h in review['artifacts'].items():assert historical_sha(name)==h['sha256']
assert not list(A.rglob('*.pyc'))
assert {p.relative_to(A).as_posix() for p in (A/'previews').glob('*.png')}==expected-migrated
assert {p.relative_to(A).as_posix() for p in (A/'previews').glob('*.webp')}=={p.removesuffix('.png')+'.webp' for p in migrated}
assert all(not (A/r).exists() for r in migrated)
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))
print('Immutable QA records, current image hashes, and lossless RGBA verified.')

for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['delivered_generators_sha256'].items():assert sha(name)==h
assert not list(A.rglob('*.pdf')) and not list(A.rglob('*.html'))

identity=json.loads((A/'qa/identity-validation.json').read_text());assert identity['status']=='PASS'
for row in identity['checked_text_files']:assert sha(row['path'])==row['sha256'],row['path']
