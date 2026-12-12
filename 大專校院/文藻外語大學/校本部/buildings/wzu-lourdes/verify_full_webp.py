#!/usr/bin/env python3
from pathlib import Path
from io import BytesIO
from PIL import Image
from hashlib import sha256
import argparse,json
p=argparse.ArgumentParser()
p.add_argument('--native-dir',type=Path)
args=p.parse_args()
r=Path(__file__).resolve().parent
sha=lambda b:sha256(b).hexdigest()
proof=json.loads((r/'FULL-WEBP-PROOF.json').read_bytes())
seed=(r/proof['source_render_manifest']).read_bytes()
assert sha(seed)==proof['source_render_manifest_sha256']
expected=json.loads(seed)['previews']
assert len(expected)==len(proof['files'])==10
assert {x['source_path'] for x in proof['files']}==set(expected)
for k,v in proof['invariants'].items():
    assert sha((r/k).read_bytes())==v,k
for v in proof['files']:
    f=v['file']
    b=(r/f).read_bytes()
    assert len(b)==v['webp_bytes'] and sha(b)==v['webp_sha256'],f
    assert b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L',f
    image=Image.open(BytesIO(b))
    assert image.format=='WEBP' and list(image.size)==proof['dimensions'],f
    assert not any(k in image.info for k in ('exif','icc_profile','xmp')),f
    assert sha(image.convert('RGBA').tobytes())==v['rgba_sha256'],f
    assert expected[v['source_path']]==v['source_sha256'],f
    if args.native_dir is not None:
        fresh=(args.native_dir/v['source_path']).read_bytes()
        assert len(fresh)==v['source_bytes'] and sha(fresh)==v['source_sha256'],f
        assert sha(Image.open(BytesIO(fresh)).convert('RGBA').tobytes())==v['rgba_sha256'],f
print('PASS: ten strict full-size lossless WebP views', 'and native rerenders' if args.native_dir else '')
