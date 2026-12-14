#!/usr/bin/env python3
"""Compare every current WebP's RGBA against the unchanged native PNG renderer."""
import argparse,json
from pathlib import Path
import numpy as np
from verify_current_previews import VIEWS,load_verified,decode,sha
p=argparse.ArgumentParser()
p.add_argument('--original',type=Path,required=True)
p.add_argument('--fresh',type=Path,required=True)
p.add_argument('--report',type=Path,required=True)
a=p.parse_args()
with np.load(a.original/'mesh-data.npz') as d,np.load(a.fresh/'mesh-data.npz') as e:
    assert set(d.files)==set(e.files)
    arrays={k:bool(np.array_equal(d[k],e[k])) for k in d.files}
    assert all(arrays.values())
    vertices,triangles=len(d['vertices']),len(d['faces'])
assert (a.original/'model.stl').read_bytes()==(a.fresh/'model.stl').read_bytes()
assert {q.name for q in (a.fresh/'previews').glob('*.png')}=={v+'.png' for v in VIEWS}
j,Verified=load_verified(a.original)
views=[]
for v in VIEWS:
    f=a.fresh/'previews'/(v+'.png')
    assert Verified[v][1]==decode(f),v
    views.append(dict(view=v,rgba_sha256=sha(decode(f)),webp_sha256=j['views'][v]['webp_sha256'],native_png_sha256=sha(f.read_bytes()),historic_png_byte_match=sha(f.read_bytes())==j['views'][v]['original_png_sha256']))
for n in ('geometry-validation.json','3mf-validation.json','blend-validation.json','path-buffer-audit.json'):
    assert json.loads((a.fresh/'qa'/n).read_text())
a.report.write_text(json.dumps({'authoritative_mesh_data_sha256':sha((a.original/'mesh-data.npz').read_bytes()),'geometry_vertices':vertices,'geometry_triangles':triangles,'authoritative_arrays_exact':arrays,'stl_bytes_exact':True,'all_nine_original_size_webp_match_native_RGBA':True,'views':views},indent=2)+'\n')
