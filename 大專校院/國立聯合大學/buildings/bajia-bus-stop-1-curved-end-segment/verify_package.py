"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile,sys
sys.dont_write_bytecode=True
from verify_display import check
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
check(None)
proof=json.loads((A/'display/preview-proof.json').read_text())['views']
archived={v['png_path']:v['png_sha256'] for v in proof.values()}
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==archived['previews/front.png']
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert sha(name)==h
for name,h in json.loads((A/'qa/source-visual-review.json').read_text())['artifacts_sha256'].items():assert (archived[name] if name in archived else sha(name))==h
assert not list(A.rglob('*.pyc'))
assert len(list((A/'previews').glob('*.webp')))==5 and not list((A/'previews').glob('*.png'))
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))
print('Current QA verified against native files and five WebPs; historical PNG evidence matched.')
