import argparse,hashlib,io,json,struct
from pathlib import Path
from PIL import Image
a=argparse.ArgumentParser();a.add_argument('--strict-retired',action='store_true');opt=a.parse_args()
r=Path(__file__).resolve().parent
sha=lambda x:hashlib.sha256(x).hexdigest()
p=json.loads((r/'display/lossless-proof.json').read_bytes())
assert p['schema']=='wzu-admin-native-full-v1' and p['source_commit']=='7f354abd6a5d72f0ff2c8ac1ff2080d2fc9b9288'
b=(r/'qa-continuous-walls/render-manifest.json').read_bytes()
assert sha(b)==p['source_sha256']
seed={x['path']:x for x in json.loads(b)['files']}
views='front left right rear top'.split()
assert {x['source'] for x in p['files']}=={'previews/'+n+'.png' for n in views} and len(p['files'])==5
for k,h in p['locks'].items():assert sha((r.parent/k).read_bytes())==h,k
for v,x in zip(views,p['files']):
 n='previews/'+v+'.png'; f='display/full/'+v+'.webp'; assert x['source']==n and x['webp']==f and x['native_exact'] and x['retired']==(v!='front')
 assert seed[n]['sha256']==x['original_sha256'] and seed[n]['bytes']==x['original_bytes']
 q=(r/f).read_bytes();assert len(q)==x['webp_bytes'] and sha(q)==x['webp_sha256']
 assert q[:4]==b'RIFF' and q[8:16]==b'WEBPVP8L' and struct.unpack_from('<I',q,4)[0]==len(q)-8
 l=struct.unpack_from('<I',q,16)[0];assert l>=5 and 20+l+l%2==len(q) and q[20]==0x2f
 im=Image.open(io.BytesIO(q));assert im.format=='WEBP' and im.size==(1200,1200) and sha(im.convert('RGBA').tobytes())==x['rgba_sha256']
 if v=='front':assert sha((r/n).read_bytes())==x['original_sha256']
 elif opt.strict_retired: assert not (r/n).exists()
print('PASS: five full-size lossless WebPs; required exact front PNG retained')
