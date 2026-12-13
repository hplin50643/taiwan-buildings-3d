"""Recolor exact original STL triangles without changing geometry. Python + numpy."""
from pathlib import Path
import struct,hashlib,json,zipfile,xml.etree.ElementTree as E
import numpy as np
A=Path(__file__).resolve().parents[1];R=A.parent
SOURCE_SHA='ba1df9536ddd431f5e61a24251ca196af979fda99bafb66a44f38827335132d6'
PALETTE=[('neutral_walls_lower_roofs_fascia_and_unknown','#AAA79F'),('historical_dark_main_roof_proxy','#505653'),('north_upper_window_recess_shadow_proxy','#404649')]
def classify(tri):
 t=(tri-np.array([0,0,1.78]))/1.30;lo=t.min(axis=1);hi=t.max(axis=1);norm=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
 color=np.zeros(len(t),dtype=int);why=np.full(len(t),'occluded_walls_lower_roofs_portico_fascia_steps_and_unknown_neutral',dtype=object)
 def xx(a,b):return (lo[:,0]>=a-.001)&(hi[:,0]<=b+.001)
 def yy(a,b):return (lo[:,1]>=a-.001)&(hi[:,1]<=b+.001)
 north=np.all(abs(t[:,:,2]-(8.20-(t[:,:,1]-1.98)*.28/4.065))<.001,axis=1)&xx(-53.26,53.26)&yy(1.98,6.045)&(norm[:,2]>.0001)
 south=np.all(abs(t[:,:,2]-(7.92+(t[:,:,1]+2.9)*.28/3.98))<.001,axis=1)&xx(-53.26,53.26)&yy(-2.9,1.08)&(norm[:,2]>.0001)
 ridge=np.all(abs(t[:,:,2]-8.20)<.001,axis=1)&xx(-53.26,53.26)&yy(1.08,1.98)&(norm[:,2]>.0001)
 assert [int(x.sum()) for x in [north,south,ridge]]==[2,4,2]
 for m,name in [(north,'north_slope'),(south,'south_slope'),(ridge,'existing_flattened_ridge')]:
  color[m]=1;why[m]='2021_article_aerial_dark_main_roof_'+name+'_bounded_same_material_to_tree_obscured_end'
 assert int((color==1).sum())==8
 # Window recess planes are those cut by the original builder; not wall, frame,
 # reveals or actual glass. The hidden repetitions are explicitly inferred.
 r=[(x+dx,3.30,4.82) for x in (-46.75,-35.75,-24.75,-13.75,25.25,36.25,47.25) for dx in (-1.87,1.87)]
 r += [(-.10,4.1,4.92),(5.5,4.8,4.92),(11.1,4.1,4.92)]
 for x,w,z in r:
  m=(np.abs(t[:,:,1]-5.63)<.00008).all(axis=1)&xx(x-w/2,x+w/2)&(lo[:,2]>=z-.00008)&(hi[:,2]<=7.+.00008)&(norm[:,1]>.0001)
  assert m.sum()==2 and (color[m]==0).all()
  color[m]=2;why[m]='2020_2021_north_upper_dark_openings_opaque_proxy_bounded_same_band_not_individually_observed'
 assert [(color==i).sum() for i in range(3)]==[7864,8,34]
 return color,why

def writezip(path,files):
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for name,data in files:
   info=zipfile.ZipInfo(name,(2026,10,20,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o644<<16;z.writestr(info,data)
def main():
 (A/'qa').mkdir(exist_ok=True);(A/'previews').mkdir(exist_ok=True)
 raw=(R/'model.stl').read_bytes();assert hashlib.sha256(raw).hexdigest()==SOURCE_SHA
 n=struct.unpack_from('<I',raw,80)[0];assert len(raw)==84+50*n
 tri=np.array([struct.unpack_from('<9f',raw,96+50*i) for i in range(n)],dtype=np.float64).reshape(n,3,3)
 v,inv=np.unique(tri.reshape(-1,3),axis=0,return_inverse=True);f=inv.reshape(-1,3)
 colors,why=classify(tri);assert set(colors)==set(range(len(PALETTE)))
 # .17g exactly roundtrips every source float32 value as float64.
 ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02';E.register_namespace('',ns)
 model=E.Element('{'+ns+'}model',{'unit':'millimeter','{http://www.w3.org/XML/1998/namespace}lang':'en-US'});res=E.SubElement(model,'resources');bm=E.SubElement(res,'basematerials',{'id':'20'})
 for name,color in PALETTE:E.SubElement(bm,'base',{'name':name,'displaycolor':color+'FF'})
 obj=E.SubElement(res,'object',{'id':'1','type':'model','pid':'20','pindex':'1','name':'CYCU Huai En Hall Circa2021 Roof and North Upper Window Recess Study original surface'});mesh=E.SubElement(obj,'mesh');vs=E.SubElement(mesh,'vertices');ts=E.SubElement(mesh,'triangles')
 for p in v:E.SubElement(vs,'vertex',dict(zip('xyz',[format(float(x),'.17g') for x in p])))
 for t,col in zip(f,colors):E.SubElement(ts,'triangle',{'v1':str(t[0]),'v2':str(t[1]),'v3':str(t[2]),'pid':'20','p1':str(col),'p2':str(col),'p3':str(col)})
 E.SubElement(E.SubElement(model,'build'),'item',{'objectid':'1'})
 writezip(A/'cycuhuaien-appearance.3mf',[
 ('[Content_Types].xml',b'<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'),
 ('_rels/.rels',b'<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'),
 ('3D/3dmodel.model',E.tostring(model,encoding='utf-8',xml_declaration=True))])
 (A/'palette.json').write_text(json.dumps({'materials':[{'id':n,'srgb':c} for n,c in PALETTE],'colors':'Dark historical main roof verified by 2021 article aerial. Dark upper north-facing apertures are visible in 2020 completion and 2021 award photos and the project documentation, without a precise photographer date for every image. Upper recess surfaces approximate the tonal difference, not calibrated glass or frame materials.','scope':'Historical circa 2021 model. Existing eight roof and flattened ridge triangles unchanged; 34 original bounded upper north window recess bottom triangles adopt one dark opaque proxy. Repetition under trees and within the same modeled window band is an estimate. Walls, side windows, all ground-floor recesses, reveal returns, railings, soffits and base remain neutral. No 2024 PV and no new geometry or current survey claim.'},ensure_ascii=False,indent=2)+'\n')
 (A/'face-materials.json').write_text(json.dumps({'source_stl_sha256':SOURCE_SHA,'vertices':len(v),'triangles':len(f),'original_triangle_order_unchanged':True,'face_material_indices':colors.tolist(),'face_reasons':why.tolist()},indent=2)+'\n')
 print(json.dumps({'faces':len(f),'vertices':len(v),'materials':dict(zip([x[0] for x in PALETTE],np.bincount(colors).tolist()))}))
if __name__=='__main__':main()
