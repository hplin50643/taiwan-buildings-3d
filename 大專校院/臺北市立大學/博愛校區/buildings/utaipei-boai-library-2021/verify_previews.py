#!/usr/bin/env python3
"""Verify exactly the current lossless WebP gallery and optional local Blender rebuild."""
import argparse, hashlib, json, re, struct
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parent
def digest(b): return hashlib.sha256(b).hexdigest()
def require(condition, message):
    if not condition: raise ValueError(message)
def decode(p,size,fmt):
    with Image.open(p) as img:
        require(img.format==fmt and img.size==size and getattr(img,'n_frames',1)==1, f'format/dimensions: {p.name}')
        require(not any(img.info.get(k) for k in ('icc_profile','exif','xmp')),f'profile/metadata: {p.name}')
        return img.convert('RGBA').tobytes()
def lossless(b):
    require(len(b)>=20 and b[:4]==b'RIFF' and b[8:12]==b'WEBP' and len(b)==struct.unpack_from('<I',b,4)[0]+8,'invalid RIFF container')
    i=12; chunks=[]
    while i<len(b):
        require(i+8<=len(b),'truncated chunk header')
        tag,n=struct.unpack_from('<4sI',b,i);i+=8+n+(n%2);chunks.append(tag)
    require(i==len(b) and chunks.count(b'VP8L')==1 and set(chunks)<={b'VP8L',b'VP8X'},'requires static lossless VP8L without embedded metadata')
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuilt',type=Path,help='Scratch output of the published original Blender renderer or reproduce.py')
    args=parser.parse_args()
    manifest=json.loads((ROOT/'qa/current-webp.json').read_text(encoding='utf-8'))
    require(manifest['schema']=='utaipei-boai-library-current-lossless-previews-v1','wrong manifest schema')
    names={'front-detail','front','north','northeast','oblique','roof-oblique','south','top','west'}
    entries=manifest['previews']
    require(len(entries)==len(names) and {r['name'] for r in entries}==names,'unexpected view set')
    for r in entries:
        n=r['name'];p=ROOT/'previews'/(n+'.webp'); b=p.read_bytes()
        require(len(b)==r['webp_bytes'] and digest(b)==r['webp_sha256'],f'file checksum: {n}')
        lossless(b); size=(r['width'],r['height'])
        require(digest(decode(p,size,'WEBP'))==r['decoded_rgba_sha256'],f'pixel checksum: {n}')
        thumb=ROOT/'previews'/(n+'-640.webp'); t=thumb.read_bytes()
        require(len(t)==r['thumbnail_bytes'] and digest(t)==r['thumbnail_sha256'],f'thumbnail checksum: {n}')
        thumb_size=tuple(r['thumbnail_size'])
        require(max(thumb_size)==640, f'thumbnail longest edge: {n}')
        decode(thumb,thumb_size,'WEBP')
        if args.rebuilt:
            rb=args.rebuilt/'previews'/(n+'.png')
            require(digest(decode(rb,size,'PNG'))==r['decoded_rgba_sha256'],f'rebuilt pixel checksum: {n}')
        print(f'OK {n}: WebP container and decoded pixels'+(' + rebuilt pixels' if args.rebuilt else ''))
if __name__=='__main__': main()
