#!/usr/bin/env python3
"""Final read-only format/privacy/link checks, then write one compact QA record.
Recreate manifests separately after any changed content, including this report.
"""
from pathlib import Path
import argparse,json,re,zipfile,struct,hashlib
import numpy as np
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument("--report",type=Path);a=p.parse_args();r=a.out.resolve()
files=[x for x in r.rglob('*') if x.is_file()]
current=(r/'qa/webp-preview-evidence.json').is_file()
expected_ext='.webp' if current else '.png'
assert not any(x.suffix in ['.jpg','.jpeg','.pdf','.log'] or (x.suffix in ['.png','.webp'] and (x.parent != r/'previews' or x.suffix != expected_ext)) for x in files)
private_markers=[('/'+'workspace/').encode(),('/'+'home/agent/').encode(),('/'+'tmp/').encode()]
scanned=[]
for path in files:
 if path.name in ['MANIFEST.json','SHA256SUMS']:continue
 if path.suffix in ['.blend','.json','.md','.csv','.stl','.py','.txt']:
  data=path.read_bytes();assert not any(marker in data for marker in private_markers),path.name;scanned.append(str(path.relative_to(r)))
 if path.suffix=='.3mf':
  with zipfile.ZipFile(path)as z:
   assert not any(n.lower().endswith(('.jpg','.jpeg','.png','.webp'))for n in z.namelist())
   for name in z.namelist():assert not any(marker in z.read(name) for marker in private_markers)
previews=[]
if current:
 ledger=json.loads((r/'qa/webp-preview-evidence.json').read_text())
 rows=ledger['views']
 views={'front','rear','oblique','left','right','top','rear-oblique','underside','low-front'}
 assert set(rows)==views and {x.name for x in (r/'previews').iterdir()}=={v+'.webp' for v in views}
 for v,row in sorted(rows.items()):
  path=r/'previews'/f'{v}.webp'
  raw=path.read_bytes()
  assert raw[:4]==b'RIFF' and raw[8:16]==b'WEBPVP8L',path.name
  assert len(raw)==row['webp_bytes'] and hashlib.sha256(raw).hexdigest()==row['webp_sha256'],path.name
  with Image.open(path) as im:
   assert im.format=='WEBP' and im.size==tuple(row['dimensions'])==(1200,900),path.name
   assert not any(k in im.info for k in ('exif','icc_profile','xmp')),path.name
   rgba=im.convert('RGBA')
   assert hashlib.sha256(rgba.tobytes()).hexdigest()==row['rgba_sha256'],path.name
   assert np.std(np.array(rgba)[:,:,:3])>15,path.name
  previews.append({'file':path.name,'size_px':row['dimensions'],'sha256':row['webp_sha256'],'rgba_sha256':row['rgba_sha256']})
else:
 for path in sorted((r/'previews').glob('*.png')):
  raw=path.read_bytes();assert raw[:8]==b'\x89PNG\r\n\x1a\n';o=8;tags=[]
  while o<len(raw):
   n=struct.unpack_from('>I',raw,o)[0];tag=raw[o+4:o+8];tags.append(tag.decode());assert tag not in [b'tEXt',b'zTXt',b'iTXt',b'eXIf',b'tIME'];o+=n+12
  im=Image.open(path);assert im.size==(1200,900);assert np.std(np.array(im)[:,:,:3])>15
  previews.append({'file':path.name,'size_px':list(im.size),'chunks':sorted(set(tags)),'sha256':hashlib.sha256(raw).hexdigest()})
assert len(previews)==9
links=[]
for url in re.findall(r'\]\(([^)]+)\)',(r/'README.md').read_text()):
 if '://' in url:continue
 local=url.removesuffix('?raw=true')
 target=(r/local).resolve()
 if not target.is_relative_to(r):
  repo=r.parents[4]
  assert current and target.is_relative_to(repo/'docs/display'),url
  allowed={row['display_path']:row['display_sha256'] for row in rows.values()}
  key=target.relative_to(repo).as_posix()
  assert key in allowed,url
  if target.is_file(): assert hashlib.sha256(target.read_bytes()).hexdigest()==allowed[key],url
  else: assert not (repo/'docs/display').exists(),url
 else: assert target.is_file(),url
 links.append(url)
D=np.load(r/'mesh-data.npz');pal=json.loads((r/'palette.json').read_text());assert len(pal)==7
unknown=int((D['rule_indices']==0).sum());assert np.all(np.isin(D['materials'][D['rule_indices']==0],[0]))
assert np.all(D['rule_indices'][np.isin(D['materials'],[0])]==0)
assert all(json.loads((r/'qa'/name).read_text()) for name in ['geometry-validation.json','3mf-validation.json','blend-validation.json','path-buffer-audit.json','rebuild-validation.json','feature-validation.json','visual-review.json','readme-gallery-validation.json'])
report={'public_file_scope':'Independent geometry, colors, source URLs, scripts, numerical QA and model renders only. No source photograph/PDF/texture/raw log.','preview_count':len(previews),'previews':previews,'relative_readme_links_checked':len(links),'private_path_scanned_payloads':len(scanned),'private_paths_found':0,'png_text_exif_time_metadata_absent':True,'three_mf_embedded_source_pixels':False,'material_count':len(pal),'unknown_triangle_count':unknown,'unknown_material_ids':['N00'],'unknown_roof_hues':'Neutral capped unknown roof and hidden west closure; no roof equipment or measured joint claim.','all_checks_passed':True}
if current:
 report.pop('png_text_exif_time_metadata_absent')
 report['lossless_webp_file_and_rgba_verified']=True
if a.report: a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
elif not current: (r/'qa/package-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
