"""Verify current display images and optionally reproduce them with Blender in a temporary folder."""
import argparse,hashlib,json,shutil,subprocess,tempfile
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parent; A=D.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pixel(p):
 with Image.open(p) as i:
  x=i.convert('RGBA');return list(x.size),hashlib.sha256(x.tobytes()).hexdigest()
def verify(d=D, replay=None):
 a=d.parent; p=json.loads((d/'render-proof.json').read_text())
 for path,h in p['source_objects'].items():assert sha(a/path)==h,path
 assert sha(a.parent/'model.stl')==p['stl_sha']
 for k,v in p['views'].items():
  thumb=d/v['thumb']; full=a/v['asset']
  assert sha(thumb)==v['thumb_sha'] and sha(full)==v['asset_sha'],k
  with Image.open(thumb) as s:assert s.format=='WEBP' and max(s.size)==640,k
  assert pixel(full)==(v['dimensions'],v['rgba_sha256']),k
  if replay: assert pixel(replay/v['legacy'])==(v['dimensions'],v['rgba_sha256']),k
 return p
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--rebuild',action='store_true');p.add_argument('--blender',default='blender');p.add_argument('--threads',default='3'); a=p.parse_args()
 v=verify()
 if a.rebuild:
  with tempfile.TemporaryDirectory(prefix='chenggong-webp-') as t:
   d=Path(t)
   for n in ['previews','qa','source']:(d/n).mkdir()
   for n in v['rebuild_inputs']:shutil.copyfile(A/n,d/n)
   subprocess.run([a.blender,'-b','--factory-startup','-t',a.threads,'--python-exit-code','9','--python',str(d/v['entry'])],check=True)
   verify(replay=d)
 print('PASS')
if __name__=='__main__':main()
