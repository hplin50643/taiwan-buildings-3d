#!/usr/bin/env python3
"""Check current full WebP previews and, optionally, an isolated native PNG rerender."""
import argparse, hashlib, io, json, struct
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parent
NAMES='preview rear front back west east top entry-detail facade-detail roof-detail'.split()
def sha(b): return hashlib.sha256(b).hexdigest()
def rgba(b,encoding):
 im=Image.open(io.BytesIO(b)); assert im.format==encoding
 assert im.getexif().get(274,1)==1 and not im.info.get('icc_profile')
 return list(im.size),sha(im.convert('RGBA').tobytes())
def lossless(b):
 assert len(b)>=20 and b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L'
 assert struct.unpack_from('<I',b,4)[0]==len(b)-8
 n=struct.unpack_from('<I',b,16)[0]
 assert n>=5 and 20+n+(n%2)==len(b) and b[20]==0x2f
 return rgba(b,'WEBP')
def check(root,rendered=None,retired=False):
 d=json.loads((root/'display/lossless-proof.json').read_bytes())
 assert d['schema']=='wzu-native-full-preview-lossless-v1'
 assert d['source_commit']=='1f3158ae28a77ffa61936474609e03a72756e43d'
 assert d['render_exact_pixels_not_png_bytes'] is True
 assert [x['view'] for x in d['files']]==NAMES
 for k,h in d['models_sha256'].items():
  assert k in ('model.stl','appearance.3mf','scene.blend','color-mesh.npz','palette.json')
  assert sha((root/k).read_bytes())==h,k
 assert len(d['models_sha256'])==5
 for x in d['files']:
  v=x['view']; w='display/full/'+v+'.webp'; pn=v+'.png'
  assert x['webp']==w and x['source_png']==pn
  b=(root/w).read_bytes(); assert len(b)==x['webp_bytes'] and sha(b)==x['webp_sha256'],w
  assert lossless(b)==(x['dimensions'],x['rgba_sha256']),w
  if retired: assert not (root/pn).exists(),pn
  if rendered is not None:
   rb=(rendered/pn).read_bytes()
   assert rgba(rb,'PNG')==(x['dimensions'],x['rgba_sha256']),pn
 return len(d['files'])
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--check-rendered',type=Path);p.add_argument('--strict-retired',action='store_true');a=p.parse_args()
 print(f"PASS {check(ROOT,a.check_rendered,a.strict_retired)} lossless full views")
