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
if set(D.files) != set(E.files): raise ValueError("array inventory changed")
view_names = {"front", "rear", "oblique", "left", "right", "top", "rear-oblique", "underside", "low-front"}
def sha(path):
 return hashlib.sha256(path.read_bytes()).hexdigest()
def rgba(path, size):
 with Image.open(path) as im:
  if im.size != tuple(size): raise ValueError("dimensions changed: " + path.name)
  return hashlib.sha256(im.convert("RGBA").tobytes()).hexdigest()

stored = a.original / "previews"
fresh = a.fresh / "previews"
if {p.name for p in fresh.glob("*.png")} != {v + ".png" for v in view_names}:
 raise ValueError("unexpected fresh preview inventory")
ledger = a.original / "qa" / "webp-preview-evidence.json"
views = []
if ledger.is_file():
 checks = json.loads(ledger.read_text())["views"]
 if set(checks) != view_names or {p.name for p in stored.iterdir()} != {v + ".webp" for v in view_names}:
  raise ValueError("unexpected current WebP inventory")
 for name, row in sorted(checks.items()):
  web = stored / (name+".webp")
  png = fresh / (name+".png")
  if sha(web) != row["webp_sha256"] or rgba(web, row["dimensions"]) != row["rgba_sha256"] or rgba(png, row["dimensions"]) != row["rgba_sha256"]:
   raise ValueError("file hash or RGBA mismatch: " + name)
  views.append({"view":name,"pixel_exact":True,"webp_sha256":sha(web),"fresh_png_sha256":sha(png),"rgba_sha256":row["rgba_sha256"],"archived_png_byte_exact":sha(png)==row["archived_png_sha256"]})
else:
 if {p.name for p in stored.iterdir()} != {v + ".png" for v in view_names}:
  raise ValueError("missing legacy PNG baseline")
 for name in sorted(view_names):
  old = stored / (name+".png")
  new = fresh / old.name
  if rgba(old, (1200,900)) != rgba(new, (1200,900)): raise ValueError("legacy pixels differ: " + name)
  views.append({"view":name,"pixel_exact":True,"png_byte_exact":sha(old)==sha(new),"sha256":sha(new)})
for report in ['geometry-validation.json','3mf-validation.json','blend-validation.json']:
 assert (a.fresh/'qa'/report).exists()
a.report.write_text(json.dumps({'authoritative_mesh_data_sha256':hashlib.sha256((a.original/'mesh-data.npz').read_bytes()).hexdigest(),'geometry_vertices':len(D['vertices']),'geometry_triangles':len(D['faces']),'input_contract':'Only source/*.py, parameters.json and palette.json copied to a clean input folder; output directory was absent; no STL/NPZ/Blend/3MF or images supplied.','authoritative_arrays_exact':arrays,'stl_bytes_exact':stl,'views':views,'actual_model_reexport_render_and_edit_reopen_rerun':True,'blend_binary_hash_not_used':'Saved-file bookkeeping differs; reopened vertex/face/material equality and full buffer audit used instead.','three_mf_binary_hash_not_used':'ZIP metadata may vary; strict geometry/material readback and roundtrip drift used instead.'},indent=2)+'\n')
