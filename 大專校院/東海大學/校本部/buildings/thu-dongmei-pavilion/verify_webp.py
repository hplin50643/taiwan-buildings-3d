#!/usr/bin/env python3
"""Check five full WebPs and their original historically signed native PNG identities, offline."""
import argparse, hashlib, json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
VIEWS = ('front', 'rear', 'elevation', 'top', 'left_oblique')

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(data): return hashlib.sha256(data).hexdigest()

def load(path): return json.loads(path.read_text(encoding='utf-8'))

def verify(root=ROOT, rendered=None):
    proof = load(root/'display/lossless-proof.json')
    rows = proof['views']
    require(set(rows) == set(VIEWS), 'Five named views required')
    fixed = ('qa/render-manifest.json','qa/render-reopen-validation.json',
             'qa/isolated-rebuild.json','qa/source-visual-review.json','display/preview-proof.json')
    require(set(proof['historical_receipts']) == set(fixed),'Historical receipt inventory changed')
    for key in fixed:
        require(digest((root/key).read_bytes()) == proof['historical_receipts'][key], key)
    manifest = {x['path']: x for x in load(root/fixed[0])['files']}
    expected_paths = {f'previews/{key}.png' for key in VIEWS}
    require(set(manifest)==expected_paths, 'Original PNG manifest view list changed')
    rebuild = load(root/fixed[2])['files_identical']
    review = load(root/fixed[3]); require(review['status'].startswith('PASS'),'Original source review was not PASS')
    for name in VIEWS:
        row = rows[name]; png = f'previews/{name}.png'; webp = f'previews/{name}.webp'
        require(row['source']==png and row['current']==webp and row['dimensions']==[1200,1200], name)
        native = manifest[png]
        require(row['source_sha256']==native['sha256']==rebuild[png]==review['artifacts'][png]['sha256'] and row['source_bytes']==native['bytes'], f'{name} historical binding')
        data = (root/webp).read_bytes()
        require(data[12:16]==b'VP8L' and len(data)==row['bytes'] and digest(data)==row['sha256'], f'{name} full lossless WebP bytes')
        with Image.open(root/webp) as image:
            require(image.format=='WEBP' and list(image.size)==row['dimensions'] and digest(image.convert('RGBA').tobytes())==row['rgba_sha256'], f'{name} full lossless WebP RGBA')
        if name != 'front':
            thumb = f'display/{name}-640.webp'
            require(row['thumb'] == thumb, name)
            tagged = (root/thumb).read_bytes()
            with Image.open(root/thumb) as small:
                require(len(tagged)==row['thumb_bytes'] and digest(tagged)==row['thumb_sha256'] and small.format=='WEBP' and small.size==(640,640), f'{name} display thumbnail')
        if rendered is not None:
            image_path = rendered/png
            png_bytes = image_path.read_bytes()
            require(len(png_bytes)==row['source_bytes'] and digest(png_bytes)==row['source_sha256'], f'{name} independently regenerated PNG bytes')
            with Image.open(image_path) as image:
                require(image.format=='PNG' and list(image.size)==row['dimensions'] and digest(image.convert('RGBA').tobytes())==row['rgba_sha256'], f'{name} independently regenerated PNG/WebP RGBA')
    require(not list((root/'previews').glob('*.png')), 'Original historical PNGs must not appear in current previews')
    require({x.name for x in (root/'previews').glob('*.webp')}=={f'{k}.webp' for k in VIEWS}, 'Unexpected current full preview')
    require(load(root/fixed[1])['front_sha256']==rows['front']['source_sha256'], 'Historical reopened Blend receipt')
    legacy = load(root/fixed[4])
    require(legacy['source_sha256']==rows['front']['source_sha256'] and legacy['source_rgba_sha256']==rows['front']['rgba_sha256'] and legacy['thumbnail_sha256']==rows['front']['thumb_sha256'] and legacy['thumbnail_bytes']==rows['front']['thumb_bytes'], 'Existing institutional cover receipt')
    if rendered is not None:
        require({f'previews/{x.name}' for x in (rendered/'previews').glob('*.png')}==expected_paths, 'Unexpected regenerated preview set')
    return rows

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rendered', type=Path, help='Check original author outputs regenerated offline in a different directory')
    args=parser.parse_args()
    verify(rendered=args.rendered)
    print('Five current VP8L WebPs and bound original SHA-256/RGBA verified.' +
          (' All five regenerated native PNG files are byte-identical to historic receipts.' if args.rendered else ''))
