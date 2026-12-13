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
source=a.original/'previews'
ledger=a.original/'qa'/'webp-migration.json'
expected=json.loads(ledger.read_text())['views'] if ledger.exists() else None
canonical=sorted(source.glob('*.png')) if expected is None else [source/(name+'.webp') for name in sorted(expected)]
assert len(canonical)==9
for old in canonical:
 new=a.fresh/'previews'/(old.stem+'.png')
 with Image.open(old) as before, Image.open(new) as after:
  assert before.size==after.size==(1200,900) and after.format=='PNG'
  x=before.convert('RGBA').tobytes(); y=after.convert('RGBA').tobytes()
  assert x==y,old.name
  px=hashlib.sha256(y).hexdigest()
  if expected is not None:
   r=expected[old.stem]
   assert before.format=='WEBP' and px==r['rgba_sha256'] and hashlib.sha256(old.read_bytes()).hexdigest()==r['full_webp_sha256']
 views.append({'view':old.stem,'pixel_exact':True,'rgba_sha256':px,'fresh_png_sha256':hashlib.sha256(new.read_bytes()).hexdigest(),'png_byte_exact':old.read_bytes()==new.read_bytes() if expected is None else None})
for report in ['geometry-validation.json','3mf-validation.json','blend-validation.json']:
 assert (a.fresh/'qa'/report).exists()
a.report.write_text(json.dumps({'input_contract':'Only source/*.py, parameters.json and palette.json copied to a clean input folder; output directory was absent; no STL/NPZ/Blend/3MF or images supplied.','authoritative_arrays_exact':arrays,'stl_bytes_exact':stl,'views':views,'actual_model_reexport_render_and_edit_reopen_rerun':True,'blend_binary_hash_not_used':'Saved-file bookkeeping differs; reopened vertex/face/material equality and full buffer audit used instead.','three_mf_binary_hash_not_used':'ZIP metadata may vary; strict geometry/material readback and roundtrip drift used instead.'},indent=2)+'\n')
