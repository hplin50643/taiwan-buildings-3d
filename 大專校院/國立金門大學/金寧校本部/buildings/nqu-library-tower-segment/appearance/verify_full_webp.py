"""Verify display bytes, optional archived PNGs, and a fresh exact Blender replay."""
import argparse,hashlib,json,struct
from pathlib import Path
from PIL import Image
A=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def parse(p):return json.loads(p.read_text(encoding='utf-8'))
def must(cond,label):
 if not cond:raise SystemExit(f'FAIL: {label}')
def rgba(p,size):
 with Image.open(p) as i:
  must(i.size==tuple(size),str(p)+' dimensions')
  return i.convert('RGBA').tobytes()
def vp8l(p):
 b=p.read_bytes()
 must(b[:4]==b'RIFF' and b[8:12]==b'WEBP' and (len(b)-8)==struct.unpack('<I',b[4:8])[0],str(p)+' RIFF')
 idx=12; kinds=[]
 while idx<len(b):
  must(idx+8<=len(b),str(p)+' chunk header')
  t=b[idx:idx+4];n=struct.unpack('<I',b[idx+4:idx+8])[0]
  kinds.append(t);idx+=8+n+(n%2)
 must(idx==len(b) and kinds==[b'VP8L'],str(p)+' only VP8L is allowed')
 return b
parser=argparse.ArgumentParser(__doc__)
parser.add_argument('--archive-png-dir',type=Path,help='A validated copy of the pre-migration appearance/previews directory')
parser.add_argument('--replay-appearance',type=Path,help='Fresh render output appearance directory from the exact source ZIP')
opts=parser.parse_args()
proof=parse(A/'display/full-proof.json')
signed_path=A/'qa-continuous-walls/render-manifest.json'
must(sha(signed_path.read_bytes())==proof['fixed_manifest_sha256'],'immutable renderer receipt')
signed=parse(signed_path)
expected={'front','rear','elevation','top'}
must(set(proof['views'])==expected,'exact four view names')
rows={Path(r['path']).stem:r for r in signed['files']}
must(set(rows)==expected and signed.get('visual_inspection_pending') is False,'signed original four accepted views')
if opts.replay_appearance:
 recovery=parse(opts.replay_appearance/'qa-continuous-walls/render-manifest.json')
 must({k:recovery[k] for k in ('blender','samples','resolution','files')}=={k:signed[k] for k in ('blender','samples','resolution','files')},'fresh renderer definition and exact records')
for name,view in proof['views'].items():
 q=A/'display/full'/f'{name}.webp';o=rows[name]
 must(o['sha256']==view['original_sha256'] and o['bytes']==view['original_bytes'],name+' frozen receipt exact')
 must(sha(vp8l(q))==view['webp_sha256'],name+' WebP hash')
 full=rgba(q,signed['resolution'])
 must(sha(full)==view['rgba_sha256'],name+' WebP RGBA pixels')
 dirs=[]
 if opts.archive_png_dir:dirs.append(opts.archive_png_dir)
 if opts.replay_appearance:dirs.append(opts.replay_appearance/'previews')
 for directory in dirs:
  p=directory/f'{name}.png'; b=p.read_bytes()
  must(len(b)==o['bytes'] and sha(b)==o['sha256'],name+' original PNG bytes')
  must(full==rgba(p,signed['resolution']),name+' PNG versus WebP exact RGBA')
print(json.dumps({'exact_webp_views':sorted(expected),'archived_png_comparison':bool(opts.archive_png_dir),'fresh_native_render':bool(opts.replay_appearance)}))
