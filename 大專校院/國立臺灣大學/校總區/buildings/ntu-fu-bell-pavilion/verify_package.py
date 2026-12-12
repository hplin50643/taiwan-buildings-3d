"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile,subprocess,sys
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
proof=json.loads((A/'display/lossless-proof.json').read_text())['views']
png={r['original_png']:r['png_sha256'] for r in proof.values()}
def check(n):return png[n] if n in png else sha(n)
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
for r in json.loads((A/'qa/render-manifest.json').read_text())['files']:assert check(r['path'])==r['sha256']
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==check('previews/front.png')
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert check(name)==h
review=json.loads((A/'qa/source-visual-review.json').read_text());assert sha('model.stl')==review['model_stl_sha256'];assert sha('scene.blend')==review['scene_blend_sha256']
for name,h in review['preview_sha256'].items():assert check(name)==h
assert not list(A.rglob('*.pyc'))
assert not list((A/'previews').glob('*.png'))
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))


assert len(json.loads((A/'qa/render-reopen-validation.json').read_text())['files_identical'])==5
for n,h in json.loads((A/'qa/render-reopen-validation.json').read_text())['files_identical'].items():assert check(n)==h

subprocess.run([sys.executable,'-B',str(A/'verify_full_webp.py'),'--strict-retired'],check=True)
print('Model, signed five-view history and current WebP verified.')
