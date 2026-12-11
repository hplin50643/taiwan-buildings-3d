from pathlib import Path
import argparse,hashlib,json
from PIL import Image
P=Path(__file__).resolve().parent
M=json.loads((P/'display/preview-proof.json').read_text())
A=json.loads((P/'render-manifest.json').read_text())
q=argparse.ArgumentParser();q.add_argument('--check-rendered',action='store_true');a=q.parse_args()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pix(p):
 with Image.open(p) as i:return list(i.size),hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()
for k,h in M['models'].items():
 if a.check_rendered and k=='scene.blend':continue
 assert sha(P/k)==h,k
assert {v['name'] for v in A['views']}==set(M['views'])
for n,x in M['views'].items():
 assert sha(P/x['webp'])==x['webp_sha256'] and pix(P/x['webp'])==(x['size'],x['rgba_sha256'])
 t=P/x['thumbnail']
 if t.is_file():assert sha(t)==x['thumbnail_sha256'] and pix(t)[0]==x['thumbnail_size']
 else:assert x['thumbnail'].startswith('../')
 if a.check_rendered:assert pix(P/x['source_path'])==(x['size'],x['rgba_sha256'])
if not a.check_rendered:
 for x in json.loads((P/'manifest.json').read_text())['files']:
  f=P/x['path'];assert f.stat().st_size==x['size'] and sha(f)==x['sha256']
print(len(M['views']),'current previews verified')



