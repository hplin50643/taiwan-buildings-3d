#!/usr/bin/env python3
"""Verify live lossless WebP files; optionally compare independent scratch PNG output."""
import argparse,hashlib,json,struct
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parent
NAMES={'east','front','front-detail','homepage-three-quarter','oblique','rear-detail','roof-oblique','south','top','west'}
def sha(b):return hashlib.sha256(b).hexdigest()
def require(ok,why):
    if not ok: raise ValueError(why)
def image(path,fmt,size):
    with Image.open(path) as img:
        require(img.format==fmt and img.size==size and getattr(img,'n_frames',1)==1,f'format/size: {path.name}')
        require(not any(img.info.get(k) for k in ('icc_profile','exif','xmp')),f'profile: {path.name}')
        return img.convert('RGBA').tobytes()
def prove_vp8l(b):
    require(len(b)>=20 and b[:4]==b'RIFF' and b[8:12]==b'WEBP' and struct.unpack_from('<I',b,4)[0]+8==len(b),'RIFF')
    chunks=[];i=12
    while i<len(b):
        require(len(b)-i>=8,'truncated chunk');tag,n=struct.unpack_from('<4sI',b,i);i+=8+n+(n%2);chunks.append(tag)
    require(i==len(b) and chunks.count(b'VP8L')==1 and set(chunks)<={b'VP8L',b'VP8X'},'static VP8L with no private metadata')
def verify(root=ROOT,rebuilt=None):
    p=json.loads((root/'qa/current-webp.json').read_text())
    rows=p['views'];require(p['schema']=='nknu-yanchao-library-current-lossless-previews-v1' and len(rows)==10 and set(rows)==NAMES,'gallery inventory')
    require(not list((root/'previews').glob('*.png')),'unexpected PNG in current package')
    require({x.name for x in (root/'previews').glob('*.webp')}=={n+'.webp' for n in NAMES},'current lossless inventory')
    for name,r in rows.items():
        path=root/'previews'/(name+'.webp');b=path.read_bytes()
        require((len(b),sha(b))==(r['webp_bytes'],r['webp_sha256']),f'current checksum: {name}')
        prove_vp8l(b)
        pixels=image(path,'WEBP',tuple(r['size']));require(sha(pixels)==r['rgba_sha256'],f'current exact RGBA: {name}')
        if rebuilt:
            png=rebuilt/'previews'/(name+'.png');raw=png.read_bytes()
            require((len(raw),sha(raw))==(r['png_bytes'],r['png_sha256']),f'new native PNG differs from signed archival original: {name}')
            require(image(png,'PNG',tuple(r['size']))==pixels,f'new native decoded RGBA differs: {name}')
    return rows
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--rebuilt',type=Path);q=a.parse_args()
    verify(rebuilt=q.rebuilt)
    print('Verified ten current lossless WebPs'+('; independent scratch PNG bytes and RGBA match' if q.rebuilt else '')+'.')
