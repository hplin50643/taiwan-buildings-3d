#!/usr/bin/env python3
"""Strict offline verifier for full-size Qihou Lighthouse WebP. Read delivery root; writes exclusively temporary QA workspace."""
import argparse,hashlib,io,json,pathlib,re,shutil,struct,subprocess,sys,tempfile
import numpy as np
from PIL import Image
N=['front-elevation', 'front', 'ground-plan', 'northeast-elevation', 'oblique', 'rear-elevation', 'roof-oblique', 'southwest-elevation', 'top']
MODEL='qihou-lighthouse-main-2020'
IMG=[f'previews/{n}.png' for n in N]
NATIVE=MODEL+'.blend'
STL=MODEL+'.stl'
FROZEN=('qa/clean-public-rebuild-validation.json','qa/png-metadata-validation.json','qa/saved-scene-render-validation.json')
SRC=['validate_material_correction.py','material-correction-baseline.json','validate_lighthouse.py','build_model.py','parameters.json','qa-probes.json','mesh_topology.py','topology_controls.py','export_3mf.py','render_model.py','validate_model.py','validate_self_intersections.py','intersection_controls.py','verify_blend.py','verify_path_buffers.py','verify_png_metadata.py','reproduce.py','requirements-model.txt']
def sha(b):return hashlib.sha256(b).hexdigest()
def rgba(b,fmt):
 im=Image.open(io.BytesIO(b));assert im.format==fmt
 assert getattr(im,'n_frames',1)==1 and im.getexif().get(274,1)==1 and not any(k in im.info for k in ('icc_profile','exif','xmp'))
 return list(im.size),sha(im.convert('RGBA').tobytes())
def vp8l(data):
 assert len(data)>=26 and data[:4]==b'RIFF' and data[8:16]==b'WEBPVP8L'
 assert struct.unpack_from('<I',data,4)[0]==len(data)-8
 n=struct.unpack_from('<I',data,16)[0]
 assert 20+n+(n%2)==len(data) and data[20]==0x2f and (not(n%2) or data[-1:]==b'\0')
 return rgba(data,'WEBP')
def readjson(p):return json.loads(p.read_bytes())
def compare_png(path,row):
 b=path.read_bytes(); assert len(b)==row['png_bytes'] and sha(b)==row['png_sha256'],path
 assert rgba(b,'PNG')==(row['dims'],row['rgba_sha256']),path
def compare_webp(path,row):
 b=path.read_bytes();assert sha(b)==row['webp_sha256'] and len(b)==row['webp_bytes'],path
 assert vp8l(b)==(row['dims'],row['rgba_sha256']),path
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parent);p.add_argument('--blender',default='blender');p.add_argument('--export-python',default=sys.executable);p.add_argument('--scratch-parent',type=pathlib.Path);p.add_argument('--strict-retired',action='store_true');p.add_argument('--static-only',action='store_true');p.add_argument('--report',type=pathlib.Path);a=p.parse_args()
 root=a.out.resolve(); r=readjson(root/'display/lossless-proof.json'); assert r['schema']=='qihou-full-webp-release-v1'
 assert r['original_full_previews_commit']=='f8e1dbe99efe279d405be5fe603adc1468d409ff'
 rows={j['file']:j for j in r['files']}; assert set(rows)==set(IMG) and len(r['files'])==9
 q,pm,sv=(readjson(root/f) for f in FROZEN)
 assert q['all_pass'] and q['preview_count']==len(IMG) and q['copied_input_files']==SRC and q['network_or_reference_images_required'] is False
 assert pm['all_pass'] and pm['preview_count']==len(IMG)
 assert sv['actual_saved_blend_reopened_and_rendered'] and sv['png_bytes_identical_after_metadata_normalization']
 assert all(o['png_bytes_identical'] and o['pixels_identical'] and o['dimensions']==rows[o['file']]['dims'] and o['sha256']==rows[o['file']]['png_sha256'] for o in q['previews'])
 assert {o['file']:o['sha256'] for o in pm['previews']}=={n:u['png_sha256'] for n,u in rows.items()}
 assert rows['previews/front.png']['png_sha256']==sv['sha256']
 protected=[*FROZEN,'qa/material-correction-validation.json','qa/lighthouse-layout-validation.json','material-correction-baseline.json','RIGHTS-AND-RESPONSIBILITY.md',STL,NATIVE,MODEL+'.3mf','mesh-data.npz','construction-parts.json','editable-parts.json','build-summary.json']
 assert set(r['preserved_sha256'])==set(protected)
 assert all(sha((root/n).read_bytes())==h for n,h in r['preserved_sha256'].items())
 for n,row in rows.items():
  d='display/full/'+pathlib.Path(n).stem+'.webp'; assert row['webp']==d
  compare_webp(root/d,row)
  if a.strict_retired:assert not (root/n).exists(),n
 assert {n.name for n in (root/'display/full').iterdir()}=={pathlib.Path(u['webp']).name for u in rows.values()}
 if a.strict_retired:assert not list((root/'previews').glob('*.png'))
 assert all(sha((root/n).read_bytes())==q['input_sha256'][n] for n in SRC)
 if a.static_only:
  report=dict(status='PASS',scope=MODEL,static_only=True,strict_retired=a.strict_retired,all_source_png_bytes_and_webp_pixels_match=False,static_vp8l_and_signed_inputs=True,real_native_rebuild_ran=False)
  if a.report:a.report.write_text(json.dumps(report,ensure_ascii=False)+'\n')
  print(json.dumps(report,ensure_ascii=False));return
 with tempfile.TemporaryDirectory(dir=a.scratch_parent,prefix='qihou-full-rebuild-') as tmp:
  W=pathlib.Path(tmp);I=W/'src';I.mkdir();O=W/'regenerated'
  for n in SRC:
   blob=(root/n).read_bytes();assert sha(blob)==q['input_sha256'][n],n
   (I/n).write_bytes(blob)
  def run(cmd):subprocess.run([str(v) for v in cmd],check=True)
  run([sys.executable,I/'reproduce.py','--out',O,'--blender',a.blender,'--export-python',a.export_python])
  for n in ('qa/material-correction-validation.json','qa/lighthouse-layout-validation.json'):
   assert (root/n).read_bytes()==(O/n).read_bytes(),n
  z='qa/3mf-validation.json'
  before,after=(readjson(d/z) for d in (root,O))
  assert before.pop('3mf_sha256')==r['preserved_sha256'][MODEL+'.3mf']
  assert after.pop('3mf_sha256')==sha((O/(MODEL+'.3mf')).read_bytes()) and before==after
  # This is the original complete cycle, without --skip-slow-checks.
  assert (root/STL).read_bytes()==(O/STL).read_bytes()
  for n in ('construction-parts.json','editable-parts.json','build-summary.json'): assert (root/n).read_bytes()==(O/n).read_bytes(),n
  with np.load(root/'mesh-data.npz') as x, np.load(O/'mesh-data.npz') as y:
   assert 'component_ids' in x.files and set(x.files)==set(y.files) and all(np.array_equal(x[f],y[f]) for f in x.files)
  for n,j in rows.items():compare_png(O/n,j)
  m=readjson(O/'qa/png-metadata-validation.json')
  assert m['all_pass'] and {z['file']:z['sha256'] for z in m['previews']}=={n:j['png_sha256'] for n,j in rows.items()}
  assert all(v['all_chunk_crcs_valid'] and not v['forbidden_metadata_chunks'] and not v['trailing_bytes'] for v in m['previews'])
  # Reopen actual delivered bytes, not just the newly rebuilt Blend. Feed its old PNG-only validator
  # precisely the already-verified temporary PNG alongside matching immutable native support data.
  B=W/'reopen-delivered';(B/'previews').mkdir(parents=True)
  for n in (NATIVE,'mesh-data.npz','construction-parts.json','editable-parts.json'):shutil.copyfile(root/n,B/n)
  shutil.copyfile(O/'previews/front.png',B/'previews/front.png')
  run([a.blender,'--factory-startup','--python-exit-code','1','--background',B/NATIVE,'--python',I/'verify_blend.py'])
  s=readjson(B/'qa/saved-scene-render-validation.json');assert s['actual_saved_blend_reopened_and_rendered'] and s['png_bytes_identical_after_metadata_normalization'] and s['sha256']==rows['previews/front.png']['png_sha256']
  assert sha((B/NATIVE).read_bytes())==r['preserved_sha256'][NATIVE]
  report=dict(status='PASS',scope=MODEL,strict_retired=a.strict_retired,all_native_views=9,all_source_png_bytes_and_webp_pixels_match=True,delivered_blend_reopened=True,immutable_old_qa_unchanged=True)
  if a.report:a.report.write_text(json.dumps(report,ensure_ascii=False)+'\n')
  print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':main()
