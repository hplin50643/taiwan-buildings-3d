"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile
from PIL import Image
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
proof=json.loads((A/'display/lossless-proof.json').read_text())
views=proof['views']
assert len(views)==5
for n,v in views.items():
 assert not (A/n).exists(),n
 w=A/v['webp']; data=w.read_bytes()
 assert data[12:16]==b'VP8L' and len(data)==v['webp_size'] and sha(v['webp'])==v['webp_sha256'],n
 with Image.open(w) as i:
  assert i.format=='WEBP' and list(i.size)==v['size']
  assert hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()==v['rgba_sha256'],n
def prior(n):return views[n]['png_sha256'] if n in views else sha(n)
for r in json.loads((A/'qa/render-manifest.json').read_text())['files']:assert prior(r['path'])==r['sha256']
assert json.loads((A/'qa/render-reopen-validation.json').read_text())['front_sha256']==prior('previews/front.png')
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
for name,h in json.loads((A/'qa/isolated-rebuild.json').read_text())['files_identical'].items():assert prior(name)==h
review=json.loads((A/'qa/source-visual-review.json').read_text());assert review['status'].startswith('PASS'),review['status']
for name,h in review['artifacts'].items():assert prior(name)==h['sha256']
for line in (A/'SHA256SUMS').read_text().splitlines():
 h,n=line.split(maxsplit=1)
 assert sha(n)==h,n
assert not list(A.rglob('*.pyc'))
assert len(list((A/'previews').glob('*.webp')))==5 and not list((A/'previews').glob('*.png'))
assert not list(A.rglob('*.jpg')) and not list(A.rglob('*.jpeg'))
print('Current native-file checks, historical QA references and five current lossless preview hashes/pixels verified.')
