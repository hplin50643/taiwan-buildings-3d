"""Verify the nine current lossless model images against a versioned pixel binding."""
from pathlib import Path
import hashlib,json,struct
from PIL import Image
VIEWS=('front','left','low-front','oblique','rear-oblique','rear','right','top','underside')
def sha(b):
    return hashlib.sha256(b).hexdigest()
def decode(path):
    with Image.open(path) as im:
        assert im.size==(1200,900),path.name
        return im.convert('RGBA').tobytes()
def load_verified(root):
    root=Path(root)
    j=json.loads((root/'qa'/'webp-migration.json').read_text())
    assert j['version']==1 and j['size_px']==[1200,900]
    assert set(j['views'])==set(VIEWS)
    files={p.name for p in (root/'previews').iterdir() if p.is_file()}
    assert files=={f'{v}.webp' for v in VIEWS},files
    out={}
    for v in VIEWS:
        p=root/'previews'/f'{v}.webp'; d=j['views'][v]; b=p.read_bytes()
        assert (len(b),sha(b))==(d['webp_bytes'],d['webp_sha256']),p.name
        assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and struct.unpack_from('<I',b,4)[0]+8==len(b),p.name
        i=12; chunks=[]
        while i<len(b):
            assert i+8<=len(b),p.name
            tag=b[i:i+4]; n=struct.unpack_from('<I',b,i+4)[0];chunks.append(tag)
            assert tag in (b'VP8X',b'VP8L') and n>0,p.name
            i+=8+n+(n&1)
        assert i==len(b) and chunks.count(b'VP8L')==1,p.name
        with Image.open(p) as im:
            assert im.format=='WEBP' and not getattr(im,'is_animated',False),p.name
        q=decode(p);assert sha(q)==d['rgba_sha256'],p.name
        out[v]=(p,q,chunks)
    return j,out
