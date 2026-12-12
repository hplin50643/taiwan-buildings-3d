"""Validate only seven current gray-roof full WebPs; historic baseline/v2 remains separate."""
from pathlib import Path
import argparse,hashlib,io,json,re,struct,zlib
from PIL import Image
R=Path(__file__).resolve().parent
V=('front','rear','elevation','source-angle','left','right','top')
p=argparse.ArgumentParser();p.add_argument('--fresh',type=Path);p.add_argument('--require-retired',action='store_true');a=p.parse_args()
def sha(b):return hashlib.sha256(b).hexdigest()
def check(x,label):
 if not x:raise SystemExit(label)
def get(n):return (R/n).read_bytes()
def j(n):return json.loads(get(n))
F=j('display/lossless-proof.json'); C=F['views']
check(set(C)==set(V),'restricted 7 current views')
checks={n:k for k,n in (l.split(maxsplit=1) for l in get('SHA256SUMS').decode().splitlines())}
for n,k in checks.items():check(sha(get(n))==k,'active '+n)
check(checks.get('display/lossless-proof.json')==sha(get('display/lossless-proof.json')),'active lossless proof')
for n,k in F['protected_sha256'].items():check(sha(get(n))==k,'protected '+n)
Q=j('ROOF-DELIVERY-QA.json'); I=j('ROOF-INDEPENDENT-QA.json'); O=j('ROOF-FREEZE-MANIFEST.json'); D=j('display/preview-proof.json')
check(Q['status']=='PASS_SCOPED_APPEARANCE' and I['status']=='PASS','roof status')
check(Q['independent_public_sha256']==sha(get('ROOF-INDEPENDENT-QA.json')),'independent reviewer digest')
old={v['path']:v for v in O['files']}
A={x['repo_path'].rsplit('/ntue-bell-tower/',1)[-1]:x for x in F['archive_receipts'] if x['kind']=='roof_document'}
check(set(A)=={'README.md','README.zh-TW.md','SHA256SUMS'},'archived doc scope')
for n,v in A.items():check(v['expected']==v['actual']==old[n]['sha256'] and v['commit']=='346411ddcc58139dbd65c5c7c8926632e44cde16','archived roof doc '+n)
for n,v in old.items():
 k=v['sha256']
 if n in A:continue
 if n.startswith('appearance/') and n.endswith('.png'):
  check(C[Path(n).stem]['png_sha256']==k and C[Path(n).stem]['png_bytes']==v['size'],'historic signed '+n)
 else:check(sha(get(n))==k,'frozen roof '+n)
for q in (Q,I):
 for n,k in q['file_sha256'].items():
  if n in A:check(A[n]['actual']==k,'historical '+n)
  else:check(sha(get(n))==k,'native QA '+n)
for n,k in D['physical_artifact_hashes'].items():check(sha(get(n))==k,'prior display contract '+n)
check(D['archive_v2_freeze_sha256']==sha(get('appearance-freeze.json')),'historical v2 remains unchanged')
previous={Path(v['path']).stem:v['sha256'] for v in j('appearance-freeze.json')['files'] if v['path'].startswith('appearance/') and v['path'].endswith('.png')}
oldpix={Path(x['repo_path']).stem:x for x in F['archive_receipts'] if x['kind']=='previous_v2_raw'}
check(set(oldpix)==set(previous)==set(V),'seven previous v2 archive views')
for n in V:check(oldpix[n]['expected']==oldpix[n]['actual']==previous[n] and oldpix[n]['commit']=='231817482be2109a327614f18932050eb875d173' and previous[n]!=C[n]['png_sha256'],'separate previous v2 '+n)
files=set()
for n,v in C.items():
 src=f'appearance/{n}.png'; full=f'display/full/{n}.webp'; t=D['views'][n]
 check(v['png']==src and v['webp']==full and v['thumb_asset']==t['webp'],'paths '+n)
 check(Q['image_sha256'][src]==I['image_sha256'][src]==t['original_sha256']==v['png_sha256'] and t['original_bytes']==v['png_bytes'] and t['source_rgba_sha256']==v['rgba_sha256'],'historical PNG SHA/RGBA '+n)
 if n!='front':
  k=f'display/{n}-640.webp';check(v['thumb_sha256']==t['webp_sha256']==sha(get(k)),'local thumbnail '+n)
 else:check(v['thumb_sha256']==t['webp_sha256']=='2a07a690b5b938b9fa8fa239c8d636ae7061970afef02ae1f09dee1d107baf50' and t['webp']=='docs/display/catalog/f54054b20f9397edbfbbc698-640.webp','external unchanged catalog alias')
 b=get(full);check(len(b)==v['webp_bytes'] and sha(b)==v['webp_sha256']==checks[full],'active WebP '+n)
 check(b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and struct.unpack_from('<I',b,4)[0]+8==len(b),'VP8L '+n)
 ln=struct.unpack_from('<I',b,16)[0];check(20+ln+(ln&1)==len(b),'single VP8L '+n)
 im=Image.open(io.BytesIO(b));rgba=im.convert('RGBA').tobytes()
 check(im.size==(900,800) and sha(rgba)==v['rgba_sha256'],'RGBA '+n);files.add(full)
 if a.fresh:
  raw=(a.fresh/src).read_bytes();check(len(raw)==v['png_bytes'] and sha(raw)==v['png_sha256'],'fresh PNG SHA '+n)
  check(raw[:8]==b'\x89PNG\r\n\x1a\n','PNG header '+n); ii=8
  while ii<len(raw):
   ln=struct.unpack_from('>I',raw,ii)[0]; chunk=raw[ii+4:ii+8+ln];ii+=ln+12
   check(ii<=len(raw) and zlib.crc32(chunk)==struct.unpack_from('>I',raw,ii-4)[0],'PNG CRC '+n)
   if chunk[:4]==b'IEND':break
  check(ii==len(raw) and chunk==b'IEND' and Image.open(io.BytesIO(raw)).convert('RGBA').tobytes()==rgba,'fresh exact RGBA '+n)
check(set(k.relative_to(R).as_posix() for k in (R/'display/full').glob('*.webp'))==files,'restricted active file set')
if a.require_retired:check(not any((R/v['png']).exists() for v in C.values()),'original appears in active slice')
print('Seven current gray-roof WebPs, baseline/v2 and signed historical records verified'+(' against independent fresh PNG bytes and RGBA' if a.fresh else '')+'.')
