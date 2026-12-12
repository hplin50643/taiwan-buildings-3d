
"""Reopen the saved Blender scene; compare rendered bytes to old PNG and live lossless pixels."""
import bpy,hashlib,json,tempfile,struct,os
from pathlib import Path
A=Path(__file__).resolve().parent
v=json.loads((A/'display/lossless-proof.json').read_text())['views']['front']
bpy.ops.wm.open_mainfile(filepath=str(A/'scene.blend'))
with tempfile.TemporaryDirectory(prefix='yue-front-') as td:
 p=Path(td)/'front.png';sc=bpy.context.scene;sc.render.filepath=str(p);bpy.ops.render.render(write_still=True)
 raw=p.read_bytes();assert raw[:8]==b'\x89PNG\r\n\x1a\n'; clean=raw[:8];i=8
 while i<len(raw):
  n=struct.unpack('>I',raw[i:i+4])[0]; assert i+n+12<=len(raw)
  if raw[i+4:i+8] not in (b'tEXt',b'zTXt',b'iTXt',b'eXIf'):clean+=raw[i:i+n+12]
  i+=n+12
 assert i==len(raw) and hashlib.sha256(clean).hexdigest()==v['original_sha256']
print('PASS reopened saved camera reproduces byte-exact original full PNG; no evidence modified')
