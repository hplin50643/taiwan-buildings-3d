"""Offline identity check of the v17 package, original freeze and two readme thumbnails."""
from pathlib import Path
import hashlib
import json
from io import BytesIO
from zipfile import ZipFile
from PIL import Image

if not __debug__:
    raise SystemExit("Run this exact verifier without Python optimization.")

D=Path(__file__).resolve().parent
REPO=D.parents[3]
def sha(b):return hashlib.sha256(b).hexdigest()
def json_bytes(v):return (json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode()
def digest(p):return sha(p.read_bytes())
def allowed(root, rel):
    p=(root/rel).resolve()
    assert p.is_relative_to(root) and p.is_file(),rel
    return p

ledger={}
for row in (D/'SHA256SUMS').read_text().splitlines():
    check,path=row.split('  ',1)
    assert path not in ledger and digest(allowed(D,path))==check,path
    ledger[path]=check
assert set(ledger)=={'verify.py','render-identity.json','approved-readme.zip','rear-640.webp'}
data=json.loads((D/'render-identity.json').read_bytes())
assert data['approved_historical_commit']=='6e2ee5f2ca87e2f32a24695090b420da8986acb8'
M=REPO/data['model_root']
assert digest(M/'README.md')==data['current_canonical_readme_sha256']
raw=(M/'PACKAGE-SHA256.json').read_bytes()
j=json.loads(raw)
assert raw==json_bytes(j)
assert j['version']=='v17' and j['slug']=='bwbc-zongde-administration-library-2024'
assert j['original_numerical_strict_passed'] is False and j['original_flag_count']==12 and j['physical_print_tested'] is False and j['bounded_verification_passed'] is True
with ZipFile(D/'approved-readme.zip') as z:
    assert z.namelist()==['README.md']
    archived_readme=z.read('README.md')
assert sha(archived_readme)==data['approved_original_readme_sha256']
assert len(archived_readme)==data['approved_original_readme_bytes']
current=j['files']; seen=set(); original_row=None
for row in current:
    p=row['path']
    assert p not in seen
    x=allowed(M,p)
    assert x.stat().st_size==row['bytes'] and digest(x)==row['sha256'],p
    seen.add(p)
    if p=='README.md':original_row=dict(row)
assert original_row and len(seen)==j['file_count_excluding_manifest']==122
assert seen=={p.relative_to(M).as_posix() for p in M.rglob('*') if p.is_file() and p.name!='PACKAGE-SHA256.json'}
assert sum(r['bytes'] for r in current)==j['total_bytes_excluding_manifest']
for b in j['artifact_bindings'].values():
    assert digest(allowed(M,b['path']))==b['sha256']
frozen=json.loads(raw)
for r in frozen['files']:
    if r['path']=='README.md':r.update(bytes=len(archived_readme),sha256=sha(archived_readme))
frozen['total_bytes_excluding_manifest']=data['approved_historical_manifest_total_bytes']
assert sha(json_bytes(frozen))==data['approved_original_manifest_sha256']
signed=json.loads((M/'previews/v17/render-manifest.json').read_text())
assert len(signed['views'])==11 and signed['stl_sha256']==data['model_stl_sha256']
assert digest(M/'models/v17/scene.blend')==data['saved_scene_sha256']
assert set(data['views'])=={'front','rear'}
for name,v in data['views'].items():
    p=f'previews/v17/{name}.png'; original=allowed(M,p)
    assert p in seen and v['png_path']==p and digest(original)==v['png_sha256']==signed['views'][name]['sha256']
    with Image.open(original) as im:
        assert im.size==(1000,780)
        assert sha(im.convert('RGBA').tobytes())==v['approved_rgba_sha256']==signed['views'][name]['decoded_rgba_sha256']
        im=im.convert('RGBA');im.thumbnail((640,640),Image.Resampling.LANCZOS)
        out=BytesIO();im.save(out,'WEBP',quality=92,method=6,exact=True)
    thumb=allowed(REPO,v['webp_path'])
    assert digest(thumb)==v['webp_sha256'] and thumb.stat().st_size==v['webp_bytes']
    # Codec output can vary with libwebp versions; decoded pixels can be compared
    # without requiring the exact same stored encoding on other supported builds.
    with Image.open(thumb) as i,Image.open(out) as fresh:
        assert i.size==fresh.size==(640,499)
        assert sha(i.convert('RGBA').tobytes())==v['webp_decoded_rgba_sha256']
        assert i.convert('RGBA').tobytes()==fresh.convert('RGBA').tobytes()
print('PASS: 122 current package rows, restored exact approved freeze, fixed STL/Blend, and front/rear derivatives.')
