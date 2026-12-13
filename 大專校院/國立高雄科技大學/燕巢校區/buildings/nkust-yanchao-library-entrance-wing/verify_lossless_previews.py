"""Check signed full-size previews or reproduce them in a clean Blender workdir."""
import argparse,hashlib,json,shutil,subprocess,tempfile
from pathlib import Path
from PIL import Image,features
R=Path(__file__).resolve().parent
V=('front','rear','elevation','top')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pixels(p):
 with Image.open(p) as i:return list(i.size),hashlib.sha256(i.convert('RGBA').tobytes()).hexdigest()
def valid_webp(path):
 b=path.read_bytes()
 assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and int.from_bytes(b[4:8],'little')+8==len(b)
 n=int.from_bytes(b[16:20],'little')
 assert b[12:16]==b'VP8L' and 20+n+(n%2)==len(b) and b[20]==0x2f
 return True
def flip(original,dest):
 assert Image.__version__=='13.0.0' and features.version('webp')=='1.6.0','Exact export uses Pillow 13.0.0/libwebp 1.6.0'
 with Image.open(original) as i:i.convert('RGBA').save(dest,'WEBP',lossless=True,quality=75,method=4,exact=True)
 assert valid_webp(dest) and pixels(original)==pixels(dest)
def validate(root):
 p=json.loads((root/'display/lossless-proof.json').read_text())
 assert tuple(p['views'])==V and all(sha(root/k)==h for k,h in p['upstream'].items())
 for n in V:
  x=p['views'][n]; q=root/'previews'/f'{n}-full.webp'
  assert x['webp_name']==q.relative_to(root).as_posix()
  assert valid_webp(q) and sha(q)==x['webp_sha256'] and q.stat().st_size==x['webp_bytes']
  assert pixels(q)==(x['dimensions'],x['rgba_sha256'])
 return p
def reproduce(root,blender):
 p=validate(root)
 with tempfile.TemporaryDirectory(prefix='nkust-preview-rebuild-') as tmp:
  t=Path(tmp)
  for n in ('model.stl','render_preview.py'):shutil.copyfile(root/n,t/n)
  subprocess.run([blender,'-b','-t','2','--python-exit-code','19','-P',str(t/'render_preview.py')],cwd=t,check=True)
  assert (t/'scene.blend').is_file()
  for n in V:
   x=p['views'][n]; source=t/'previews'/f'{n}.png'; out=t/f'{n}-full.webp'
   assert pixels(source)==(x['dimensions'],x['rgba_sha256']),n
   flip(source,out);assert sha(out)==x['webp_sha256'],n
 print('4 current full-resolution previews reproduced from actual STL')
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--reproduce',action='store_true');ap.add_argument('--blender',default='blender');a=ap.parse_args()
 if a.reproduce:reproduce(R,a.blender)
 else:validate(R);print('4 active full-size VP8L hashes and RGBA match')
if __name__=='__main__':main()
