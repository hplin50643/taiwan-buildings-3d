"""Verify the current original-size WebP set, and optionally fresh normalized native PNGs."""
from pathlib import Path
from PIL import Image
import argparse,hashlib,io,json,struct,zlib
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--fresh',type=Path);p.add_argument('--strict-retired',action='store_true');a=p.parse_args()
def sha(b):return hashlib.sha256(b).hexdigest()
def val(g,msg):
 if not g:raise SystemExit(msg)
def get(x):return (A/x).read_bytes()
P=json.loads(get('display/lossless-proof.json')); V=P['views']
N={'front','rear','elevation','left_oblique','top'}
val(set(V)==N,'five exact views required')
files=set()
orig=json.loads(get('qa/isolated-rebuild.json'))['files_identical']
review=json.loads(get('qa/source-visual-review.json'))['preview_sha256']
raw_manifest={x['path']:x for x in json.loads(get('qa/render-manifest.json'))['files']}
scene=json.loads(get('qa/render-reopen-validation.json'))
val(scene['all_five_camera_reopen_render_exact'] and scene['front_sha256']==V['front']['png_sha256'],'historic delivered front mismatch')
thumb_proof=json.loads(get('display/preview-proof.json'))
thumb_views=thumb_proof['views'];val(set(thumb_views)==N,'thumbnail view set')
val(thumb_proof['source_commit']=='4e98a277c4fd3ec0794575ad445e8ed75fc1b18f','archived thumbnail source')
for path,d in thumb_proof['native'].items():val(sha(get(path))==d,'thumbnail signed native '+path)
pins=P['historic_records_sha256']
val(set(pins)=={f'qa/{x}.json' for x in ('render-manifest','render-reopen-validation','source-visual-review','isolated-rebuild','scene-validation')}|{'display/preview-proof.json'},'historic proof set')
for n,k in pins.items():val(sha(get(n))==k,n)
ck={n:k for k,n in (x.split(maxsplit=1) for x in get('SHA256SUMS').decode().splitlines())}
val(all(sha(get(n))==h for n,h in ck.items()),'active SHA256SUMS')
val(ck.get('display/lossless-proof.json')==sha(get('display/lossless-proof.json')),'current proof hash')
for n,e in V.items():
 original=f'previews/{n}.png'; current=f'display/full/{n}.webp'; thumb=f'display/{n}-640.webp'
 val((original,current,thumb)==(e['original_png'],e['full_webp'],e['thumbnail_webp']),n)
 val(orig[original]==scene['files_identical'][original]==review[original]==raw_manifest[original]['sha256']==e['png_sha256'] and raw_manifest[original]['bytes']==e['png_bytes'],'historical '+n)
 val(sha(get(thumb))==ck[thumb]==e['thumb_sha256']==thumb_views[n]['webp_sha256'],thumb)
 val(thumb_views[n]['source']==original and thumb_views[n]['png_sha256']==e['png_sha256'] and thumb_views[n]['source_rgba_sha256']==e['rgba_sha256'],'frozen thumbnail provenance '+n)
 b=get(current); val(len(b)==e['webp_bytes'] and sha(b)==ck[current]==e['webp_sha256'],current)
 val(b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and struct.unpack_from('<I',b,4)[0]+8==len(b),'VP8L container '+n)
 l=struct.unpack_from('<I',b,16)[0];val(20+l+(l&1)==len(b),'single static VP8L '+n)
 im=Image.open(io.BytesIO(b)); pix=im.convert('RGBA').tobytes()
 val(im.size==(1200,1200) and im.format=='WEBP' and sha(pix)==e['rgba_sha256'],'viewport pixel hash '+n)
 files.add(current)
 if a.fresh:
  b=(a.fresh/original).read_bytes();val(len(b)==e['png_bytes'] and sha(b)==e['png_sha256'],'fresh PNG SHA '+n)
  val(b[:8]==b'\x89PNG\r\n\x1a\n','PNG signature '+n); p=8
  while p<len(b):
   length=struct.unpack_from('>I',b,p)[0]; chunk=b[p+4:p+8+length];p+=length+12
   val(p<=len(b) and zlib.crc32(chunk)==struct.unpack_from('>I',b,p-4)[0],'CRC '+n)
   if chunk[:4]==b'IEND':break
  val(p==len(b) and chunk==b'IEND','PNG trailing '+n)
  old=Image.open(io.BytesIO(b)); val(old.size==im.size and old.convert('RGBA').tobytes()==pix,'fresh pixels '+n)
val(set(x.relative_to(A).as_posix() for x in (A/'display/full').glob('*.webp'))==files,'extra full image')
if a.strict_retired:val(not list((A/'previews').glob('*.png')),'retired PNG in current package')
print('Five full-size WebPs, protected historic QA'+(' and fresh native PNG SHA/CRC/pixels' if a.fresh else '')+' passed.')
