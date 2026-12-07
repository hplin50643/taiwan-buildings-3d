"""Validate the current released display, and optionally a temporary Blender replay."""
import argparse, hashlib, json, struct
from pathlib import Path
from PIL import Image
def sha(b):return hashlib.sha256(b).hexdigest()
def img(p):
 with Image.open(p) as im:return im.format,list(im.size),sha(im.convert('RGBA').tobytes())
def check_sums(r,name):
 paths=set()
 for line in (r/name).read_text().splitlines():
  h,p=line.split('  ',1)
  assert not Path(p).is_absolute() and '..' not in Path(p).parts and p not in paths
  paths.add(p)
  assert sha((r/p).read_bytes())==h,(name,p)
 assert paths=={p.relative_to(r).as_posix() for p in r.rglob('*') if p.is_file()}-{name},name
def riff(b,loss):
 assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and struct.unpack_from('<I',b,4)[0]+8==len(b)
 i=12;tags=[]
 while i<len(b):
  tag,n=struct.unpack_from('<4sI',b,i);assert tag in (b'VP8X',b'ALPH',b'VP8 ',b'VP8L'),tag
  tags.append(tag);i+=8+n+(n%2);assert i<=len(b)
 assert i==len(b) and sum(x in (b'VP8 ',b'VP8L') for x in tags)==1 and (b'VP8L' in tags)==loss
def main():
 p=argparse.ArgumentParser();p.add_argument('--replay',type=Path);a=p.parse_args();r=Path(__file__).resolve().parent
 d=json.loads((r/'display/preview-proof.json').read_bytes())
 assert set(d['views'])=={'front','rear','top','elevation'}
 for n,v in d['views'].items():
  original=f'previews/{n}.png';l=f'previews/{n}.webp';s=f'display/{n}-640.webp'
  assert v['source_path']==original and not (r/original).exists() and set(v['files'])=={l,s}
  for path,f in v['files'].items():
   b=(r/path).read_bytes();loss=path==l
   assert f['lossless']==loss and len(b)==f['bytes'] and sha(b)==f['sha256'],path
   riff(b,loss)
   fmt,wh,pix=img(r/path);assert fmt=='WEBP' and wh==f['size']
   if loss:assert (wh,pix)==(v['source_size'],v['source_rgba_sha256']),path
   else:assert max(wh)==640
  if a.replay:
   b=(a.replay/original).read_bytes()
   assert img(a.replay/original)==('PNG',v['source_size'],v['source_rgba_sha256']),original
   assert len(b)==v['source_bytes'] and sha(b)==v['source_sha256'],original
 for path,h in d['model_sha256'].items():assert sha((r/path).read_bytes())==h,path
 check_sums(r,'SHA256SUMS');check_sums(r.parent,'PUBLIC-MODEL-SHA256SUMS')
 print('Four lossless views, four WebP thumbnails, model locks, and exact public checksums verified.')
if __name__=='__main__':main()

