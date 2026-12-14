#!/usr/bin/env python3
"""Fresh-directory rebuild using only copied public sources; keep earlier QA unchanged."""
import argparse,json,pathlib,re,shutil,subprocess,sys,tempfile,zipfile
import numpy as np
from verify_preview_migration import verify_previews

NAMES=['build_model.py','parameters.json','export_3mf.py','render_model.py','validate_model.py','validate_self_intersections.py','intersection_controls.py','verify_blend.py','verify_path_buffers.py','reproduce.py','requirements-model.txt']

def compare_rebuild(root,out):
 with np.load(root/'mesh-data.npz') as d,np.load(out/'mesh-data.npz') as e:
  arrays={k:bool(np.array_equal(d[k],e[k])) for k in ('vertices','faces','materials')}
 assert all(arrays.values())
 stl=(root/'ntnu-main-library.stl').read_bytes()==(out/'ntnu-main-library.stl').read_bytes();assert stl
 extra={n:(root/n).read_bytes()==(out/n).read_bytes() for n in ('construction-parts.json','editable-parts.json','build-summary.json')};assert all(extra.values())
 three='ntnu-main-library.3mf'
 with zipfile.ZipFile(root/three) as aa,zipfile.ZipFile(out/three) as bb:
  names=set(aa.namelist());assert names==set(bb.namelist())=={'3D/3dmodel.model','[Content_Types].xml','_rels/.rels'}
  for n in names:
   x,y=aa.read(n),bb.read(n)
   if n=='3D/3dmodel.model':
    uuid=rb'p:UUID="[0-9a-f-]{36}"'; x=re.sub(uuid,b'p:UUID="generated"',x);y=re.sub(uuid,b'p:UUID="generated"',y)
   assert x==y,n
 previews=verify_previews(root,out)
 qa={n:json.loads((out/'qa'/n).read_text()) for n in ('3mf-validation.json','native-edit-validation.json','saved-scene-render-validation.json')}
 assert qa['3mf-validation.json']['roundtrip']['strict'] and not qa['3mf-validation.json']['roundtrip']['warnings']
 assert qa['native-edit-validation.json']['native_vertex_changed_and_reopened'] and qa['native-edit-validation.json']['native_material_diffuse_and_shader_changed_and_reopened']
 assert qa['saved-scene-render-validation.json']['png_bytes_identical_after_metadata_normalization']
 return {'geometry_arrays_identical':arrays,'stl_bytes_identical':stl,'3mf_payload_identical_excluding_generated_uuid':True,'component_data_and_build_summary_identical':extra,'preview_count':len(previews),'previews':previews,'rebuild_qa':qa,'all_pass':True}

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parent);p.add_argument('--blender',default='blender');p.add_argument('--export-python',default=sys.executable);a=p.parse_args()
 with tempfile.TemporaryDirectory(prefix='ntnu-public-rebuild-') as tmp:
  base=pathlib.Path(tmp);src=base/'public-inputs';src.mkdir();out=base/'output'
  for name in NAMES:shutil.copyfile(pathlib.Path(__file__).with_name(name),src/name)
  subprocess.run([sys.executable,str(src/'reproduce.py'),'--out',str(out),'--blender',a.blender,'--export-python',a.export_python],check=True)
  report=compare_rebuild(a.out,out)
  print(json.dumps({'fresh_directory_public_inputs_only':True,'copied_input_files':NAMES,'network_or_reference_images_required':False,**report},indent=2))
if __name__=='__main__':main()
