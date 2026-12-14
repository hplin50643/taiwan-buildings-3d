#!/usr/bin/env python3
"""Read-only current package format/privacy/link checks.
The old PNG-era QA records remain immutable historical evidence.
"""
from pathlib import Path
import argparse,json,re,zipfile,hashlib
from urllib.parse import urlsplit
import numpy as np
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--standalone',action='store_true',help='Allow only the repository-level shared thumbnail to be absent from a separately extracted model folder.');a=p.parse_args();r=a.out
files=[x for x in r.rglob('*')if x.is_file()];assert not any(x.suffix in ['.jpg','.jpeg','.png','.pdf','.log']for x in files)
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
skipped=[]
rows=json.loads((r/'qa'/'preview-webp-verification.json').read_text())['views']
assert len(rows)==len({row['view'] for row in rows})==9
assert {q.name for q in (r/'previews').iterdir() if q.is_file()}=={row['webp'] for row in rows}
assert {q.resolve() for q in r.rglob('*.webp')}=={(r/'previews'/row['webp']).resolve() for row in rows}|{(r/row['display']).resolve() for row in rows if (r/row['display']).resolve().is_relative_to(r.resolve())}
for row in rows:
 path=r/'previews'/row['webp'];raw=path.read_bytes()
 im=Image.open(path)
 assert raw[0:4]==b'RIFF' and raw[8:16]==b'WEBPVP8L',path.name
 assert im.format=='WEBP' and not any(k in im.info for k in ['icc_profile','exif','xmp'])
 assert list(im.size)==row['dimensions']==[1200,900]
 rgba=im.convert('RGBA').tobytes()
 assert np.std(np.array(im.convert('RGBA'))[:,:,:3])>15
 assert len(raw)==row['webp_bytes'] and hashlib.sha256(raw).hexdigest()==row['webp_sha256']
 assert hashlib.sha256(rgba).hexdigest()==row['rgba_sha256']
 thumb=r/row['display']
 if not thumb.is_file() and a.standalone and row['view']=='front' and row['display']=='../../display/tku-shaomo-gymnasium/front-640.webp':
  skipped.append(row['display'])
 else:
  t=Image.open(thumb);thumb_raw=thumb.read_bytes()
  assert not any(k in t.info for k in ['icc_profile','exif','xmp']) and t.format=='WEBP'
  assert t.size==(640,480) and len(thumb_raw)==row['display_bytes'] and hashlib.sha256(thumb_raw).hexdigest()==row['display_sha256']
 previews.append({'file':path.name,'size_px':list(im.size),'webp_sha256':row['webp_sha256'],'rgba_sha256':row['rgba_sha256'],'display_sha256':row['display_sha256']})
links=[]
for url in re.findall(r'\]\(([^)]+)\)',(r/'README.md').read_text()):
 if '://' in url:continue
 url=urlsplit(url)
 target=r/url.path;assert target.is_file() or url.path in skipped,url.path;links.append(url.path)
D=np.load(r/'mesh-data.npz');pal=json.loads((r/'palette.json').read_text());assert len(pal)==8
unknown=int((D['rule_indices']==0).sum());assert np.all(np.isin(D['materials'][D['rule_indices']==0],[0]))
assert np.all(D['rule_indices'][np.isin(D['materials'],[0])]==0)
assert all(json.loads((r/'qa'/name).read_text()) for name in ['geometry-validation.json','self-intersection-validation.json','3mf-validation.json','blend-validation.json','path-buffer-audit.json','rebuild-validation.json','feature-validation.json','visual-review.json','readme-gallery-validation.json'])
report={'public_file_scope':'Independent geometry, colors, source URLs, scripts, numerical QA and model renders only. No source photograph/PDF/texture/raw log.','standalone_external_links_skipped':skipped,'preview_count':len(previews),'previews':previews,'relative_readme_links_checked':len(links),'private_path_scanned_payloads':len(scanned),'private_paths_found':0,'webp_xmp_exif_icc_metadata_absent':True,'three_mf_embedded_source_pixels':False,'material_count':len(pal),'unknown_triangle_count':unknown,'unknown_material_ids':['N00'],'unknown_roof_hues':'Neutral rear and hidden lower/ground-contact closures, solid interiors and schematic support; not observed blank facades.','all_checks_passed':True}
print(json.dumps(report,ensure_ascii=False,indent=2))
