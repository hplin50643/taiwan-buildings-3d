"""Validate the current Asia model delivery and optionally compare an exact fresh rebuild."""
import argparse, hashlib, io, json, re, urllib.parse, zipfile
from pathlib import Path
import numpy as np
from PIL import Image
def sha(x):return hashlib.sha256(x).hexdigest()
def load(p):return json.loads(p.read_bytes())
def rgba(b,form):
 with Image.open(io.BytesIO(b)) as im:
  assert im.format==form and getattr(im,'n_frames',1)==1
  assert not any(k in im.info for k in ('icc_profile','exif','xmp'))
  return im.size,im.convert('RGBA').tobytes()
def exact(r,f):
 b=(r/f['full']).read_bytes()
 assert b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and b[20]==47
 n=int.from_bytes(b[16:20],'little')
 assert int.from_bytes(b[4:8],'little')+8==len(b)==20+n+(n%2) and (not n%2 or b[-1:]==b'\0')
 size,data=rgba(b,'WEBP'); assert list(size)==f['size_px'] and sha(data)==f['rgba_sha256']
 assert len(b)==f['webp_bytes'] and sha(b)==f['webp_sha256']
 t=(r/f['thumb']).read_bytes();ts,td=rgba(t,'WEBP')
 assert ts==(640,480) and len(t)==f['thumb_bytes'] and sha(t)==f['thumb_sha256'] and td[3::4]==b'\xff'*(640*480)
def validate(r):
 proof=load(r/'display/lossless-proof.json'); assert proof['schema']=='asia-1200-lossless-webp-v1'
 files=proof['views'];assert len(files)==9 and len({x['png'] for x in files})==9
 old=load(r/'qa/rebuild-validation.json'); before=load(r/'qa/package-verification.json')
 assert old['stl_bytes_exact'] and set(old['authoritative_arrays_exact'])=={'vertices','faces','materials','rule_indices'} and all(old['authoritative_arrays_exact'].values())
 assert before['all_checks_passed'] and before['preview_count']==9
 a={f['view']:(f['sha256'],f['png_byte_exact'],f['pixel_exact']) for f in old['views']}
 b={f['file']:(f['sha256'],f['size_px']) for f in before['previews']}
 for f in files:
  name=Path(f['png']); assert str(name.parent)=='previews' and name.suffix=='.png' and not (r/name).exists()
  assert f['full']=='display/full/'+name.stem+'.webp' and f['thumb']=='display/'+name.stem+'-640.webp'
  assert a[name.stem]==(f['png_sha256'],True,True) and b[name.name]==(f['png_sha256'],f['size_px'])
  exact(r,f)
 for f,h in proof['unchanged_sha256'].items():assert sha((r/f).read_bytes())==h,f
 declared={f['path']:f for f in load(r/'MANIFEST.json')['files']}
 sums={f:h for h,f in (x.split('  ',1) for x in (r/'SHA256SUMS').read_text().splitlines())}
 assert set(sums)==set(declared)|{'MANIFEST.json'}
 assert {f.relative_to(r).as_posix() for f in r.rglob('*') if f.is_file() and '__pycache__' not in f.parts}==set(sums)|{'SHA256SUMS'}
 for p,h in sums.items():
  f=r/p;b=f.read_bytes();assert sha(b)==h,p
  if p in declared:assert declared[p]['sha256']==h and declared[p]['bytes']==len(b),p
  assert f.suffix.lower() not in ('.jpg','.jpeg','.png','.pdf','.log')
  if f.suffix in ('.json','.blend','.md','.csv','.stl'):
   assert not any(x in b for x in (b'/workspace/',b'/home/agent/',b'/tmp/')),p
 with zipfile.ZipFile(r/'asia-administration-library.3mf') as z:
  assert z.testzip() is None and not any(n.lower().endswith(('.jpg','.jpeg','.png','.webp')) for n in z.namelist())
  assert all(not any(x in z.read(n) for x in (b'/workspace/',b'/home/agent/',b'/tmp/')) for n in z.namelist())
 for p in re.findall(r'\]\(([^)]+)\)',(r/'README.md').read_text()):
  if not urllib.parse.urlsplit(p).scheme:
   t=urllib.parse.unquote(p.split('#')[0]); assert t and (r/t).is_file(),p
 return files
def compare(r,fresh,files):
 with np.load(r/'mesh-data.npz') as a,np.load(fresh/'mesh-data.npz') as b:
  assert set(a.files)==set(b.files)=={'vertices','faces','materials','rule_indices'} and all(np.array_equal(a[k],b[k]) for k in a.files)
 assert (r/'model.stl').read_bytes()==(fresh/'model.stl').read_bytes()
 assert {str(p.relative_to(fresh)) for p in (fresh/'previews').glob('*.png')}=={f['png'] for f in files}
 for f in files:
  raw=(fresh/f['png']).read_bytes();size,data=rgba(raw,'PNG')
  assert len(raw)==f['png_bytes'] and sha(raw)==f['png_sha256'] and list(size)==f['size_px'] and sha(data)==f['rgba_sha256']
 for n in ('geometry-validation.json','3mf-validation.json','blend-validation.json','path-buffer-audit.json','render-manifest.json'):
  assert load(fresh/'qa'/n),n
 return {'status':'PASS','scope':'asia-administration-library','full_views':9,'fresh_model_png_sha_and_rgba_match':True,'authoritative_arrays_and_stl_exact':True}
def main():
 q=argparse.ArgumentParser(description=__doc__);q.add_argument('--out',type=Path,required=True);q.add_argument('--fresh',type=Path);q.add_argument('--report',type=Path);a=q.parse_args()
 fs=validate(a.out)
 report=compare(a.out,a.fresh,fs) if a.fresh else {'status':'PASS','scope':'asia-administration-library','full_views':len(fs),'fresh_model_png_sha_and_rgba_match':False,'static_only':True}
 raw=json.dumps(report,ensure_ascii=False)+'\n'
 if a.report:a.report.write_text(raw)
 print(raw,end='')
if __name__=='__main__':main()
