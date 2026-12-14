import hashlib as h,json,sys
from pathlib import Path
from PIL import Image
D=Path(__file__).absolute().parent;R=D.parent
sha=lambda b:h.sha256(b).hexdigest()
read=lambda p:json.loads((R/p).read_bytes())
j=read('display/webp-proof.json');P='previews/v5-public/'
for p,d in j['protected_hashes'].items():assert sha((R/p).read_bytes())==d,p
m=read(P+'render-manifest.json');orig=read(P+'render-manifest-original.json');clean=read(P+'metadata-cleanup-binding.json')
qa=read('qa/independent/QA-RESULT.json');audit=read('qa/independent/blend-rerender-audit.json')
pub={v['public_relative_path']:v for v in read('qa/PUBLICATION-BINDING.json')['files']}
stl=j['protected_hashes']['models/v5/model.stl'];blend=j['protected_hashes']['models/v5/scene.blend']
assert stl==m['stl_sha256']==orig['stl_sha256']==clean['stl_sha256']==qa['stl_sha256']==audit['original_stl_sha256']
assert blend==orig['blend_sha256']==audit['original_blend_sha256']
assert clean['passed'] and audit['passed'] and qa['passed'] and qa['source_appearance_bound_to_verified_public_views']
assert len(m['views'])==len(orig['views'])==len(clean['views'])==9
for name,v in m['views'].items():
 p=P+name+'.png';b=(R/p).read_bytes();a=Image.open(R/p).convert('RGBA').tobytes();c=clean['views'][name]
 assert sha(b)==v['sha256']==c['sanitized_png_sha256']==pub[p]['sha256'] and len(b)==pub[p]['bytes']
 assert sha(a)==v['decoded_rgba_sha256']==c['sanitized_rgba_sha256']==c['original_rgba_sha256']
 assert v['original_raw_png_sha256']==c['original_png_sha256']==orig['views'][name]['sha256']
 aqa=qa['images'][name]
 assert aqa['public_png_sha256']==sha(b) and aqa['decoded_rgba_sha256']==sha(a) and aqa['decoded_rgba_bytes_identical'] and aqa['all_surviving_metadata_identical']
 if name in j['views']:
  k=j['views'][name];wp=R/k['webp_path'];im=Image.open(wp)
  assert sha(wp.read_bytes())==k['webp_sha256'] and sha(a)==k['original_rgba_sha256']
  assert im.format=='WEBP' and not any(x in im.info for x in ('exif','xmp'))
  if j['display_mode']=='lossless':assert im.size==(1000,780) and im.convert('RGBA').tobytes()==a
  else:assert im.size==(640,499)
assert set(j['views'])=={'front','rear'} and j['fresh_saved_scene_check']['strict_passed']
print('Nine published PNG identities and both delivered WebP conversions verified; binding unchanged.')
