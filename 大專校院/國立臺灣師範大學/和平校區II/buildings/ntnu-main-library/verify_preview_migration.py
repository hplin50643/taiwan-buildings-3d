#!/usr/bin/env python3
"""Verify the active WebP package without fetching or changing the original PNG archival release."""
import argparse,hashlib,io,json,pathlib
from PIL import Image
sha=lambda b:hashlib.sha256(b).hexdigest()
def rgba(p):
 with Image.open(p) as a:
  return a.format,list(a.size),a.convert('RGBA').tobytes()
def verify_previews(root,rebuild=None):
 j=json.loads((root/'preview-migration.json').read_bytes())
 files=j['views'];assert len(files)==len({x['webp_file'] for x in files})==9
 assert j['historical_png_verification_preserved']
 assert sorted(x['webp_file'] for x in files)==sorted(p.relative_to(root).as_posix() for p in (root/'previews').iterdir() if p.is_file())
 out=[]
 for f in files:
  p=root/f['webp_file']; fmt,size,pixels=rgba(p)
  assert fmt=='WEBP' and size==f['dimensions'] and sha(p.read_bytes())==f['webp_sha256'] and sha(pixels)==f['rgba_sha256'],p
  thumb=root/f['thumbnail_file'];tsize=f['thumbnail_dimensions'];assert tsize==[640,582]
  with Image.open(p) as original:
   resized=original.convert('RGBA').resize(tuple(tsize),Image.Resampling.LANCZOS)
  if thumb.is_file():
   tb=thumb.read_bytes()
  else:
   # The shared catalogue copy is outside a separately downloaded model package.
   # Verify its exact byte identity by recreating it with the pinned encoder.
   assert f['thumbnail_file'].startswith('../') and f['thumbnail_file'].endswith('/catalog/6450b9f45f56ba7bb8c09731-640.webp'),thumb
   with io.BytesIO() as buf:
    resized.save(buf,format='WEBP',quality=92,method=6,exact=True)
    tb=buf.getvalue()
  assert sha(tb)==f['thumbnail_sha256']
  with Image.open(io.BytesIO(tb)) as t:
   alpha=resized.getchannel('A').tobytes()
   assert t.format=='WEBP' and list(t.size)==tsize and sha(alpha)==f['thumbnail_alpha_sha256'] and t.convert('RGBA').getchannel('A').tobytes()==alpha
   assert not any(k in t.info for k in ('exif','xmp'))
  if rebuild is not None:
   old=rebuild/f['png_file'];fmt,sz,a=rgba(old)
   assert fmt=='PNG' and sz==size and a==pixels and sha(old.read_bytes())==f['original_png_sha256'],old
  out.append({'webp_file':f['webp_file'],'webp_file_and_pixels_match':True,'thumbnail_file_dimensions_and_alpha_match':True,'rebuilt_png_bytes_and_pixels_match':True if rebuild is not None else None})
 return out
def verify_ledger(root):
 rows=(root/'SHA256SUMS').read_text().splitlines();files={}
 for line in rows:
  digest,name=line.split('  ',1);p=(root/name)
  assert not p.is_symlink() and p.is_file() and sha(p.read_bytes())==digest,name
  assert name not in files;files[name]=digest
 assert {p.relative_to(root).as_posix() for p in (root/'previews').rglob('*') if p.is_file()}=={p for p in files if p.startswith('previews/')}
 return len(files)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=pathlib.Path(__file__).parent);p.add_argument('--rebuild',type=pathlib.Path);a=p.parse_args()
 print(json.dumps({'checksum_files':verify_ledger(a.out),'previews':verify_previews(a.out,a.rebuild)},indent=2))
