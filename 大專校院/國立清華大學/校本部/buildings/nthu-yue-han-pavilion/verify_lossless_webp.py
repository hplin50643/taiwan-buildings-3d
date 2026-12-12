
"""Check the delivered lossless views; optionally exact archived/rebuilt PNGs."""
from pathlib import Path
import argparse, hashlib, io, json, re, zipfile
from PIL import Image
A=Path(__file__).resolve().parent; Q=A/'display/lossless-proof.json'
V=('front','rear','elevation','top','left_oblique')
def sha(b):return hashlib.sha256(b).hexdigest()
def bytesof(n):return (A/n).read_bytes()
def js(n):return json.loads(bytesof(n))
def verify(archive=None,fresh=None,reopen=None):
 proof=json.loads(Q.read_bytes()); rows=proof['views']; assert set(rows)==set(V)
 assert re.fullmatch('[a-f0-9]{40}',proof['archive_commit'])
 sums={f:h for h,f in re.findall(r'^([a-f0-9]{64})  (.+)$',bytesof('SHA256SUMS').decode(),re.M)}
 actual={f.relative_to(A).as_posix() for f in A.rglob('*') if f.is_file()}
 assert actual==set(sums)|{'SHA256SUMS'} and all(sha(bytesof(n))==h for n,h in sums.items())
 assert not any(n.endswith(('.png','.jpg','.jpeg','.pyc')) for n in actual)
 assert all(sums[n]==h for n,h in proof['native'].items())
 stl=sums['model.stl']
 for name,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert js(name)[k]==stl
 assert js('qa/scene-validation.json')['scene_sha256']==sums['scene.blend']
 assert zipfile.ZipFile(io.BytesIO(bytesof('model.3mf'))).testzip() is None
 historical={r['original']:r['original_sha256'] for r in rows.values()}
 def digest(f):return historical[f] if f in historical else sums[f]
 m=js('qa/render-manifest.json'); assert m['resolution']==[1200,1200]
 assert set(historical)=={r['path'] for r in m['files']} and all(digest(r['path'])==r['sha256'] and r['all_vertices_in_frame'] for r in m['files'])
 assert js('qa/render-reopen-validation.json')['front_sha256']==historical['previews/front.png']
 assert all(digest(n)==h for n,h in js('qa/isolated-rebuild.json')['files_identical'].items())
 assert all(digest(r['path'])==r['sha256'] for r in js('qa/source-visual-review.json')['reviewed_artifacts'])
 if fresh is not None:
  for f in ('model.stl','model.3mf','mesh.json','palette.json'):assert sha((fresh/f).read_bytes())==sums[f]
 if reopen is not None:
  rr=json.loads((reopen/'qa/render-reopen-validation.json').read_bytes())
  assert rr['front_sha256']==historical['previews/front.png'] and rr['scene_front_camera_reopen_render_exact']
  assert sha((reopen/'scene.blend').read_bytes())==sums['scene.blend']
 for v,r in rows.items():
  assert r['original']=='previews/'+v+'.png' and r['lossless']=='display/full/'+v+'.webp'
  raw=bytesof(r['lossless']); im=Image.open(io.BytesIO(raw))
  assert r['lossless_sha256']==sums[r['lossless']]==sha(raw) and im.format=='WEBP' and raw[12:16]==b'VP8L' and im.size==tuple(r['size'])
  assert sha(im.convert('RGBA').tobytes())==r['source_rgba_sha256']
  for d in (archive,fresh):
   if d is None:continue
   p=(d/r['original']).read_bytes(); src=Image.open(io.BytesIO(p))
   assert len(p)==r['original_bytes'] and sha(p)==r['original_sha256'] and src.format=='PNG' and src.size==im.size
   assert src.convert('RGBA').tobytes()==im.convert('RGBA').tobytes()
 print('PASS current lossless and historical digest bindings; archive=',archive is not None,'fresh generated=',fresh is not None,'saved scene reopened=',reopen is not None)
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--archive-dir',type=Path);a.add_argument('--fresh-dir',type=Path);a.add_argument('--reopen-dir',type=Path)
 x=a.parse_args();verify(x.archive_dir,x.fresh_dir,x.reopen_dir)
