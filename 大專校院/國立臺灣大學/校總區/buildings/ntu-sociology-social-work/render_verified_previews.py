"""Render documented views from the current published scene without saving over it."""
import argparse, hashlib, json, sys, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
import bpy, numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
p=argparse.ArgumentParser()
p.add_argument('--model',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
p.add_argument('--view',choices=['all','front','rear','elevation','left','right','top','band-undersides-detail'],default='all')
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
R=a.model.resolve(); O=a.out.resolve(); O.mkdir(parents=True,exist_ok=True)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
m=R/'scene.blend';assert Path(bpy.data.filepath).resolve()==m
s=bpy.context.scene;c=s.camera
name='NTU Sociology Social Work partial color'
o=bpy.data.objects[name]; d=np.load(R/'color-mesh.npz')
assert not o.hide_render and len(o.data.polygons)==3244 and s.render.engine=='CYCLES' and s.cycles.samples==48
assert np.allclose([list(v.co) for v in o.data.vertices],d['vertices'],rtol=0,atol=1e-6)
assert np.array_equal([list(v.vertices) for v in o.data.polygons],d['faces'])
idx=np.array([v.material_index for v in o.data.polygons])
changed=np.flatnonzero(idx!=d['materials']).tolist()
assert changed==[637,652,759,774,881,896],changed
assert all(idx[i]==0 and d['materials'][i]==1 for i in changed)
assert Counter(map(int,idx))=={0:214,1:3030}
with zipfile.ZipFile(R/'model-colored.3mf') as z:x=ET.fromstring(z.read('3D/3dmodel.model'))
ns={'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
assert x.get('unit')=='millimeter'
v3=np.array([[float(v.get(k)) for k in ('x','y','z')] for v in x.findall('.//m:vertex',ns)])
t3=x.findall('.//m:triangle',ns)
f3=np.array([[int(v.get(k)) for k in ('v1','v2','v3')] for v in t3])
assert np.allclose(v3,d['vertices'],rtol=0,atol=1e-6) and np.array_equal(f3,d['faces'])
assert all(int(t.get('p1'))==int(t.get('p2',t.get('p1')))==int(t.get('p3',t.get('p1')))==int(idx[i]) for i,t in enumerate(t3))
base=x.find('.//m:basematerials',ns)
assert base is not None and all(t.get('pid')==base.get('id') for t in t3)
for mat, prop in zip(o.data.materials,base):
 c3=[int(prop.get('displaycolor')[j:j+2],16)/255 for j in (1,3,5)]
 c3=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c3]
 shader=mat.node_tree.nodes.get('Principled BSDF')
 assert np.allclose(c3,shader.inputs['Base Color'].default_value[:3],rtol=0,atol=2e-6)

assert not any(z.type=='FONT' and not z.hide_render or z.name.startswith('NOTICE_BACKDROP') and not z.hide_render for z in s.objects)
assert not s.render.use_stamp and not any(i.source=='FILE' and i.filepath for i in bpy.data.images)
assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage)==(1200,900,100)
s.cycles.device='CPU'
s.render.image_settings.file_format='PNG'
V=[o.matrix_world @ v.co for v in o.data.vertices]
views={'front':None,'rear':((210,350,225),(0,0,34),194),'elevation':((0,-550,35),(0,0,35),172),'left':((-405,-229,253),(0,0,34),183),'right':((370,-260,240),(0,0,33),185),'top':((0,0,550),(0,0,35),173),'band-undersides-detail':((-29,-170,2),(0,-29,44),74)}
prev={}
for n,opt in views.items():
 if a.view not in ('all',n):continue
 if opt is not None:
  loc,target,scale=opt; c.location=loc; c.rotation_euler=(Vector(target)-c.location).to_track_quat('-Z','Y').to_euler(); c.data.ortho_scale=scale
 for _ in range(20):
  bpy.context.view_layer.update()
  xy=[world_to_camera_view(s,c,v) for v in V]
  limits=[min(v.x for v in xy),max(v.x for v in xy),min(v.y for v in xy),max(v.y for v in xy)]
  if n=='band-undersides-detail' or min(limits[0],limits[2],1-limits[1],1-limits[3])>.045:break
  assert n!='front','saved representative no longer fits'
  c.data.ortho_scale*=1.06
 else:raise RuntimeError(n)
 prev[n]=dict(location=list(c.location),rotation=list(c.rotation_euler),orthographic_scale=c.data.ortho_scale,projected_bounds=limits,detail_deliberately_cropped=n=='band-undersides-detail')
 s.render.filepath=str(O/(n+'.png'));bpy.ops.render.render(write_still=True)
out=dict(model_sha256={f:sha(R/f) for f in ('scene.blend','color-mesh.npz','model.stl','model-colored.3mf')},blender_version=bpy.app.version_string,samples=s.cycles.samples,device=s.cycles.device,size=[1200,900],material_counts={'0':214,'1':3030},historical_npz_to_current_blend_indices=changed,current_3mf_and_blend_match=True,views=prev)
(O/'camera-proof.json').write_text(json.dumps(out,indent=2)+'\n')

