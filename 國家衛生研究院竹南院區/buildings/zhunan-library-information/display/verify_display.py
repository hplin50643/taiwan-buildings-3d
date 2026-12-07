"""Verify published WebPs and optionally PNGs regenerated outside the release tree."""
from pathlib import Path
import argparse,hashlib,json,struct
from PIL import Image
def h(b):return hashlib.sha256(b).hexdigest()
def sha(p):return h(p.read_bytes())
def img(p):
 with Image.open(p) as im:return im.format,list(im.size),h(im.convert('RGBA').tobytes())
def sums(p):
 seen=set()
 for line in p.read_text().splitlines():
  digest,path=line.split('  ',1)
  assert path not in seen and not Path(path).is_absolute() and '..' not in Path(path).parts,path
  assert sha(p.parent/path)==digest,(p.name,path)
  seen.add(path)
 return seen
def riff(p,lossless):
 b=p.read_bytes();assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and struct.unpack_from('<I',b,4)[0]+8==len(b),p
 i=12;tags=[]
 while i<len(b):
  tag,n=struct.unpack_from('<4sI',b,i);assert tag in (b'VP8X',b'ALPH',b'VP8 ',b'VP8L'),tag
  tags.append(tag);i+=8+n+(n%2)
 assert i==len(b) and sum(t in (b'VP8 ',b'VP8L') for t in tags)==1 and (b'VP8L' in tags)==lossless,(p,tags)
def check(replay=None):
 d=Path(__file__).resolve().parent;r=d.parent
 q=json.loads((d/'render-proof.json').read_text());v=q['views']
 own=next(d.glob('*SHA256SUMS'));assert sums(own)=={f.name for f in d.iterdir() if f.is_file() and f!=own},'display allowlist mismatch'
 sums(r/'SHA256SUMS'); a=sums(r/'appearance/SHA256SUMS')
 assert a=={f.relative_to(r/'appearance').as_posix() for f in (r/'appearance').rglob('*') if f.is_file() and f.name!='SHA256SUMS'},'appearance allowlist mismatch'
 assert set(v)=={'front','rear','elevation','top','institution_catalog_thumbnail'}
 for key,path in q['publication']['model_paths'].items():assert sha(d/path)==q[key],path
 for n in ('front','rear','elevation','top'):
  f=v[n];pn=f'previews/{n}.png';assert not (r/'appearance'/pn).exists(),pn
  p=d/f['webp_path'];t=d/f['list_thumbnail']['path']
  assert sha(p)==f['webp_sha256'] and sha(t)==f['list_thumbnail']['sha256']
  assert t.stat().st_size==f['list_thumbnail']['byte_count']
  riff(p,True); riff(t,False)
  png=f['historical_png'];assert png['path_after_scratch_render']==pn
  assert img(p)==('WEBP',png['size'],f['fresh_render_RGBA_SHA256'])
  assert img(t)[:2]==('WEBP',[640,640])
  if replay:
   assert img(replay/pn)==('PNG',png['size'],f['fresh_render_RGBA_SHA256']),pn
   assert sha(replay/pn)==png['sha256'] and (replay/pn).stat().st_size==png['bytes'],pn
 print('Verified exact WebP displays, current model and release checksums.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--replay',type=Path);check(p.parse_args().replay)

