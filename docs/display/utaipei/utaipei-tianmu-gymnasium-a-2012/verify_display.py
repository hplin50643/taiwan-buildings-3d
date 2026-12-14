import hashlib as h,json
from pathlib import Path
from PIL import Image
D=Path(__file__).absolute().parent
sha=lambda b:h.sha256(b).hexdigest()
j=json.loads((D/'webp-proof.json').read_bytes());R=D/j['package_relative'];P='renders/'
read=lambda p:json.loads((R/p).read_bytes())
for p,d in j['protected_hashes'].items():assert sha((R/p).read_bytes())==d,p
m=read(P+'render-manifest.json');replay=read(P+'replay-manifest.json');clean=read(P+'metadata-cleanup-binding.json')
qa=read('qa/independent/QA-RESULT.json');audit=read('qa/independent/blend-rerender-audit.json')
pub={v['public_relative_path']:v for v in read('qa/PUBLICATION-BINDING.json')['files']}
package={v['path']:v for v in read('PACKAGE-MANIFEST.json')['files']}; assert len(package)==135
stl=j['protected_hashes']['models/v6/model.stl'];blend=j['protected_hashes']['models/v6/scene.blend']
assert stl==m['stl_sha256']==replay['stl_sha256']==clean['stl_sha256']==qa['stl_sha256']==audit['original_stl_sha256']
assert blend==replay['blend_sha256']==audit['original_blend_sha256']
assert clean['passed'] and audit['passed'] and qa['passed']
assert len(m['views'])==len(replay['views'])==len(clean['views'])==len(j['views'])==9
assert len((R/'README.md').read_bytes())==package['README.md']['bytes'] and sha((R/'README.md').read_bytes())==package['README.md']['sha256']
for name,v in m['views'].items():
 p=P+name+'.png';b=(R/p).read_bytes();im=Image.open(R/p);a=im.convert('RGBA').tobytes();c=clean['views'][name];rv=replay['views'][name]
 assert im.size==(1000,780) and sha(b)==v['sha256']==c['sanitized_png_sha256']==pub[p]['sha256']==package[p]['sha256']==rv['sha256']
 assert len(b)==pub[p]['bytes']==package[p]['bytes']
 assert sha(a)==v['decoded_rgba_sha256']==c['sanitized_rgba_sha256']==c['original_rgba_sha256']
 assert v['original_raw_png_sha256']==c['original_png_sha256']==rv['original_raw_png_sha256']
 aqa=qa['images'][name]
 assert aqa['public_png_sha256']==sha(b) and aqa['decoded_rgba_sha256']==sha(a) and aqa['decoded_rgba_bytes_identical'] and aqa['all_surviving_metadata_identical']
 k=j['views'][name];wp=D/k['webp'];y=Image.open(wp)
 assert sha(wp.read_bytes())==k['webp_sha256'] and sha(a)==k['rgba_sha256']
 assert y.format=='WEBP' and y.size==(640,499) and not any(x in y.info for x in ('exif','xmp'))
assert j['fresh_saved_scene_check']['strict_passed']
print('Nine published PNG identities, bound current release and all nine WebP conversions verified.')
