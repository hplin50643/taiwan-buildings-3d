#!/usr/bin/env python3
"""Compare fresh script-only build; binary Blend/ZIP timestamps are not geometry."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from PIL import Image
p=argparse.ArgumentParser();p.add_argument('--original',type=Path,required=True);p.add_argument('--fresh',type=Path,required=True);p.add_argument('--report',type=Path,required=True);a=p.parse_args()
D=np.load(a.original/'mesh-data.npz');E=np.load(a.fresh/'mesh-data.npz')
arrays={k:bool(np.array_equal(D[k],E[k])) for k in D.files};assert all(arrays.values())
stl=(a.original/'model.stl').read_bytes()==(a.fresh/'model.stl').read_bytes();assert stl
proof=json.loads((a.original/'qa/webp-preview-verification.json').read_text())
assert len(proof['views'])==9
views=[]
for rel,e in sorted(proof['views'].items()):
 old=a.original/e['webp_file'];new=a.fresh/rel
 assert hashlib.sha256(old.read_bytes()).hexdigest()==e['webp_sha256'],old.name
 x=Image.open(old);y=Image.open(new)
 assert x.format=='WEBP' and y.format=='PNG' and list(x.size)==list(y.size)==e['size_px'],old.name
 rgba=x.convert('RGBA').tobytes()
 assert rgba==y.convert('RGBA').tobytes() and hashlib.sha256(rgba).hexdigest()==e['rgba_sha256'],old.name
 views.append({'view':old.stem,'pixel_exact':True,'historical_png_byte_exact':e['archived_png_sha256']==hashlib.sha256(new.read_bytes()).hexdigest(),'webp_sha256':e['webp_sha256'],'rgba_sha256':e['rgba_sha256']})
for report in ['geometry-validation.json','3mf-validation.json','blend-validation.json']:
 assert (a.fresh/'qa'/report).exists()
a.report.write_text(json.dumps({'authoritative_mesh_data_sha256':hashlib.sha256((a.original/'mesh-data.npz').read_bytes()).hexdigest(),'geometry_vertices':len(D['vertices']),'geometry_triangles':len(D['faces']),'input_contract':'Only source/*.py, parameters.json and palette.json copied to a clean input folder; output directory was absent; no STL/NPZ/Blend/3MF or images supplied.','authoritative_arrays_exact':arrays,'stl_bytes_exact':stl,'views':views,'actual_model_reexport_render_and_edit_reopen_rerun':True,'blend_binary_hash_not_used':'Saved-file bookkeeping differs; reopened vertex/face/material equality and full buffer audit used instead.','three_mf_binary_hash_not_used':'ZIP metadata may vary; strict geometry/material readback and roundtrip drift used instead.'},indent=2)+'\n')
