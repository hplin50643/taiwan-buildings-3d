#!/usr/bin/env python3
"""Verify current NTIN display files; optionally compare a fresh public rebuild."""
import argparse, hashlib, json
from pathlib import Path
from PIL import Image
def sha(path):
 return hashlib.sha256(path.read_bytes()).hexdigest()
def rgba(path):
 with Image.open(path) as im:
  return list(im.size), hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()
def verify(root, replay=None):
 proof=json.loads((root/'display/render-proof.json').read_text())
 manifest=json.loads((root/'qa/render-manifest.json').read_text())
 expected={v['name'] for v in manifest['views']}
 assert len(expected)==9 and set(proof['views'])==expected
 assert {p.stem for p in (root/'previews').glob('*.webp')}==expected
 assert not list((root/'previews').glob('*.png'))
 for p,h in proof['source_objects'].items():assert sha(root/p)==h,p
 for name, p in proof['views'].items():
  big=root/'previews'/f'{name}.webp'; thumb=root/'display'/f'{name}-640.webp'
  for f,k in ((big,'full'),(thumb,'thumb')):
   with Image.open(f) as im:
    assert im.format=='WEBP' and not (set(im.info)&{'icc_profile','exif','xmp'}),f
   assert sha(f)==p[k]['sha256'] and f.stat().st_size==p[k]['bytes'],f
  assert rgba(big)==(p['dimensions'],p['rgba_sha256']),name
  with Image.open(thumb) as im:assert max(im.size)==640,name
  if replay:
   assert rgba(replay/'previews'/f'{name}.png')==(p['dimensions'],p['rgba_sha256']),f'{name}: replay RGBA differs'
 return sorted(expected)
if __name__=='__main__':
 cli=argparse.ArgumentParser(description=__doc__)
 cli.add_argument('--replay',type=Path)
 args=cli.parse_args()
 print(json.dumps({'verified':verify(Path(__file__).resolve().parents[1],args.replay)}))

