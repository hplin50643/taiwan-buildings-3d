"""Check current package checksums and relationships to unchanged historical QA evidence."""
from pathlib import Path
import json,hashlib,zipfile,os
from verify_previews import load_proof,check_webp
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
j=lambda p:json.loads((A/p).read_text())
ledger={n:h for h,n in (line.split(maxsplit=1) for line in (A/'SHA256SUMS').read_text().splitlines())}
assert all(sha(n)==h for n,h in ledger.items())
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:
    assert j(f)[k]==stl,f
assert j('qa/scene-validation.json')['scene_sha256']==sha('scene.blend')
with zipfile.ZipFile(A/'model.3mf') as z:assert z.testzip() is None
proof,rows=load_proof()
for path,h in proof['core'].items():assert sha(path)==h
for path in ('qa/isolated-rebuild.json','qa/render-manifest.json','qa/render-reopen-validation.json','qa/source-visual-review.json'):
    assert sha(path)==proof['historical_files'][path]['sha256']
render=j('qa/render-manifest.json'); render_rows={r['path']:r for r in render['files']}
rebuild=j('qa/isolated-rebuild.json')
review=j('qa/source-visual-review.json'); assert review['status'].startswith('PASS')
png={r['png']:r for r in rows}
assert set(render_rows)==set(png) and set(render['resolution'])=={1200}
assert set(rebuild['files_identical'])=={'model.stl','model.3mf','mesh.json','palette.json'}|set(png)
assert rebuild['all_five_previews_identical'] is True
for n,h in rebuild['files_identical'].items():assert (png[n]['png_sha256'] if n in png else sha(n))==h,n
for n,h in rebuild['delivered_generators_sha256'].items():
    assert (proof['historical_files'][n]['sha256'] if n in proof['historical_files'] else sha(n))==h,n
for n,h in review['artifacts'].items(): assert (png[n]['png_sha256'] if n in png else sha(n))==h['sha256'],n
assert j('qa/render-reopen-validation.json')['front_sha256']==png['previews/front.png']['png_sha256']
for n,r in png.items():
    assert r['png_sha256']==render_rows[n]['sha256'] and r['png_bytes']==render_rows[n]['bytes']
    assert not (A/n).exists() and r['webp'] in ledger
    check_webp(r)
assert len(list((A/'previews').glob('*.webp')))==5
for p in A.rglob('*'):
    if p.is_file():assert p.suffix.lower() not in {'.jpg','.jpeg','.pdf','.html','.png'},p
print('Verified all package hashes, five lossless full-size WebPs, and immutable historical PNG cross-bindings.')
