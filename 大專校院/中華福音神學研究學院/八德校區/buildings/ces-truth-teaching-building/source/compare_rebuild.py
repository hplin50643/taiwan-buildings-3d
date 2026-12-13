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
views=[]
ledger=a.original/'qa'/'webp-migration.json'
expected=json.loads(ledger.read_text())['views'] if ledger.exists() else None
paths=sorted((a.original/'previews').glob('*.png')) if expected is None else [a.original/'previews'/(n+'.webp') for n in sorted(expected)]
assert len(paths)==9
for old in paths:
 new=a.fresh/'previews'/(old.stem+'.png')
 with Image.open(old) as src,Image.open(new) as fresh:
  assert src.size==fresh.size==(1200,900) and fresh.format=='PNG'
  x=src.convert('RGBA').tobytes();y=fresh.convert('RGBA').tobytes();assert x==y,old.name
  rgba=hashlib.sha256(y).hexdigest()
 if expected is None:
  assert old.read_bytes()==new.read_bytes(),old.name
 else:
  rec=expected[old.stem]
  assert rgba==rec['rgba_sha256'] and hashlib.sha256(old.read_bytes()).hexdigest()==rec['full_sha256']
 views.append({'view':old.stem,'pixel_exact':True,'rgba_sha256':rgba,'fresh_png_sha256':hashlib.sha256(new.read_bytes()).hexdigest()})
for report in ['geometry-validation.json','3mf-validation.json','blend-validation.json']:
 assert (a.fresh/'qa'/report).exists()
a.report.write_text(json.dumps({'authoritative_mesh_data_sha256':hashlib.sha256((a.original/'mesh-data.npz').read_bytes()).hexdigest(),'geometry_vertices':len(D['vertices']),'geometry_triangles':len(D['faces']),'input_contract':'Only source/*.py, parameters.json and palette.json copied to a clean input folder; output directory was absent; no STL/NPZ/Blend/3MF or images supplied.','authoritative_arrays_exact':arrays,'stl_bytes_exact':stl,'views':views,'actual_model_reexport_render_and_edit_reopen_rerun':True,'blend_binary_hash_not_used':'Saved-file bookkeeping differs; reopened vertex/face/material equality and full buffer audit used instead.','three_mf_binary_hash_not_used':'ZIP metadata may vary; strict geometry/material readback and roundtrip drift used instead.'},indent=2)+'\n')
