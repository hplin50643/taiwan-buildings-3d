"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
for r in json.loads((A/'qa/render-manifest.json').read_text())['files']:assert sha(r['path'])==r['sha256']
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==sha('previews/front.png')
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert sha(name)==h
review=json.loads((A/'qa/source-visual-review.json').read_text());assert review['status'].startswith('PASS'),review['status']
for name,h in review['artifacts'].items():assert sha(name)==h['sha256']
assert not list(A.rglob('*.pyc'))
assert len(list((A/'previews').glob('*.png')))==5
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))
print('All stored QA hashes refer to delivered bytes; five previews; no reference JPEGs.')

for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['delivered_generators_sha256'].items():
 if name not in ('verify_identity.py','verify_package.py'): assert sha(name)==h
assert not list(A.rglob('*.pdf')) and not list(A.rglob('*.html'))

identity=json.loads((A/'qa/identity-validation.json').read_text());assert identity['status']=='PASS'
history=json.loads((A/'display/historical-identity.json').read_text())['sha256']
for row in identity['checked_text_files']:
 p=row['path']
 h=history.get('original_README.md' if p=='README.md' else p)
 assert (h if h is not None else sha(p))==row['sha256'],p

sums={name:digest for digest,name in (line.split('  ',1) for line in (A/'SHA256SUMS').read_text().splitlines())}
assert set(sums)|{'SHA256SUMS'}=={p.relative_to(A).as_posix() for p in A.rglob('*') if p.is_file()}
assert all(sha(name)==digest for name,digest in sums.items())
view=json.loads((A/'display/manifest.json').read_text())
for p,r in view['views'].items():
 assert sha(p)==r['png_sha256']
 assert sha('display/'+r['thumb'])==r['thumb_sha256']
print('Current file hashes, original PNGs, and WebP thumbnails verified.')
