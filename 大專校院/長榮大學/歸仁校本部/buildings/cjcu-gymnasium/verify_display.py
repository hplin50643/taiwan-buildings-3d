"""Verify the current CJCU Gymnasium previews, optionally against a clean Blender replay."""
from pathlib import Path
import argparse, hashlib, json, struct
from PIL import Image
NAMES=set('preview rear front back west east top entry-detail facade-detail roof-detail'.split())
INPUTS=set('scene.blend model.stl appearance.3mf color-mesh.npz palette.json rebuild-continuous-columns.zip render_continuous_columns.py qa-continuous-walls/render-manifest.json'.split())
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parent)
parser.add_argument('--replay',type=Path)
args=parser.parse_args()
r=args.root
def sha(b):return hashlib.sha256(b).hexdigest()
p=json.loads((r/'display/preview-proof.json').read_text())
assert set(p['model_sha256'])==INPUTS and set(p['views'])==NAMES
for n,q in p['model_sha256'].items(): assert sha((r/n).read_bytes())==q,n
m=json.loads((r/'qa-continuous-walls/render-manifest.json').read_text())
assert m['blender']==p['blender']=='4.3.2' and m['samples']==p['samples']==48
assert set(m['previews'])=={n+'.png' for n in NAMES}
def payload(b,full):
 assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and struct.unpack_from('<I',b,4)[0]+8==len(b)
 chunks=[]; i=12
 while i<len(b):
  tag,size=struct.unpack_from('<4sI',b,i);chunks.append(tag);i+=8+size+(size&1)
 assert i==len(b)
 assert chunks==[b'VP8L'] if full else chunks in ([b'VP8 '],[b'VP8X',b'ALPH',b'VP8 '])
for n,v in p['views'].items():
 old=n+'.png'; assert not (r/old).exists() and v['source_path']==old and v['source_sha256']==m['previews'][old],n
 for kind,rel,wh in (('full',f'display/{n}.webp',[1200,900]),('thumb',f'display/{n}-640.webp',[640,480])):
  d=v[kind];assert d['path']==rel and d['size']==wh
  f=r/rel;b=f.read_bytes();assert len(b)==d['bytes'] and sha(b)==d['sha256']
  payload(b,kind=='full')
  with Image.open(f) as im:
   assert im.format=='WEBP' and list(im.size)==wh and getattr(im,'n_frames',1)==1
   if kind=='full': assert sha(im.convert('RGBA').tobytes())==v['source_rgba_sha256']
 if args.replay:
  a=args.replay/old; b=a.read_bytes()
  assert sha(b)==v['source_sha256'] and len(b)==v['source_bytes']
  with Image.open(a) as im:
   assert im.format=='PNG' and list(im.size)==[1200,900] and sha(im.convert('RGBA').tobytes())==v['source_rgba_sha256']
print('Ten current views, full-resolution pixel identity and model input locks verified.')
