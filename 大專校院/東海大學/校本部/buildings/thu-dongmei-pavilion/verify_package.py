"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile,subprocess,sys
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
subprocess.run([sys.executable,str(A/'verify_webp.py')],check=True)
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():
 if not name.startswith('previews/'):assert sha(name)==h
review=json.loads((A/'qa/source-visual-review.json').read_text());assert review['status'].startswith('PASS'),review['status']
for name,h in review['artifacts'].items():
 if not name.startswith('previews/'):assert sha(name)==h['sha256']
sums=[line.split('  ',1) for line in (A/'SHA256SUMS').read_text().splitlines()]
assert len(sums)==len({name for _,name in sums})
for expected,name in sums:assert sha(name)==expected,name
assert not list(A.rglob('*.pyc'))
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))
print('Current package and five lossless WebPs verified; original PNG hashes remain bound to the unmodified historical QA; no reference JPEGs.')
