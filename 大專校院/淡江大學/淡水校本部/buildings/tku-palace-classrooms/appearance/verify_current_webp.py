"""Verify the current display and, optionally, separately rebuilt original PNG bytes."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image

A=Path(__file__).resolve().parent
DIGEST=lambda b:hashlib.sha256(b).hexdigest()
def verify_manifest(base, name, allowed):
    seen={}
    for line in (base/name).read_text().splitlines():
        exp,rel=line.split('  ',1)
        p=(base/rel).resolve()
        assert p.is_relative_to(base) and rel not in seen
        assert DIGEST(p.read_bytes())==exp,rel
        seen[rel]=exp
    assert allowed.issubset(seen)
    return seen

def verify(fresh, require_retired):
    app=verify_manifest(A,'SHA256SUMS',{'display/render-identity.json','verify_current_webp.py','README.md'})
    root=verify_manifest(A.parent,'SHA256SUMS.txt',{'README.md','model.stl'})
    data=json.loads((A/'display/render-identity.json').read_bytes())
    assert DIGEST((A/'scene.blend').read_bytes())==data['appearance_scene_sha256']
    assert DIGEST((A/'tku-appearance.3mf').read_bytes())==data['color_3mf_sha256']
    assert DIGEST((A/'rebuild-source.zip').read_bytes())==data['source_zip_sha256']
    q=json.loads((A/'qa/render-manifest.json').read_text())
    assert q['blender']=='4.3.2' and q['resolution']==[1200,1200]
    records={x['path']:x for x in q['files']}
    assert set(data['views'])=={'front','rear','elevation','top'}
    for label,v in data['views'].items():
        original=v['archived_png']
        origpath=original['path']
        assert origpath=='previews/'+label+'.png' and origpath not in app
        assert records[origpath]['sha256']==original['sha256'] and records[origpath]['bytes']==original['bytes']
        if require_retired:assert not (A/origpath).exists()
        lossless=v['lossless_webp']
        lp=A/lossless['path']
        assert app[lossless['path']]==lossless['sha256'] and lp.stat().st_size==lossless['bytes']
        with Image.open(lp) as im:
            assert im.format=='WEBP' and im.size==(1200,1200)
            raw=im.convert('RGBA').tobytes()
        assert DIGEST(raw)==v['rgba_sha256']
        thumb=v['readme_thumbnail']
        tp=(A/thumb['path']).resolve()
        assert tp.is_relative_to(A.parents[2]) and DIGEST(tp.read_bytes())==thumb['sha256']
        assert tp.stat().st_size==thumb['bytes']
        with Image.open(tp) as im:assert im.format=='WEBP' and im.size==(640,640)
        if fresh:
            p=fresh/(label+'.png')
            assert DIGEST(p.read_bytes())==original['sha256'],p
            with Image.open(p) as im:assert im.convert('RGBA').tobytes()==raw
    print(f'PASS: {len(root)} model checksum rows, {len(app)} appearance checksum rows, four full WebP RGBA and thumbnail checks; exact external fresh renders: {bool(fresh)}')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--fresh',type=Path,help='Unmodified output previews directory from an independent extraction of rebuild-source.zip')
    ap.add_argument('--require-retired',action='store_true',help='Verify no obsolete appearance preview PNG remains in the current package')
    a=ap.parse_args()
    verify(a.fresh,a.require_retired)
