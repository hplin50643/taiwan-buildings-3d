#!/usr/bin/env python3
"""Final read-only format/privacy/link checks, then write one compact QA record.
Recreate manifests separately after any changed content, including this report.
"""
from pathlib import Path
import argparse,json,re,zipfile,struct,hashlib
import numpy as np
from verify_current_previews import load_verified
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();r=a.out
files=[x for x in r.rglob('*')if x.is_file()];assert not any(x.suffix in ['.jpg','.jpeg','.pdf','.log']for x in files);assert not any(x.suffix=='.webp' and x.parent!=r/'previews' for x in files)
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
binding,verified=load_verified(r)
previews=[]
for name,(path,pixels,chunks) in verified.items():
 im=Image.open(path);assert np.std(np.array(im)[:,:,:3])>15
 previews.append({'file':path.name,'size_px':list(im.size),'riff_chunks':[x.decode() for x in chunks],'sha256':binding['views'][name]['webp_sha256'],'rgba_sha256':binding['views'][name]['rgba_sha256']})
assert len(previews)==9
links=[]
for url in re.findall(r'\]\(([^)]+)\)',(r/'README.md').read_text()):
 if '://' in url:continue
 target=(r/url).resolve();assert target.is_file() and target.is_relative_to(r.resolve()),url;links.append(url)
D=np.load(r/'mesh-data.npz');pal=json.loads((r/'palette.json').read_text());assert len(pal)==7
unknown=int((D['rule_indices']==0).sum());assert np.all(np.isin(D['materials'][D['rule_indices']==0],[0]))
assert np.all(D['rule_indices'][np.isin(D['materials'],[0])]==0)
assert all(json.loads((r/'qa'/name).read_text()) for name in ['geometry-validation.json','3mf-validation.json','blend-validation.json','path-buffer-audit.json','rebuild-validation.json','feature-validation.json','visual-review.json','readme-gallery-validation.json','webp-rebuild-validation.json'])
report={'public_file_scope':'Independent geometry, colors, source URLs, scripts, numerical QA and model renders only. No source photograph/PDF/texture/raw log.','preview_count':len(previews),'previews':previews,'relative_readme_links_checked':len(links),'private_path_scanned_payloads':len(scanned),'private_paths_found':0,'webp_lossless_without_exif_xmp_icc_or_animation':True,'three_mf_embedded_source_pixels':False,'material_count':len(pal),'unknown_triangle_count':unknown,'unknown_material_ids':['N00'],'unknown_roof_hues':'Neutral unrecorded north/hall returns and unknown roof services; no surveyed joint or fully solar-free historical claim.','all_checks_passed':True}
(r/'qa'/'package-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False,indent=2))
