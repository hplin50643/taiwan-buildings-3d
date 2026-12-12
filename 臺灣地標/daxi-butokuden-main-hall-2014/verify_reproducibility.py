#!/usr/bin/env python3
"""Independent fresh-directory rebuild using only copied public source inputs."""
import argparse,pathlib,tempfile,subprocess,shutil,json,hashlib,sys
import io,struct
import numpy as np
from PIL import Image
def digest(data):
    return hashlib.sha256(data).hexdigest()

def rgba(raw, kind):
    with Image.open(io.BytesIO(raw)) as image:
        assert image.format == kind
        assert getattr(image, "n_frames", 1) == 1
        return list(image.size), image.convert("RGBA").tobytes()

def single_lossless_chunk(raw):
    assert len(raw) >= 26 and raw[:4] == b"RIFF" and raw[8:16] == b"WEBPVP8L"
    riff_size = struct.unpack_from("<I", raw, 4)[0]
    chunk_size = struct.unpack_from("<I", raw, 16)[0]
    assert riff_size + 8 == len(raw) and 20 + chunk_size + (chunk_size & 1) == len(raw)
    assert not (chunk_size & 1) or raw[-1:] == b"\0"


p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parent);p.add_argument('--blender',default='blender');p.add_argument('--export-python',default=sys.executable);p.add_argument('--report',type=pathlib.Path);a=p.parse_args();root=a.out
names=['build_model.py','parameters.json','qa-probes.json','mesh_topology.py','topology_controls.py','export_3mf.py','render_model.py','validate_model.py','validate_self_intersections.py','intersection_controls.py','verify_blend.py','verify_path_buffers.py','verify_png_metadata.py','reproduce.py','requirements-model.txt']
with tempfile.TemporaryDirectory(prefix='daxi-public-rebuild-')as tmp:
 base=pathlib.Path(tmp);src=base/'public-inputs';src.mkdir();out=base/'output'
 for name in names:shutil.copyfile(pathlib.Path(__file__).with_name(name),src/name)
 subprocess.run([sys.executable,str(src/'reproduce.py'),'--out',str(out),'--blender',a.blender,'--export-python',a.export_python],check=True)
 subprocess.run([sys.executable,str(src/'verify_png_metadata.py'),'--out',str(out)],check=True)
 D=np.load(root/'mesh-data.npz');E=np.load(out/'mesh-data.npz');arrays={k:bool(np.array_equal(D[k],E[k]))for k in ['vertices','faces','materials']};assert all(arrays.values())
 stl=(root/'daxi-butokuden-main-hall-2014.stl').read_bytes()==(out/'daxi-butokuden-main-hall-2014.stl').read_bytes();assert stl
 extra={n:(root/n).read_bytes()==(out/n).read_bytes()for n in ['construction-parts.json','editable-parts.json','build-summary.json']};assert all(extra.values())
 frozen = json.loads((root/"qa/clean-public-rebuild-validation.json").read_text())
 migration = json.loads((root/"qa/full-webp-equivalence.json").read_text())
 fresh_png_metadata = json.loads((out/"qa/png-metadata-validation.json").read_text())
 assert all(x["all_pass"] and x["preview_count"] == 9 for x in [frozen, fresh_png_metadata])
 legacy = {r["file"]: r for r in frozen["previews"]}
 metadata = {r["file"]: r for r in fresh_png_metadata["previews"]}
 records = {r["png"]: r for r in migration["files"]}
 assert len(legacy) == len(metadata) == len(records) == len(migration["files"]) == 9
 assert set(legacy) == set(metadata) == set(records) == {
     str(p.relative_to(out)) for p in (out/"previews").glob("*.png")
 }
 assert not list((root/"previews").glob("*.png"))
 assert {r["webp"] for r in records.values()} == {
     str(p.relative_to(root)) for p in (root/"previews").glob("*.webp")
 }
 previews = []
 for png, record in sorted(records.items()):
     assert "/" not in png.removeprefix("previews/") and png.startswith("previews/") and png.endswith(".png")
     webp = png.removesuffix(".png") + ".webp"
     assert record["webp"] == webp
     png_raw = (out/png).read_bytes()
     b = (root/webp).read_bytes()
     assert digest(png_raw) == legacy[png]["sha256"] == metadata[png]["sha256"] == record["png_sha256"], png
     assert legacy[png]["pixels_identical"] and legacy[png]["png_bytes_identical"]
     single_lossless_chunk(b)
     assert digest(b) == record["webp_sha256"], webp
     dim_a, pixels_a = rgba(png_raw, "PNG")
     dim_b, pixels_b = rgba(b, "WEBP")
     assert dim_a == dim_b == record["dimensions"] == legacy[png]["dimensions"] == metadata[png]["dimensions"], webp
     assert pixels_a == pixels_b and digest(pixels_a) == record["rgba_sha256"], webp
     previews.append({**record, "fresh_png_bytes_identical_to_frozen":True, "webp_rgba_identical_to_fresh":True, "vp8l_no_metadata_or_trailing_bytes":True})
 report={'fresh_directory_public_inputs_only':True,'copied_input_files':names,'input_sha256':{n:hashlib.sha256((src/n).read_bytes()).hexdigest()for n in names},'network_or_reference_images_required':False,'geometry_arrays_identical':arrays,'stl_bytes_identical':stl,'component_data_and_build_summary_identical':extra,'preview_count':len(previews),'previews':previews,'clean_rebuild_3mf_strict_validation':json.loads((out/'qa/3mf-validation.json').read_text()),'clean_rebuild_native_edit_validation':json.loads((out/'qa/native-edit-validation.json').read_text()),'clean_rebuild_full_sdna_validation':{k:v for k,v in json.loads((out/'qa/raw-path-buffer-validation.json').read_text()).items()if k not in ('field_groups','public_authored_values')},'clean_rebuild_png_metadata_validation':json.loads((out/'qa/png-metadata-validation.json').read_text()),'clean_rebuild_saved_scene_render_validation':json.loads((out/'qa/saved-scene-render-validation.json').read_text()),'all_pass':True}
if a.report: a.report.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
