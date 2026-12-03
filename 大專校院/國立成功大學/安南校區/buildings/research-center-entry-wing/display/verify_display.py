"""Verify the current public views and optionally re-render in isolation."""
import argparse,hashlib,json,shutil,subprocess,tempfile
from pathlib import Path
from PIL import Image
D=Path(__file__).resolve().parent;R=D.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pixels(p):
 with Image.open(p) as im:
  im=im.convert('RGBA')
  return list(im.size),hashlib.sha256(im.tobytes()).hexdigest()
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--rebuild',action='store_true');parser.add_argument('--blender',default='blender');a=parser.parse_args()
 x=json.loads((D/'render-proof.json').read_text())
 for n,h in x['source_sha256'].items():assert sha(R/n)==h,n
 for r in x['views'].values():
  o=R/r['asset'];t=D/r['thumbnail']
  assert sha(o)==r.get('asset_sha256',r['png_sha256']) and sha(t)==r['thumb_sha256'],r['asset']
  assert pixels(o)==(r['dimensions'],r['rgba_sha256']),r['asset']
  with Image.open(t) as k:assert k.format=='WEBP' and list(k.size)==r['thumb_dimensions'] and max(k.size)==640
 if a.rebuild:
  with tempfile.TemporaryDirectory() as td:
   d=Path(td)
   for n in ['render_color.py','palette.json','color-mesh.npz']:shutil.copyfile(R/n,d/n)
   subprocess.run([a.blender,'-b','--factory-startup','-t','3','--python-exit-code','9','--python',str(d/'render_color.py')],check=True)
   for r in x['views'].values():assert pixels(d/r.get('legacy',r['asset']))==(r['dimensions'],r['rgba_sha256']),r['asset']
 print('PASS')
if __name__=='__main__':main()

