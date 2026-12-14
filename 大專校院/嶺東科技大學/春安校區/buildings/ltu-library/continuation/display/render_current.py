"""Render only exact released LTU colored scene; do not save or modify the source model."""
from pathlib import Path
import sys,hashlib,json,struct,zipfile,xml.etree.ElementTree as ET
import bpy,numpy as np
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
if len(args)!=1:raise ValueError("Provide one independent render directory after --.")
dest=Path(args[0]).resolve();base=Path(bpy.data.filepath).resolve().parent
if dest==base or dest.is_relative_to(base):raise ValueError("Render outside the released model directory.")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
scene_file=base/'scene.blend'
mf=base/'continuation/model-colored.3mf'
stl=base/'model.stl'
assert sha(scene_file)=='79d1817407f94e1ba2a1cf5ffd83748aa1494bc280dd97324239aaffe49e158b'
assert sha(mf)=='325c734b4dc029c6f76c91595118d28fb13232a48346bb81350fa63321054c39'
assert sha(stl)=='b83ae9af72a556f200762afe11e13cd55cff55243a5dc03a38760ff971d17f74'
S=bpy.context.scene
meshes=[o for o in S.objects if o.type=='MESH' and not o.hide_render]
assert len(meshes)==1 and not any(o.type in {'FONT','CURVE','SURFACE'} and not o.hide_render for o in S.objects)
assert not any(d.type=='TEX_IMAGE' for m in bpy.data.materials if m.use_nodes for d in m.node_tree.nodes)
obj=meshes[0];mes=obj.data;vertices=np.array([v.co[:]for v in mes.vertices],dtype=np.float32);tris=np.array([f.vertices[:]for f in mes.polygons]);mi=np.array([f.material_index for f in mes.polygons])
assert len(tris)==7080 and np.bincount(mi).tolist()==[6958,122]
assert np.array_equal(np.array(obj.matrix_world),np.eye(4))
bin_tri=np.frombuffer(stl.read_bytes(),dtype=[('normal','<f4',3),('vertices','<f4',(3,3)),('flag','<u2')],offset=84)['vertices'];assert np.array_equal(vertices[tris],bin_tri)
with zipfile.ZipFile(mf) as arc:
 assert not any(x.lower().endswith(('.jpg','.jpeg','.png','.webp','.pdf')) for x in arc.namelist())
 x=ET.fromstring(arc.read('3D/3dmodel.model'))
ns={'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
xm=x.find('.//m:object/m:mesh',ns)
vv=np.array([[float(z.attrib[k]) for k in 'xyz'] for z in xm.findall('m:vertices/m:vertex',ns)],dtype=np.float32)
tt=np.array([[int(z.attrib[k]) for k in ['v1','v2','v3']] for z in xm.findall('m:triangles/m:triangle',ns)])
pp=np.array([int(z.attrib['p1']) for z in xm.findall('m:triangles/m:triangle',ns)])
assert np.array_equal(vv[tt],bin_tri) and np.array_equal(pp,mi)
assert S.render.engine=='BLENDER_WORKBENCH' and S.display.shading.color_type=='MATERIAL'
assert (S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage)==(1200,900,100)
assert not S.render.use_stamp
dest.mkdir(parents=True,exist_ok=True)
c=S.camera
pos=[('front',(5,-290,165)),('rear',(-190,230,150)),('west',(-280,-20,145)),('east',(280,-20,145)),('aerial',(-145,-235,220)),('westfit',(-220,-55,5))]
cameras={}
for name,loc in pos:
 c.data.type='PERSP' if name.endswith('fit') else 'ORTHO'
 c.data.lens=45;c.location=loc
 target=Vector((-36,6,20) if name=='westfit' else (0,0,20))
 c.rotation_euler=(target-c.location).to_track_quat('-Z','Y').to_euler()
 S.display.shading.show_shadows=True
 if c.data.type=='ORTHO':
  inv=c.rotation_euler.to_matrix().transposed();bb=[inv@(Vector(v)-target) for v in obj.bound_box]
  w=max(v.x for v in bb)-min(v.x for v in bb);h=max(v.y for v in bb)-min(v.y for v in bb)
  c.data.ortho_scale=max(w,h*4/3)*1.12
 cameras[name]={'camera':list(loc),'target':list(target),'mode':c.data.type,'lens':c.data.lens,'orthographic_scale':c.data.ortho_scale if c.data.type=='ORTHO' else None}
 P=dest/(name+'.png');S.render.filepath=str(P);bpy.ops.render.render(write_still=True)
 raw=P.read_bytes();off=8;clean=[raw[:8]]
 while off<len(raw):
  n=struct.unpack_from('>I',raw,off)[0];tag=raw[off+4:off+8]
  if tag not in {b'eXIf',b'tEXt',b'iTXt',b'zTXt',b'tIME'}:clean.append(raw[off:off+n+12])
  off+=n+12
 assert off==len(raw);P.write_bytes(b''.join(clean))
assert sha(scene_file)=='79d1817407f94e1ba2a1cf5ffd83748aa1494bc280dd97324239aaffe49e158b'
(dest/'render-proof.json').write_text(json.dumps({'blender':bpy.app.version_string,'scene_sha256':sha(scene_file),'colored_3mf_sha256':sha(mf),'stl_sha256':sha(stl),'triangles':len(tris),'material_assignments':[6958,122],'exact_stl_triangle_order_and_3mf_assignment':True,'camera_source':'Current camera positions and orientation reused from the original public neutral preview source; no new material, geometry or physical print claim.','images':{name:sha(dest/(name+'.png')) for name,_ in pos},'cameras':cameras},indent=2)+'\n')
