#!/usr/bin/env python3
"""Independent fresh-directory rebuild using only copied public source inputs."""
import argparse,pathlib,tempfile,subprocess,shutil,json,hashlib,sys
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parent);p.add_argument('--blender',default='blender');p.add_argument('--export-python',default=sys.executable);p.add_argument('--report',type=pathlib.Path,help='Optional new report outside package; historical QA is never overwritten');a=p.parse_args();root=a.out.resolve()
if a.report:
 report_path=a.report.resolve()
 if report_path.exists() or root in report_path.parents: raise SystemExit('Use a new report path outside the current model package')
names=['build_model.py','parameters.json','export_3mf.py','render_model.py','render_homepage_preview.py','validate_model.py','validate_self_intersections.py','intersection_controls.py','verify_blend.py','verify_path_buffers.py','verify_png_metadata.py','reproduce.py','requirements-model.txt']
with tempfile.TemporaryDirectory(prefix='nknu-public-rebuild-')as tmp:
 base=pathlib.Path(tmp);src=base/'public-inputs';src.mkdir();out=base/'output'
 for name in names:shutil.copyfile(pathlib.Path(__file__).with_name(name),src/name)
 subprocess.run([sys.executable,str(src/'reproduce.py'),'--out',str(out),'--blender',a.blender,'--export-python',a.export_python],check=True)
 subprocess.run([sys.executable,str(src/'verify_png_metadata.py'),'--out',str(out)],check=True)
 D=np.load(root/'mesh-data.npz');E=np.load(out/'mesh-data.npz');arrays={k:bool(np.array_equal(D[k],E[k]))for k in ['vertices','faces','materials']};assert all(arrays.values())
 stl=(root/'nknu-yanchao-library-information.stl').read_bytes()==(out/'nknu-yanchao-library-information.stl').read_bytes();assert stl
 extra={n:(root/n).read_bytes()==(out/n).read_bytes()for n in ['construction-parts.json','editable-parts.json','build-summary.json']};assert all(extra.values())
 subprocess.run([sys.executable,str(root/'verify_previews.py'),'--rebuilt',str(out)],check=True)
 current=json.loads((root/'qa/current-webp.json').read_text())['views']
 previews=[{'file':f'previews/{name}.webp','dimensions':row['size'],'pixels_identical_to_rebuilt_and_archived':True,'rebuilt_png_bytes_identical_to_archived':True,'archived_png_sha256':row['png_sha256'],'current_webp_sha256':row['webp_sha256']} for name,row in current.items()]
 report={'fresh_directory_public_inputs_only':True,'copied_input_files':names,'input_sha256':{n:hashlib.sha256((src/n).read_bytes()).hexdigest()for n in names},'network_or_reference_images_required':False,'geometry_arrays_identical':arrays,'stl_bytes_identical':stl,'component_data_and_build_summary_identical':extra,'preview_count':len(previews),'previews':previews,'clean_rebuild_3mf_strict_validation':json.loads((out/'qa/3mf-validation.json').read_text()),'clean_rebuild_native_edit_validation':json.loads((out/'qa/native-edit-validation.json').read_text()),'clean_rebuild_full_sdna_validation':{k:v for k,v in json.loads((out/'qa/raw-path-buffer-validation.json').read_text()).items()if k not in ('field_groups','public_authored_values')},'clean_rebuild_png_metadata_validation':json.loads((out/'qa/png-metadata-validation.json').read_text()),'clean_rebuild_saved_scene_render_validation':json.loads((out/'qa/saved-scene-render-validation.json').read_text()),'all_pass':True}
if a.report:
  with report_path.open('x',encoding='utf8') as fh: fh.write(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
