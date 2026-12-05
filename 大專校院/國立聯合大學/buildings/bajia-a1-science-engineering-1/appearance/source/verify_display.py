"""Verify current A1 WebP display files against the original decoded-pixel evidence."""
from pathlib import Path
from PIL import Image
import hashlib,json,sys
A=Path(__file__).resolve().parents[1]
def read(p):return json.loads(p.read_text())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
p=read(A/'display/preview-proof.json')
r={Path(row['file']).stem:row for row in read(A/'validation.json')['PNG_metadata_removed_pixels_unchanged']}
assert set(p['views'])==set(r)=={'front','rear','roof'}
for name,v in p['views'].items():
  f=A/v['full_path']; t=A/v['thumbnail']; e=r[name]
  assert f==A/'previews'/f'{name}.webp' and t==A/'display'/f'{name}-640.webp'
  assert (not (A/'previews'/f'{name}.png').exists() and e['sha256']==v['png_sha256']
          and e['pixels_sha256']==v['rgba_sha256'] and e['dimensions']==[1280,960])
  assert sha(f)==v['full_sha256'] and f.stat().st_size==v['full_bytes']
  with Image.open(f) as im:
    assert im.format=='WEBP' and im.size==tuple(e['dimensions'])
    assert hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()==e['pixels_sha256']
  assert sha(t)==v['thumb_sha256'] and t.stat().st_size==v['thumb_bytes']
  with Image.open(t) as im:assert im.format=='WEBP' and im.size==(640,480)
  if len(sys.argv)>1:
    with Image.open(Path(sys.argv[1])/f'{name}.png') as im:
      assert im.size==tuple(e['dimensions'])
      assert hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()==e['pixels_sha256']
assert not list((A/'previews').glob('*.png'))
for n,h in p['source_sha256'].items():assert sha(A.parent/n)==h,n
print('Verified 3 lossless WebPs, 3 thumbnails and original render evidence')
