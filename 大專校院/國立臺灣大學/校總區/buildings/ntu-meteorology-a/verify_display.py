from pathlib import Path
from PIL import Image
import hashlib,json,sys
P=Path(__file__).resolve().parent
m=json.loads((P/'display/preview-proof.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
active={n:h for h,n in (line.split(maxsplit=1) for line in (P/'PUBLIC-MODEL-SHA256SUMS').read_text().splitlines() if line.strip())}
manifest=json.loads((P/'MANIFEST.json').read_text())
listed={r['file']:r for r in manifest['files']}
assert set(listed)==set(active)-{'MANIFEST.json'}
for n,h in active.items():
 f=P/n
 assert sha(f.read_bytes())==h,n
 if n!='MANIFEST.json':assert listed[n]['bytes']==f.stat().st_size and listed[n]['sha256']==h,n
for n,h in (m['model_sha256']|m['input_qa']).items():assert sha((P/n).read_bytes())==h,n
for n,x in m['views'].items():
 for k in ('thumb','lossless'):
  f=P/'display'/x[k]
  if k=='thumb' and 'thumb_repo_path' in x:f=P.parents[4]/x['thumb_repo_path']
  assert sha(f.read_bytes())==x[k+'_sha256'] and f.stat().st_size==x[k+'_bytes'],n
 with Image.open(P/'display'/x['lossless']) as i:
  assert list(i.size)==x['pixels'] and sha(i.convert('RGBA').tobytes())==x['model_rgba_sha256'],n
 if len(sys.argv)>1:
  with Image.open(Path(sys.argv[1])/x['source']) as i:assert sha(i.convert('RGBA').tobytes())==x['model_rgba_sha256'],n
print('10 exact full-size WebP displays, active public SHA/manifest and model bindings')
