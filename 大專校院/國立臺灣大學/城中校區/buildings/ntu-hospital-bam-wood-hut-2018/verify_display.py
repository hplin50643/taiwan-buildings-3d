"""Verify release WebP bytes, RGBA equivalence and preserved original QA."""
from pathlib import Path
from PIL import Image
import argparse,hashlib,json,sys
A=Path(__file__).resolve().parent
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def pixels(p):
 with Image.open(p) as im:
  return list(im.size),hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest(),im.format
def load(path):return json.loads((A/path).read_text())
def verify(replay=None,front=None):
 d=load('display/preview-proof.json')
 a=d['views']; by={v['source_path']:v for v in a.values()}
 assert set(a)==set(('front','rear','elevation','top','left_oblique'))
 for k,h in d['model_sha256'].items():assert digest(A/k)==h,k
 for k,q in a.items():
  k0=q['source_path'];assert k0==f'previews/{k}.png' and not (A/k0).exists(),k0
  assert set(q['files'])=={f'previews/{k}.webp',f'display/{k}-640.webp'}
  for f,e in q['files'].items():
   v=A/f; assert digest(v)==e['sha256'] and v.stat().st_size==e['bytes'],f
   size,h,typ=pixels(v);assert typ=='WEBP' and size==e['size'],f
   if e['lossless']:assert size==q['source_size'] and h==q['source_rgba_sha256'],f
  if replay:
   size,h,typ=pixels(replay/k0)
   assert typ=='PNG' and size==q['source_size'] and h==q['source_rgba_sha256'],k0
 if front:
  q=a['front'];size,h,typ=pixels(front); assert typ=='PNG' and size==q['source_size'] and h==q['source_rgba_sha256'],'front scene pixels'
 rm=load('qa/render-manifest.json')
 assert {q['path'] for q in rm['files']}==set(by)
 for q in rm['files']:
  v=by[q['path']];assert q['sha256']==v['source_sha256'] and q['bytes']==v['source_bytes'] and rm['resolution']==v['source_size'],q['path']
 assert load('qa/render-reopen-validation.json')['front_sha256']==a['front']['source_sha256']
 rebuild=load('qa/isolated-rebuild.json')
 for k,h in rebuild['files_identical'].items():assert (by[k]['source_sha256'] if k in by else digest(A/k))==h,k
 for k,h in rebuild.get('delivered_generators_sha256',{}).items():assert digest(A/k)==h,k
 review=load('qa/source-visual-review.json')
 if 'artifacts' in review:
  assert review['status'].startswith('PASS')
  for k,v in review['artifacts'].items():assert (by[k]['source_sha256'] if k in by else digest(A/k))==v['sha256'],k
 else:
  assert digest(A/'model.stl')==review['model_stl_sha256'] and digest(A/'scene.blend')==review['scene_blend_sha256']
  assert set(review['preview_sha256'])==set(by)
  for k,h in review['preview_sha256'].items():assert by[k]['source_sha256']==h,k
 reopened=load('qa/render-reopen-validation.json')
 if 'files_identical' in reopened:
  assert set(reopened['files_identical'])==set(by)
  for k,h in reopened['files_identical'].items():assert by[k]['source_sha256']==h,k
 print('Five WebP pairs and pinned PNG QA verified.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--replay',type=Path);p.add_argument('--front',type=Path);args=p.parse_args();verify(replay=args.replay,front=args.front)

