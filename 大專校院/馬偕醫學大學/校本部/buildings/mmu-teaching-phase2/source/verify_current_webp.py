#!/usr/bin/env python3
"""Validate the current closed WebP package; optionally compare a fresh scratch rebuild."""
import argparse, hashlib, json, re, struct, zipfile
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parent.parent
NAMES={'front','oblique','right','left','rear','top','road-side','rear-g','aerial'}
def sha(b):return hashlib.sha256(b).hexdigest()
def need(v,n):
    if not v:raise ValueError(n)
def static_lossless(b):
    need(len(b)>=20 and b[:4]==b'RIFF' and b[8:12]==b'WEBP' and struct.unpack_from('<I',b,4)[0]+8==len(b),'invalid RIFF')
    p=12;tags=[]
    while p<len(b):
        need(p+8<=len(b),'partial WebP chunk header');t,n=struct.unpack_from('<4sI',b,p);p+=8+n+(n%2);tags.append(t)
    need(p==len(b) and tags.count(b'VP8L')==1 and set(tags)<={b'VP8L',b'VP8X'},'not one static lossless image or contains additional metadata')
def rgba(path,fmt,size):
    with Image.open(path) as im:
        need(im.format==fmt and im.size==size and getattr(im,'n_frames',1)==1,path.name+' format/dimensions')
        need(not any(im.info.get(k) for k in ('exif','icc_profile','xmp')),path.name+' metadata')
        return im.convert('RGBA').tobytes()
def package():
    active=json.loads((ROOT/'MANIFEST.json').read_text(encoding='utf8')); n={}
    for f in active['files']:
        p=Path(f['path']);need(not p.is_absolute() and '..' not in p.parts and f['path'] not in n,'invalid or duplicate manifest path')
        n[f['path']]=f
    wanted={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}-{'MANIFEST.json','SHA256SUMS.txt'}
    need(wanted==set(n) and len(n)==active['payload_files'] and sum(f['bytes'] for f in n.values())==active['payload_bytes'],'manifest membership/summary')
    markers=[('/'+'workspace/').encode(),('/'+'home/agent/').encode(),('/'+'tmp/').encode(),('file:'+'///').encode()]
    ledger={}
    for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
        dig,nm=line.split('  ',1);need(nm not in ledger and re.fullmatch('[0-9a-f]{64}',dig),'invalid checksum entry');ledger[nm]=dig
    need(set(ledger)==wanted|{'MANIFEST.json'},'checksum list membership')
    need(ledger['MANIFEST.json']==sha((ROOT/'MANIFEST.json').read_bytes()),'manifest checksum')
    for s,f in n.items():
        p=ROOT/s;need(not p.is_symlink() and p.suffix.lower() not in ('.jpg','.jpeg','.pdf','.tif','.tiff','.html','.blend1','.log','.zip'),s+' excluded path/type')
        b=p.read_bytes();need(len(b)==f['bytes'] and sha(b)==f['sha256']==ledger[s],s+' payload checksum')
        need(not any(x in b for x in markers),s+' path markers')
        if p.suffix in ('.3mf','.npz'):
            with zipfile.ZipFile(p) as z:
                for x in z.namelist():
                    b=z.read(x);need(not any(m in b for m in markers),s+' archive member markers')
    return active
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--rebuilt', type=Path)
    a=ap.parse_args(); m=package()
    record=json.loads((ROOT/'qa/current-webp.json').read_text(encoding='utf8')); views=record['views']
    need(record['schema']=='mmu-teaching-phase2-current-lossless-previews-v1' and set(views)==NAMES,'wrong preview ledger')
    if a.rebuilt:
        for n in ('model.stl','mesh-data.npz'):
            need((a.rebuilt/n).read_bytes()==(ROOT/n).read_bytes(),n+' rebuilt geometry')
    for n,item in views.items():
        p=ROOT/'previews'/(n+'.webp');b=p.read_bytes();static_lossless(b)
        need(len(b)==item['webp_bytes'] and sha(b)==item['webp_sha256'],n+' WebP hash')
        size=tuple(item['dimensions']); need(size==(1200,900),n+' dimensions');need(sha(rgba(p,'WEBP',size))==item['rgba_sha256'],n+' decoded RGBA')
        if a.rebuilt:
            raw=a.rebuilt/'previews'/(n+'.png')
            need(sha(rgba(raw,'PNG',size))==item['rgba_sha256'],n+' rebuilt PNG decoded RGBA')
        print(n,'PASS')
    need(not any((ROOT/'previews').glob('*.png')),'published PNG output must live in the historical archive only')
    print('Closed manifest and SHA ledger:',m['payload_files'],'active payloads; nine original-size WebP previews.')
if __name__=='__main__':main()
