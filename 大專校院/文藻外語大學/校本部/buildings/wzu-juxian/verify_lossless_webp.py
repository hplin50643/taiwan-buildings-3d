from pathlib import Path
from PIL import Image
import io,json,hashlib,struct,argparse
p=argparse.ArgumentParser();p.add_argument('--strict-retired',action='store_true');p.add_argument('--fresh',type=Path);a=p.parse_args()
d=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
proof=json.loads((d/'display/lossless-proof.json').read_bytes())
assert proof['schema']=='wzu-continuous-native-full-v1' and proof['source_commit']=='6ceb603d3921c6ad4d7379d619a00f6a66d2df2d' and proof['full_replay_exact_png_bytes'] is True
manifest=(d/'qa-continuous-walls/render-manifest.json').read_bytes()
assert sha(manifest)==proof['active_render_manifest_sha256']
signed=json.loads(manifest)['previews']
names='preview rear front back west east top entry-detail facade-detail roof-detail'.split()
assert [x['view'] for x in proof['files']]==names and set(proof['model_sha256'])=={'model.stl','appearance.3mf','scene.blend','color-mesh.npz','palette.json'}
for n,h in proof['model_sha256'].items():assert sha((d/n).read_bytes())==h,n
for f in proof['files']:
 v=f['view']; pn=v+'.png'; assert f['source_png']==pn and f['webp']=='display/full/'+v+'.webp'
 b=(d/f['webp']).read_bytes(); assert len(b)==f['webp_bytes'] and sha(b)==f['webp_sha256']
 assert b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and struct.unpack_from('<I',b,4)[0]==len(b)-8
 payload=struct.unpack_from('<I',b,16)[0];assert payload>=5 and 20+payload+(payload%2)==len(b) and b[20]==0x2f
 im=Image.open(io.BytesIO(b)); assert im.format=='WEBP' and list(im.size)==f['dimensions']==[1200,900] and sha(im.convert('RGBA').tobytes())==f['rgba_sha256']
 assert f['source_png_sha256']==f['fresh_png_sha256']==signed[pn]
 if a.strict_retired:assert not (d/pn).exists()
 if a.fresh:
  raw=(a.fresh/pn).read_bytes();im=Image.open(io.BytesIO(raw));assert sha(raw)==signed[pn] and im.format=='PNG' and list(im.size)==f['dimensions'] and sha(im.convert('RGBA').tobytes())==f['rgba_sha256']
print('PASS 10 lossless full views')
