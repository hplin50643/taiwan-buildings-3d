"""Check frozen provenance, full-resolution VP8L, checksums and optional freshly-rendered PNG pixels."""
from pathlib import Path
import argparse,hashlib,io,json
from PIL import Image
A=Path(__file__).resolve().parent
S='SHA256SUMS'
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(n):return (A/n).read_bytes()
def j(n):return json.loads(read(n))
def rgba(b,size):
    with Image.open(io.BytesIO(b)) as im:
        assert list(im.size)==size
        return im.convert('RGBA').tobytes()
def verify(fresh=None,scene=None):
    q=j('display/lossless-proof.json'); ledger={n:v for v,n in (l.split(maxsplit=1) for l in read(S).decode().splitlines())}
    for n,v in ledger.items():assert sha(read(n))==v,n
    ntext=j('NO-TEXT-QA.json'); dqa=j('DELIVERY-QA.json');thumb=j('display/preview-proof.json')
    assert ntext['status']==dqa['status']=='PASS'
    assert ntext['images_sha256']==dqa['images_sha256']
    rows={r['png']:r for r in q['views']}
    assert len(rows)==10 and set(rows)==set(ntext['images_sha256'])
    tr={r['original']:r for r in thumb['files']};assert set(rows)==set(tr)
    for p,hexsha in q['core'].items():assert sha(read(p))==hexsha,p
    for png,r in rows.items():
        assert not (A/png).exists() and png not in ledger
        assert r['archive_png_sha256']==ntext['images_sha256'][png]==tr[png]['original_sha256']
        assert r['rgba_sha256']==tr[png]['original_rgba_sha256']
        assert r['webp'] in ledger and r['webp_sha256']==ledger[r['webp']]
        b=read(r['webp']);assert b[8:16]==b'WEBPVP8L' and len(b)==r['webp_bytes']
        x=rgba(b,r['size']);assert sha(x)==r['rgba_sha256']
        if fresh is not None:assert rgba((fresh/png).read_bytes(),r['size'])==x,png
        if scene is not None and png=='preview.png':assert rgba(scene.read_bytes(),r['size'])==x,png
    for n in ('previews/front.png','previews/rear.png','previews/elevation.png'):
        assert n in ledger and (A/n).is_file()
    print('Current WebP/checksums, ten immutable PNG bindings and separate monochrome history verified.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--fresh',type=Path);p.add_argument('--saved-front',type=Path)
 args=p.parse_args(); verify(args.fresh,args.saved_front)
