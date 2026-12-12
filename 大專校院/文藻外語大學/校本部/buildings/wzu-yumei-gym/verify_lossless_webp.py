#!/usr/bin/env python3
"""Check full lossless previews and optionally compare fresh native PNGs."""
import argparse, hashlib, io, json, re, struct
from pathlib import Path
from PIL import Image

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--model-dir',type=Path,default=Path(__file__).resolve().parent)
p.add_argument('--fresh',type=Path)
p.add_argument('--strict-retired',action='store_true')
a=p.parse_args(); root=a.model_dir
sha=lambda b:hashlib.sha256(b).hexdigest()
views='preview rear front back west east top entry-detail facade-detail roof-detail'.split()
data=(root/'display/lossless-proof.json').read_bytes(); proof=json.loads(data)
assert proof['status']=='PASS' and proof['variant']=='wzu-yumei-gym'
records={r['former_png']:r for r in proof['files']}
assert len(proof['files'])==len(records)==10 and set(records)=={v+'.png' for v in views}
sums={n:h for h,n in re.findall(r'^([0-9a-f]{64})  (.+)$',(root/'SHA256SUMS').read_text(),re.M)}
assert sha(data)==sums['display/lossless-proof.json']
assert {p.name for p in (root/'display/full').glob('*.webp')}=={v+'.webp' for v in views}
def rgba(b,fmt):
    with Image.open(io.BytesIO(b)) as im:
        assert im.format==fmt and getattr(im,'n_frames',1)==1 and im.getexif().get(274,1)==1 and 'icc_profile' not in im.info
        return list(im.size),im.convert('RGBA').tobytes()
for v in views:
    n=v+'.png'; r=records[n]; f='display/full/'+v+'.webp'
    assert r['webp']==f and r['fresh_render_rgba_exact']
    if a.strict_retired: assert n not in sums and not (root/n).exists()
    b=(root/f).read_bytes()
    assert sha(b)==r['webp_sha256']==sums[f] and len(b)==r['webp_bytes']
    assert b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and struct.unpack_from('<I',b,4)[0]+8==len(b)
    sz=struct.unpack_from('<I',b,16)[0]
    assert 20+sz+(sz&1)==len(b) and (not(sz&1) or b[-1:]==b'\0')
    dims,pixels=rgba(b,'WEBP')
    assert dims==r['dimensions']==[1200,900] and sha(pixels)==r['rgba_sha256']
    if a.fresh is not None:
        fd,fpx=rgba((a.fresh/n).read_bytes(),'PNG')
        assert fd==dims and fpx==pixels
print(json.dumps(dict(status='PASS',full_webp_count=10,fresh_compared=a.fresh is not None,strict_retired=a.strict_retired)))
