"""Verify current full-size lossless thumbnails' source relation and exact frozen render bindings."""
from pathlib import Path
import argparse,hashlib,io,json
from PIL import Image
A=Path(__file__).resolve().parent
def read(n):return (A/n).read_bytes()
def j(n):return json.loads(read(n))
def sha(x):return hashlib.sha256(x).hexdigest()
def rgb(b,sz):
 with Image.open(io.BytesIO(b)) as i:
  assert list(i.size)==sz
  return i.convert('RGBA').tobytes()
def verify(native=None,scene=None):
 p=j('display/lossless-proof.json'); display=j('display/preview-proof.json')
 led=dict((n,x) for x,n in (l.split(maxsplit=1) for l in read('CONTINUOUS-CANOPYENDS-SHA256SUMS').decode().splitlines()))
 assert all(sha(read(n))==v for n,v in led.items())
 signed=j('qa-continuous-walls/render-manifest.json')
 native_preview=signed['previews']; old={v['view']+'.png':v for v in display['views']}
 assert len(native_preview)==10 and set(native_preview)==set(old)=={e['png'] for e in p['views']}
 core=p['core']; assert all(sha(read(n))==v for n,v in core.items())
 for e in p['views']:
  n=e['png'];w=e['webp']
  assert e['archive_png_sha256']==native_preview[n]==old[n]['source_sha256']
  assert e['rgba_sha256']==old[n]['decoded_rgba_sha256']
  assert n not in led and not (A/n).exists()
  b=read(w);assert len(b)==e['webp_bytes'] and b[8:16]==b'WEBPVP8L' and sha(b)==e['webp_sha256']==led[w]
  q=rgb(b,e['size']);assert sha(q)==e['rgba_sha256']
  if native is not None:
   t=(native/n).read_bytes()
   assert sha(t)==e['archive_png_sha256'] and rgb(t,e['size'])==q,n
 if native is not None:
  actual=json.loads((native/'qa-continuous-walls/render-manifest.json').read_bytes())
  assert all(actual[k]==signed[k] for k in ('previews','blender','samples'))
  assert (native/'qa-continuous-walls/FRAMING-QA.json').read_bytes()==read('qa-continuous-walls/FRAMING-QA.json')
 if scene is not None:
  assert scene.read_bytes()==read('qa-continuous-walls/scene-validation.json')
 for n in ('previews/elevation.png','previews/front.png','previews/rear.png','previews/top.png'):
  assert n in led and (A/n).is_file()
 print('Active lossless views, original signed render bindings and frozen ordinary checksum ledger verified.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--native',type=Path);p.add_argument('--scene-report',type=Path);a=p.parse_args();verify(a.native,a.scene_report)
