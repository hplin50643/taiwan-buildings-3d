"""Validate separate current package/gallery SHA lists and historical evidence bindings."""
import json,re,sys,zipfile
from pathlib import Path, PurePosixPath
sys.dont_write_bytecode=True
from export_display_webp import records, sha, verify_full, VIEWS
A=Path(__file__).resolve().parent
G=A/'previews/display-webp'
def require(ok,context):
    if not ok:raise ValueError(context)
def load(name):return json.loads((A/name).read_text())
def current(name):
    f=A/name
    return {'bytes':f.stat().st_size,'sha256':sha(f)}
def ledger(root):
    rows={}
    for line in (root/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1)
        p=PurePosixPath(n)
        require(re.fullmatch('[0-9a-f]{64}',h) and n not in rows and
                not p.is_absolute() and '..' not in p.parts and p.as_posix()==n,
                f'Invalid checksum row: {line}')
        rows[n]=h
    return rows
def sha_scope(root,scope,excluded):
    m=ledger(root)
    actual={f.relative_to(root).as_posix() for f in root.rglob('*')
            if f.is_file() and not any(x in f.relative_to(root).parts for x in ('__pycache__',))}
    actual={n for n in actual if not (excluded and n.startswith(excluded))}
    require(actual==set(m)|{'SHA256SUMS'},f'Checksum coverage differs: {actual ^ (set(m)|{"SHA256SUMS"})}')
    for n,h in m.items():
        candidate=root/n
        require(not candidate.is_symlink() and candidate.resolve().is_relative_to(root),n)
        require(sha(candidate)==h,f'Checksum differs: {scope}/{n}')
    return set(m)
def check():
    outer=sha_scope(A,'package','previews/display-webp/')
    nested=sha_scope(G,'gallery',None)
    require(len(nested)==7,'Gallery scope differs')
    v=records(A)
    verify_full(A)
    require(set(v)=={p.stem for p in (A/'previews').glob('*.webp')} and
            not list((A/'previews').glob('*.png')),'Wrong set of current full previews')
    hists={}
    for n,r in v.items():
        require(r['archive_png']==f'previews/{n}.png' and tuple(r['dimensions'])==(1200,1200),n)
        require(f'previews/{n}.webp' in outer,n)
        hists[r['archive_png']]={'bytes':r['archive_png_bytes'],'sha256':r['archive_png_sha256']}
    def original(n):return hists[n] if n in hists else current(n)
    freeze=load('qa/frozen-core-hashes.json')['files']
    for n in ('independent-model-review','reviewer-independent-checks'):
        got={r['path']:{'bytes':r['bytes'],'sha256':r['sha256']} for r in load('qa/'+n+'.json')['artifacts']}
        require(got==freeze,n)
    require(all(original(n)==r for n,r in freeze.items()),'Frozen core differs')
    iso=load('qa/isolated-rebuild.json')
    for n,h in (iso['files_identical']|iso['delivered_generators_sha256']).items():
        require(original(n)['sha256']==h,f'Historical isolated-build identity differs: {n}')
    for r in load('qa/render-manifest.json')['files']:
        require(original(r['path'])=={'bytes':r['bytes'],'sha256':r['sha256']},r['path'])
    require(load('qa/render-reopen-validation.json')['front_sha256']==v['front']['archive_png_sha256'],'Saved render evidence differs')
    require(load('qa/scene-validation.json')['scene_sha256']==sha(A/'scene.blend'),'Scene differs')
    final=load('qa/final-validation.json')
    require(final['stl_sha256']==sha(A/'model.stl'),'Original STL differs')
    require(all(sha(A/n)==h for n,h in final['reports_sha256'].items()),'Historic reports differ')
    with zipfile.ZipFile(A/'model.3mf') as z:require(z.testzip() is None,'3MF archive integrity failed')
    print(f'{len(outer)} package + {len(nested)} gallery ledger rows, 5 lossless full-size WebP and original QA bindings verified.')
if __name__=='__main__':check()
