#!/usr/bin/env python3
"""Check active OCU appearance, optional original PNG and scratch rebuild."""
import argparse,hashlib,json
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parent.parent
A=P/'appearance'
def disk(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pix(p):
 with Image.open(p) as im:
  assert getattr(im,'n_frames',1)==1
  return list(im.size),hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--fresh',type=Path,help='PNG outputs from the separately extracted replay ZIP')
 ap.add_argument('--archive',type=Path,help='Exact pinned original published PNGs')
 x=ap.parse_args()
 m=json.loads((A/'display/webp-proof.json').read_text())
 rows=[r.split('  ',1) for r in (P/'PUBLIC-MODEL-SHA256SUMS').read_text().splitlines() if r.strip()]
 sums={p:h for h,p in rows};assert len(sums)==len(rows)
 assert all(disk(P/p)==h for p,h in sums.items())
 assert sorted(m['views'])==['elevation','front','rear','top']
 assert m['pinned_png_commit']=='8343735ea88ef9cba9d244d0b50be6abae030f7f'
 assert disk(A/'rebuild-source.zip')==m['source_zip_sha256']
 for k,v in m['views'].items():
  full=P/v['full_webp'];thumb=P/v['thumb_webp']
  assert not (P/v['old_png']).exists()
  assert full.read_bytes()[12:16]==b'VP8L' and full.stat().st_size==v['full_bytes']
  assert disk(full)==v['full_sha256']==sums[v['full_webp']]
  assert pix(full)==(v['dimensions'],v['rgba_sha256'])
  assert thumb.stat().st_size==v['thumb_bytes'] and disk(thumb)==v['thumb_sha256']
  with Image.open(thumb) as im:
   assert im.size==(640,640) and im.format=='WEBP' and not any(k in im.info for k in ('icc_profile','exif','xmp'))
  for source in (x.fresh,x.archive):
   if source:
    check=source/(k+'.png')
    assert disk(check)==v['old_sha256'] and check.stat().st_size==v['old_bytes']
    assert pix(check)==pix(full)
 print('PASS: four full-size 1200×1200 lossless WebP and all current SHA-256 entries.')
if __name__=='__main__':main()
