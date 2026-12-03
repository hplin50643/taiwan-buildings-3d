"""Verify display bytes and optionally re-render the color package in an isolated directory."""
import argparse, hashlib, json, shutil, subprocess, tempfile
from pathlib import Path
from PIL import Image
A=Path(__file__).resolve().parent
R=A.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pixels(p):
 with Image.open(p) as im:
  x=im.convert('RGBA')
  return list(x.size),hashlib.sha256(x.tobytes()).hexdigest()
def verify(r=A, proof=None, regen=None):
 data=proof or json.loads((r/'render-proof.json').read_text())
 for name,digest in data['source_objects'].items():assert sha(r.parent/name)==digest,name
 for name,v in data['views'].items():
  t=r/v['thumb'];assert sha(t)==v['thumb_sha'],t
  with Image.open(t) as im:assert im.format=='WEBP' and max(im.size)==640,t
  f=r.parent/v['asset']
  assert sha(f)==v['asset_sha'],f
  assert pixels(f)==(v['dimensions'],v['rgba_sha256']),f
  if regen:assert pixels(regen/v['legacy'])==(v['dimensions'],v['rgba_sha256']),name
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--rebuild',action='store_true');p.add_argument('--blender',default='blender');p.add_argument('--threads',default='3');a=p.parse_args()
 verify()
 if a.rebuild:
  rec=json.loads((A/'render-proof.json').read_text());inputs=rec['render_inputs']
  with tempfile.TemporaryDirectory(prefix='guangfu-render-') as td:
   d=Path(td)
   for n in inputs:shutil.copyfile(R/n,d/n)
   subprocess.run([a.blender,'-b','--factory-startup','-t',a.threads,'--python-exit-code','9','--python',str(d/inputs[-1])],check=True)
   verify(regen=d)
 print('Display verification: PASS')
if __name__=='__main__':main()
