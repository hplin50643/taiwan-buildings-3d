#!/usr/bin/env python3
"""Read-only exact public allowlist, hashes, metadata and private-path audit."""
from pathlib import Path
import argparse,json,hashlib,zipfile,struct,re
p=argparse.ArgumentParser();p.add_argument('package',type=Path,nargs='?',default=Path(__file__).resolve().parent.parent);a=p.parse_args();root=a.package
m=json.loads((root/'MANIFEST.json').read_text());listed={e['path']:e for e in m['files']};actual={str(p.relative_to(root))for p in root.rglob('*')if p.is_file()};assert actual==set(listed)|{'MANIFEST.json','SHA256SUMS'},'Exact public allowlist mismatch'
markers=[('/'+'workspace/').encode(),('/'+'home/agent/').encode(),('/'+'tmp/').encode(),('web'+'dav').encode(),('APPROVED'+'-FACE-CONTRACT').encode(),('verification-'+'20261024').encode()]
for name,e in listed.items():
 path=root/name;assert not path.is_symlink();raw=path.read_bytes();assert len(raw)==e['bytes'] and hashlib.sha256(raw).hexdigest()==e['sha256'],name
 assert not any(mark.lower()in raw.lower()for mark in markers),('private marker',name)
 if path.suffix=='.png':
  assert raw[:8]==b'\x89PNG\r\n\x1a\n';i=8
  while i<len(raw):
   n=struct.unpack_from('>I',raw,i)[0];assert raw[i+4:i+8]not in (b'tEXt',b'zTXt',b'iTXt',b'eXIf',b'tIME');i+=12+n
 if path.suffix=='.webp':
  assert raw[:4]==b'RIFF' and raw[8:12]==b'WEBP' and struct.unpack_from('<I',raw,4)[0]+8==len(raw),name
  i=12;chunks=[]
  while i<len(raw):
   tag,n=struct.unpack_from('<4sI',raw,i);assert tag in (b'VP8X',b'ALPH',b'VP8 ',b'VP8L'),(name,tag)
   chunks.append(tag);i+=8+n+(n%2);assert i<=len(raw),name
  assert i==len(raw) and sum(c in (b'VP8 ',b'VP8L') for c in chunks)==1,name
  if name.startswith('previews/'):assert b'VP8L' in chunks,name
 if path.suffix=='.3mf':
  with zipfile.ZipFile(path)as z:
   assert set(z.namelist())=={'[Content_Types].xml','_rels/.rels','3D/3dmodel.model'}
   for nn in z.namelist():assert not any(mark.lower()in z.read(nn).lower()for mark in markers)
rows={line.split('  ',1)[1]:line.split('  ',1)[0]for line in(root/'SHA256SUMS').read_text().splitlines()};assert set(rows)==set(listed)|{'MANIFEST.json'}
for name,h in rows.items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==h
pairs=re.findall(r'\[!\[[^\]]*\]\((display/[^)]+)\)\]\((previews/[^)]+)\)',(root/'README.md').read_text())
expected={('display/'+n+'-640.webp','previews/'+n+'.webp') for n in json.loads((root/'display/preview-proof.json').read_text())['views']}
assert len(pairs)==9 and len(set(pairs))==9 and set(pairs)==expected and all((root/p).is_file() for pair in pairs for p in pair)
import subprocess,sys
subprocess.run([sys.executable,str(root/'verify_display.py')],check=True,capture_output=True,text=True)

assert not any(Path(n).suffix.lower()in ['.stl','.jpg','.jpeg','.pdf','.html','.npz']for n in actual)
print(json.dumps({'status':'PASS','exact_public_files_including_indexes':len(actual),'payload_bytes':sum(x['bytes']for x in listed.values()),'nine_actual_preview_links':True,'private_path_and_source_media_audit':True,'manifest_sha256':hashlib.sha256((root/'MANIFEST.json').read_bytes()).hexdigest()},indent=2))
