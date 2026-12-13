#!/usr/bin/env python3
"""Verify active package, fixed historical proof/PNG hashes and full-size WebP."""
from pathlib import Path
from PIL import Image
import argparse,hashlib,json,struct,zlib
R=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def H(p):return sha(p.read_bytes())
def J(p):return json.loads(p.read_bytes())
def metrics(p):
 with Image.open(p) as im:
  assert getattr(im,'n_frames',1)==1
  return list(im.size),sha(im.convert('RGBA').tobytes())
def png_records(p):
 b=p.read_bytes()
 assert b[:8]==b'\x89PNG\r\n\x1a\n'
 i=8; rows=[]; pixels=[]
 while i<len(b):
  n=int.from_bytes(b[i:i+4],'big'); k=b[i+4:i+8]; v=b[i+8:i+8+n]; c=int.from_bytes(b[i+8+n:i+12+n],'big')
  assert zlib.crc32(k+v)==c
  tag=k.decode()
  if k==b'tEXt':tag+=':'+v.partition(b'\0')[0].decode('latin1')
  rows.append([tag,n,sha(v)])
  if k==b'IDAT':pixels.append(v)
  i+=12+n
 assert i==len(b) and rows[-1][0]=='IEND'
 digest=sha(b''.join(pixels)); positions=[j for j,x in enumerate(rows) if x[0]=='IDAT']
 assert positions==list(range(positions[0],positions[-1]+1))
 rows[positions[0]:positions[-1]+1]=[['IDAT',sum(len(v) for v in pixels),digest]]
 return rows,digest
def sums(p):
 rows=[l.split('  ',1) for l in p.read_text().splitlines() if l.strip()]
 d={n:h for h,n in rows}
 assert len(rows)==len(d)
 return d
def main():
 p=argparse.ArgumentParser();p.add_argument('--require-retired',action='store_true');p.add_argument('--fresh',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
 q=J(R/'display/lossless-proof.json'); N=q['native']; ims=N['views']; active=sums(R/'SHA256SUMS')
 assert len(ims)==10 and q['scope']=='nuk-sports-leisure' and q['archive_commit']=='cc41b4f71d3848b3bb45ed4baf6ad132f77fe1c9'
 assert all(H(R/name)==h for name,h in active.items())
 for name,h in q['signed_guard_sha256'].items():assert H(R/name)==h
 d=J(R/'DELIVERY-QA.json'); assert d['status']=='PASS' and all(d['checks'].values()) and d['geometry_change'] is False and d['count_delta']==0
 assert d['fully_colored_exterior'] is False and d['partial_color_incomplete'] is True
 assert H(R/'color-mesh.npz')==d['mesh_sha256'] and H(R/'model.stl')==J(R/'FREEZE-MANIFEST.json')['original_STL_sha256']
 prev=J(R/'display/preview-proof.json')
 for name,h in prev['native_sha256'].items():assert H(R/name)==h
 for name,v in ims.items():
  s=Path(name).stem; w='display/full/'+s+'.webp'; path=R/w
  assert path.read_bytes()[12:16]==b'VP8L' and path.stat().st_size==v['webp_bytes']
  assert H(path)==active[w]==v['webp_sha256']
  assert metrics(path)==(v['dimensions'],v['rgba_sha256'])
  assert v['fresh_nonvolatile_png_exact'] is True
  h=v['original_sha256']; row=prev['views'][name]
  assert h==d['images_sha256'][name]==J(R/'NO-TEXT-QA.json')['images_sha256'][name]==row['original_sha256']
  assert row['original_rgba_sha256']==v['rgba_sha256'] and row['png_bytes']==v['original_bytes']
  assert name not in active and name not in q['protected_history']
  if a.require_retired:assert not (R/name).exists()
  if a.archive:
   old=a.archive/name
   assert H(old)==h and old.stat().st_size==v['original_bytes'] and metrics(old)==metrics(path)
   assert png_records(old)==(v['source_chunks'],v['source_idat_sha256'])
  if a.fresh:
   reb=a.fresh/name
   assert metrics(reb)==metrics(path)
   chunks,i=png_records(reb)
   omit={'tEXt:Date','tEXt:RenderTime','tEXt:cycles.ViewLayer.total_time','tEXt:cycles.ViewLayer.render_time','tEXt:cycles.ViewLayer.synchronization_time'}
   assert i==v['source_idat_sha256'] and [x for x in chunks if x[0] not in omit]==[x for x in v['source_chunks'] if x[0] not in omit]
 for name,h in q['protected_history'].items():assert H(R/name)==h
 assert N['delivered_scene_reopen']['rgba_sha256']==ims['preview.png']['rgba_sha256']
 print('PASS:',len(ims),'1200×900 full lossless WebP; active checksums, unchanged current NO-TEXT and historical color QA and pinned PNG hashes')
if __name__=='__main__':main()
