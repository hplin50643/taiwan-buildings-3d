"""Verify released artifacts, keep historical signed PNG receipts as archival digests."""
from pathlib import Path
import json,hashlib,zipfile,sys
sys.dont_write_bytecode=True
from preview_pixels import A,VIEWS,rgba
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
e=json.loads((A/'qa/preview-webp.json').read_text())
v=e['views'];assert set(v)==set(VIEWS)
legacy={r['archive_png']:r['archive_png_sha256'] for r in v.values()}
def signed(p):return legacy[p] if p in legacy else sha(p)
sums={n:h for h,n in (l.split('  ',1) for l in (A/'SHA256SUMS').read_text().splitlines())}
actual={p.relative_to(A).as_posix() for p in A.rglob('*') if p.is_file()}
assert set(sums)|{'SHA256SUMS'}==actual and all(sha(n)==h for n,h in sums.items())
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
for r in json.loads((A/'qa/render-manifest.json').read_text())['files']:assert signed(r['path'])==r['sha256']
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==signed('previews/front.png')
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
rebuild=json.loads((A/'qa/isolated-rebuild.json').read_text())
for n,h in rebuild['files_identical'].items():assert signed(n)==h,n
for n,h in rebuild['delivered_generators_sha256'].items():assert sha(n)==h,n
review=json.loads((A/'qa/source-visual-review.json').read_text());assert review['status'].startswith('PASS')
for n,h in review['artifacts'].items():assert signed(n)==h['sha256'],n
assert set(p.name for p in (A/'previews').iterdir())=={n+'.webp' for n in VIEWS}
for n,r in v.items():
    p=A/'previews'/(n+'.webp')
    assert p.read_bytes()[12:16]==b'VP8L' and rgba(p)==(r['dimensions'],r['rgba_sha256']) and sha('previews/'+p.name)==r['webp_sha256']
assert not any(p.suffix.lower() in ('.pyc','.jpg','.jpeg','.pdf','.html') for p in A.rglob('*'))
print('Verified delivered bytes and five lossless WebP pixel checksums, including archive digest bindings.')
