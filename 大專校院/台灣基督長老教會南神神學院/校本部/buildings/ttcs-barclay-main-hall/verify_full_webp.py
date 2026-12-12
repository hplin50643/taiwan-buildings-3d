"""Verify the exact five current full-size WebPs; with --fresh check clean native PNGs."""
from pathlib import Path
from PIL import Image
import argparse, hashlib, io, json, struct, zlib
A=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--strict-retired',action='store_true');p.add_argument('--fresh',type=Path);a=p.parse_args()
def sha(data):return hashlib.sha256(data).hexdigest()
def load(path):return path.read_bytes()
def ok(v,why):
 if not v: raise SystemExit(why)
proof=json.loads(load(A/'display/lossless-proof.json'))
views={'front','rear','elevation','left_oblique','top'}
ok(len(proof['views'])==5 and {v['view'] for v in proof['views']}==views,'five closed view names')
pins=proof['historic_proof_sha256']
ok(set(pins)=={'qa/isolated-rebuild.json','qa/render-reopen-validation.json','qa/render-manifest.json'},'historic proof set')
for n,s in pins.items():ok(sha(load(A/n))==s,n)
history=json.loads(load(A/'qa/isolated-rebuild.json'))['files_identical']
historical={r['path']:r for r in json.loads(load(A/'qa/render-manifest.json'))['files']}
ok(set(historical)=={f'previews/{v}.png' for v in views},'historic views')
ck={n:h for h,n in (l.split(maxsplit=1) for l in (A/'CHECKSUMS.sha256').read_text().splitlines())}
ok(ck.get('display/lossless-proof.json')==sha(load(A/'display/lossless-proof.json')),'no signed WebP proof')
if a.strict_retired:ok(not list((A/'previews').glob('*.png')),'actively retired PNG still present')
for v in proof['views']:
 name=v['view']; png=f'previews/{name}.png'; full=f'display/full/{name}.webp'; thumb=f'display/{name}-640.webp'
 ok((png,full,thumb)==(v['original_png'],v['full_webp'],v['display_webp']),name)
 ok(history[png]==historical[png]['sha256']==v['original_png_sha256'] and historical[png]['bytes']==v['original_png_bytes'],png)
 b=load(A/full); ok(len(b)==v['full_webp_bytes'] and sha(b)==ck[full]==v['full_webp_sha256'],full)
 ok(b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and struct.unpack_from('<I',b,4)[0]+8==len(b) and 20+struct.unpack_from('<I',b,16)[0]+(struct.unpack_from('<I',b,16)[0]&1)==len(b), 'single static VP8L '+name)
 r=Image.open(io.BytesIO(b)); ok(r.format=='WEBP' and r.size==(1200,1200) and list(r.size)==v['size'],name)
 rgba=r.convert('RGBA').tobytes(); ok(sha(rgba)==v['rgba_sha256'],name)
 t=load(A/thumb);ok(sha(t)==ck[thumb]==v['display_webp_sha256'] and Image.open(io.BytesIO(t)).size==(640,640),thumb)
 if a.fresh is not None:
  raw=load(a.fresh/png);ok(len(raw)==v['original_png_bytes'] and sha(raw)==v['original_png_sha256'],'fresh normalized PNG differs '+name)
  ok(raw[:8]==b'\x89PNG\r\n\x1a\n','PNG signature '+name); pos=8
  while pos<len(raw):
   l=struct.unpack_from('>I',raw,pos)[0]; body=raw[pos+4:pos+8+l]; pos+=l+12
   ok(pos<=len(raw) and zlib.crc32(body)==struct.unpack_from('>I',raw,pos-4)[0],'CRC '+name)
   if body[:4]==b'IEND': break
  ok(pos==len(raw) and body==b'IEND','PNG trailing bytes '+name)
  x=Image.open(io.BytesIO(raw));ok(x.size==r.size and x.convert('RGBA').tobytes()==rgba,'fresh RGBA differs '+name)
print('Five scoped native WebPs passed'+(' with independently rebuilt PNG hashes and pixels' if a.fresh else ''))
