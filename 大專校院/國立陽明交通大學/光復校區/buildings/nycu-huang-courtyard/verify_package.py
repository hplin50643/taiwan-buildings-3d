"""Verify every active package byte, plus immutable historical PNG digest bindings."""
from pathlib import Path
import json,hashlib,zipfile,sys
sys.dont_write_bytecode=True
from preview_pixels import A,VIEWS,proof,validate
if not __debug__:raise SystemExit('Run with validation assertions enabled.')
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
v=proof()['views'];legacy={f'previews/{n}.png':r['archive_png_sha256'] for n,r in v.items()}
def signed(p):return legacy[p] if p in legacy else sha(p)
sums={n:h for h,n in (l.split('  ',1) for l in (A/'SHA256SUMS').read_text().splitlines())}
actual={p.relative_to(A).as_posix() for p in A.rglob('*') if p.is_file()}
assert set(sums)|{'SHA256SUMS'}==actual and all(sha(n)==h for n,h in sums.items())
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
for r in json.loads((A/'qa/render-manifest.json').read_text())['files']:assert signed(r['path'])==r['sha256']
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==signed('previews/front.png')
with zipfile.ZipFile(A/'model.3mf') as z:assert z.testzip() is None
for n,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert signed(n)==h,n
review=json.loads((A/'qa/source-visual-review.json').read_text());assert review['status'].startswith('PASS')
for n,r in review['artifacts'].items():assert signed(n)==r['sha256'],n
assert not any(p.suffix.lower() in ('.pyc','.jpg','.jpeg') for p in A.rglob('*'))
assert {p.name for p in (A/'previews').iterdir()}=={n+'.webp' for n in VIEWS}
validate()
print('PASS: active ledger, model and QA bindings, five lossless WebP pixels, and preserved archival digests.')


