"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile,subprocess,sys
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
proof=json.loads((A/'display/lossless-proof.json').read_text())['views']
png={f'previews/{k}.png':v['png_sha256'] for k,v in proof.items()}
def check(n):return png[n] if n in png else sha(n)
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
for r in json.loads((A/'qa/render-manifest.json').read_text())['files']:assert check(r['path'])==r['sha256']
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==check('previews/front.png')
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert check(name)==h
review=json.loads((A/'qa/source-visual-review.json').read_text());assert review['status'].startswith('PASS'),review['status']
for name,h in review['artifacts'].items():assert check(name)==h['sha256']
assert not list(A.rglob('*.pyc'))
assert not list((A/'previews').glob('*.png'))
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))


for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['delivered_generators_sha256'].items():assert check(name)==h
assert not list(A.rglob('*.pdf')) and not list(A.rglob('*.html'))

subprocess.run([sys.executable,'-B',str(A/'verify_full_webp.py'),'--strict-retired'],check=True)
print('All current QA and historic native bindings verified; five full-size WebP views.')
