"""Compare independent output geometry reports, deterministic data and current WebP pixels and recorded historical PNG bytes."""
from pathlib import Path
import argparse,json,hashlib
from PIL import Image
import sys
sys.dont_write_bytecode=True
from common import dump
p=argparse.ArgumentParser();p.add_argument('reference',type=Path);p.add_argument('rebuilt',type=Path);p.add_argument('--report',type=Path,required=True);a=p.parse_args();names=['front','front-right','elevation','rear','left','right','top','underside','parapet-detail'];result=[]
proof=json.loads((a.reference/'display/preview-proof.json').read_text())['views'];assert set(proof)==set(names)
for n in names:
 p=a.reference/'previews'/f'{n}.webp';q=a.rebuilt/'previews'/f'{n}.png'
 record=proof[n];prefix=f'previews/{n}.webp'
 assert hashlib.sha256(p.read_bytes()).hexdigest()==record['files'][prefix]['sha256']
 assert hashlib.sha256(q.read_bytes()).hexdigest()==record['source_sha256']
 with Image.open(p) as im, Image.open(q) as jm:
  assert im.format=='WEBP' and jm.format=='PNG' and list(im.size)==list(jm.size)==record['source_size']==[1200,900]
  assert im.convert('RGBA').tobytes()==jm.convert('RGBA').tobytes()
  assert hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()==record['source_rgba_sha256']
 result.append({'name':n,'rebuild_png_bytes_match_original_digest':True,'webp_and_rebuilt_png_rgba_exact':True,'source_png_sha256':record['source_sha256']})

for f in ['au-oxford-1999-core-appearance.3mf','face-materials.csv','parameters.json','palette.json','qa/geometry-preservation.json','qa/3mf-validation.json','qa/blend-validation.json','qa/fail-closed.json','qa/render-manifest.json']:assert (a.reference/f).read_bytes()==(a.rebuilt/f).read_bytes(),f
dump(a.report,{'status':'PASS','clean_input':'Only public original STL plus public Python sources, numeric parameters and palette; no candidate binaries or previews used as input','nine_verified_webp_and_replay_png':result,'3mf_bytes_exact':True,'material_map_and_numeric_parameters_exact':True,'both_native_geometry_reports_exact':True,'blend_binary_bytes_not_compared':'Blender native save includes nonsemantic session state; exact geometry/materials independently reopened and verified for both.'})
