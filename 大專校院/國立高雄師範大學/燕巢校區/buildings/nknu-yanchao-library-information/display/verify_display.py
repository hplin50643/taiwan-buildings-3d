#!/usr/bin/env python3
"""Verify current lightweight gallery, protected artifacts, and archived source identities."""
import argparse,hashlib,io,json,sys
from pathlib import Path
from PIL import Image,features,__version__ as pillow_version
import numpy as np
D=Path(__file__).resolve().parent;M=D.parent
sys.path.insert(0,str(M))
from verify_previews import verify
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def require(ok,p):
    if not ok:raise ValueError(str(p))
a=argparse.ArgumentParser(description=__doc__);a.add_argument('--catalog-cover',type=Path);args=a.parse_args()
rows=verify()
q=json.loads((D/'render-proof.json').read_text())
for f,v in q['locks'].items():
    if f not in ('README.md','SHA256SUMS'):require(h(M/f)==v,f)
for folder in (M,D):
    lines=[x.split('  ',1) for x in (folder/'SHA256SUMS').read_text().splitlines()]
    require(len(lines)==len({f for _,f in lines}),folder/'SHA256SUMS')
    for digest,f in lines:require(h(folder/f)==digest,f)
require(set(q['views'])=={'previews/'+name+'.png' for name in rows},'legacy/current exact view membership')
for f,v in q['views'].items():
    name=Path(f).stem
    require(rows[name]['png_sha256']==v['source_sha256'] and rows[name]['rgba_sha256']==v['rgba_sha256'],name+' archival identity')
    orig=Image.open(M/'previews'/(name+'.webp')).convert('RGBA')
    p=(args.catalog_cover if name=='homepage-three-quarter' and args.catalog_cover else D/v['thumb'])
    t=Image.open(p)
    require(h(p)==v['webp_sha256'] and p.stat().st_size==v['webp_bytes'] and list(t.size)==v['webp_size'] and t.format=='WEBP',p)
    raw=orig.resize(t.size,Image.Resampling.LANCZOS)
    delta=np.abs(np.array(raw,dtype=np.int16)-np.array(t.convert('RGBA'),dtype=np.int16))
    require(round(float(delta[:,:,:3].mean()),8)==round(v['webp_mean_RGB_error'],8)<3 and not delta[:,:,3].any(),p)
    if (pillow_version,features.version('webp'))==(q['encoder']['pillow'],q['encoder']['libwebp']):
        out=io.BytesIO();raw.save(out,'WEBP',quality=92,method=6,exact=True)
        require(out.getvalue()==p.read_bytes(),p)
print('Ten lossless source identities and the existing nine lightweight images plus shared catalog cover verified.')
