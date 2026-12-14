#!/usr/bin/env python3
"""Verify the nine currently delivered full-size WebPs against a verified clean rebuild."""
import argparse, hashlib, io, json, re, zipfile
from pathlib import Path
from PIL import Image
VIEWS = {'front','rear','left','right','oblique','rear-oblique','top','underside','low-front'}
def sha(b): return hashlib.sha256(b).hexdigest()
def filehash(path): return sha(path.read_bytes())
def verify(root, fresh=None, archive=None):
    current = json.loads((root/'MANIFEST.json').read_text())
    files = {x['path']: x for x in current['files']}
    assert len(files) == len(current['files']) == current['payload_file_count']
    assert set(files) == {x.relative_to(root).as_posix() for x in root.rglob('*') if x.is_file() and x.relative_to(root).as_posix() not in {'MANIFEST.json', 'SHA256SUMS'}}
    sums = {line.split('  ',1)[1]:line.split('  ',1)[0] for line in (root/'SHA256SUMS').read_text().splitlines()}
    assert set(sums) == set(files)|{'MANIFEST.json'}
    assert sums['MANIFEST.json']==filehash(root/'MANIFEST.json')
    total = 0
    for name, r in files.items():
        data = (root/name).read_bytes()
        assert len(data)==r['bytes'] and sha(data)==r['sha256']==sums[name],name
        total += len(data)
    assert total==current['payload_bytes']
    proof = json.loads((root/'qa/current-webp.json').read_text())
    assert set(proof['views'])==VIEWS
    assert {x.stem for x in (root/'previews').glob('*.webp')}==VIEWS
    assert not list(root.rglob('*.png'))
    cover='docs/display/catalog/571720da49fe12f7a06c7751-640.webp'
    assert proof['display_encoding']['shared_front_asset']==cover
    assert {x.name for x in (root/'previews/display').glob('*.webp')}=={f'{v}-640.webp' for v in VIEWS-{'front'}}
    for view, r in proof['views'].items():
        assert r['old_path']==f'previews/{view}.png' and r['current_path']==f'previews/{view}.webp'
        data=(root/r['current_path']).read_bytes()
        assert data[:4]==b'RIFF' and data[8:16]==b'WEBPVP8L' and int.from_bytes(data[4:8],'little')+8==len(data)
        assert sha(data)==r['current_webp_sha256'] and len(data)==r['current_webp_bytes']
        with Image.open(io.BytesIO(data)) as image:
            assert image.size==(1200,900) and image.format=='WEBP'
            assert not {'icc_profile','exif','xmp'}.intersection(image.info)
            image_rgba=image.convert('RGBA')
            assert image_rgba.getchannel('A').getextrema()==(255,255),view
            pix=image_rgba.tobytes()
            image.thumbnail((640,640),Image.Resampling.LANCZOS)
            buf=io.BytesIO();image.save(buf,format='WEBP',quality=92,method=6)
            encoded=buf.getvalue()
        expected_display='../../../../../'+cover if view=='front' else f'previews/display/{view}-640.webp'
        assert r['display_path']==expected_display
        display=(root/expected_display).read_bytes()
        assert display==encoded and sha(display)==r['display_webp_sha256'] and len(display)==r['display_webp_bytes']
        with Image.open(io.BytesIO(display)) as image:
            assert image.size==(640,480) and image.format=='WEBP'
            assert image.convert('RGBA').getchannel('A').getextrema()==(255,255) and not {'icc_profile','exif','xmp'}.intersection(image.info)
        assert sha(pix)==r['decoded_rgba_sha256'],view
        for prior in (archive, fresh):
            if prior is not None:
                png=prior/r['old_path']
                assert png.stat().st_size==r['old_png_bytes'] and filehash(png)==r['old_png_sha256'],view
                with Image.open(png) as image:
                    assert image.size==(1200,900) and image.convert('RGBA').tobytes()==pix,view
    readme=(root/'README.md').read_text()
    refs=re.findall(r'\[!\[[^\]]*\]\(([^)]+)\)\]\((previews/[^)]+\.webp\?raw=true)\)',readme)
    assert set(refs)=={(r['display_path'],r['current_path']+'?raw=true') for r in proof['views'].values()} and len(refs)==9
    assert not re.search(r'!\[[^\]]*\]\([^)]*\.png\)',readme)
    for path in root.rglob('*'):
        if not path.is_file():continue
        assert path.suffix.lower() not in {'.jpg','.jpeg','.pdf','.log'}
    with zipfile.ZipFile(root/'usc-b-international.3mf') as z:
        assert not any(p.lower().endswith(('.png','.jpeg','.jpg','.webp')) for p in z.namelist())
    if fresh is not None:
        assert {x.stem for x in (fresh/'previews').glob('*.png')}==VIEWS
        assert filehash(fresh/'model.stl')==filehash(root/'model.stl')
        import numpy as np
        with np.load(fresh/'mesh-data.npz') as a, np.load(root/'mesh-data.npz') as b:
            assert set(a)==set(b) and all(np.array_equal(a[k],b[k]) for k in a)
        for name in ('geometry-validation.json','3mf-validation.json','blend-validation.json','path-buffer-audit.json'):
            assert json.loads((fresh/'qa'/name).read_text())
    if archive is not None:
        pinned=proof['archived_ledgers']
        assert all(filehash(archive/k)==v for k,v in pinned.items())
        historical=json.loads((archive/'MANIFEST.json').read_text())
        oldfiles={r['path']:r for r in historical['files']}
        assert len(oldfiles)==len(historical['files'])==historical['payload_file_count']
        assert sum(r['bytes'] for r in oldfiles.values())==historical['payload_bytes']
        old_renders={r['old_path'] for r in proof['views'].values()}
        new_renders={r['current_path'] for r in proof['views'].values()}
        thumbnails={r['display_path'] for v,r in proof['views'].items() if v!='front'}
        assert set(files)==(set(oldfiles)-old_renders)|new_renders|thumbnails|{'source/verify_current_webp.py','qa/current-webp.json'}
        for name in set(oldfiles)-old_renders-{'README.md'}:
            assert files[name]==oldfiles[name],name
        for r in historical['files']:
            data=(archive/r['path']).read_bytes()
            assert sha(data)==r['sha256'] and len(data)==r['bytes']
        for line in (archive/'SHA256SUMS').read_text().splitlines():
            digest,name=line.split('  ',1);assert filehash(archive/name)==digest
    print(f'current payload {len(files)} entries verified; 9/9 full-size lossless WebP and exact 640px derivative; archive={archive is not None}; clean rebuild={fresh is not None}')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--fresh',type=Path,required=True,help='Output of unchanged source/rebuild.py with all 9 PNGs')
    p.add_argument('--archive',type=Path,help='Optional clean exported prior package at commit pinned in qa/current-webp.json')
    a=p.parse_args()
    verify(a.root,a.fresh,a.archive)
