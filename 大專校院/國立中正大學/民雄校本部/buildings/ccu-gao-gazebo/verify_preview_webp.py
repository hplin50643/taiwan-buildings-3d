"""Check published full-size WebP and optional fresh-render decoded equality."""
from pathlib import Path
from PIL import Image
import hashlib,json,sys,re
R=Path(__file__).resolve().parent
D=json.loads((R/'display/lossless-proof.json').read_bytes())
S=lambda b:hashlib.sha256(b).hexdigest()
j=json.loads((R/'render-manifest.json').read_bytes())
assert len(D['views'])==len(j['views'])==6
assert re.fullmatch('[0-9a-f]{40}',D['archive_commit'])
assert all(S((R/k).read_bytes())==h for k,h in D['core'].items())
for p,r in zip(D['views'],j['views']):
 assert p['view']==r['name']
 assert p['camera_record']==r
 x=R/p['replacement'];raw=x.read_bytes()
 assert raw[8:16]==b'WEBPVP8L' and (S(raw),len(raw))==(p['sha256'],p['bytes'])
 with Image.open(x) as im:
  assert list(im.size)==p['dimensions']
  h=S(im.convert('RGBA').tobytes())
 assert h==p['rgba_sha256']
 if len(sys.argv)>1:
  d=Path(sys.argv[1])
  with Image.open(d/Path(p['historical_png']).name) as f:
   assert list(f.size)==p['dimensions'] and S(f.convert('RGBA').tobytes())==h
print('six signed lossless view bytes, RGBA and renderer bindings match')
