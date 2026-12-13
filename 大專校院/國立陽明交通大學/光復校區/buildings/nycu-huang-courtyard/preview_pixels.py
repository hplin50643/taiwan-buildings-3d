"""Verify five active lossless WebPs and their original native render bindings."""
import argparse, hashlib, json, os, shutil, subprocess, tempfile
from pathlib import Path
from PIL import Image
A=Path(__file__).resolve().parent
VIEWS=('front','rear','elevation','top','left_oblique')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def rgba(path,fmt):
    with Image.open(path) as image:
        assert image.format==fmt and getattr(image,'n_frames',1)==1
        return list(image.size),hashlib.sha256(image.convert('RGBA').tobytes()).hexdigest()
def read(path):return json.loads(path.read_text())
def proof():return read(A/'qa/preview-webp.json')
def compare(path,view):
    entry=proof()['views'][view]
    assert rgba(path,'PNG')==(entry['dimensions'],entry['rgba_sha256']),view
def validate(native=None):
    p=proof(); assert set(p['views'])==set(VIEWS)
    assert all(sha(A/n)==v for n,v in p['locked_sources_sha256'].items())
    manifest=read(A/'qa/render-manifest.json')
    entries={r['path']:r for r in manifest['files']}
    assert set(entries)=={f'previews/{v}.png' for v in VIEWS}
    assert len(manifest['files'])==len(entries)
    if native is not None:
        generated=read(native/'qa/render-manifest.json')
        assert generated.keys()==manifest.keys()
        assert all(generated[k]==manifest[k] for k in manifest if k!='files')
        actual={r['path']:r for r in generated['files']}
        assert set(actual)==set(entries)
    for k,v in p['views'].items():
        key=f'previews/{k}.png'
        r=entries[key]; w=A/'previews'/f'{k}.webp'; b=w.read_bytes()
        assert v['archive_png_sha256']==r['sha256'] and v['old_png_bytes']==r['bytes']
        assert v['dimensions']==manifest['resolution'] and len(b)==v['webp_bytes']
        assert b[12:16]==b'VP8L' and sha(w)==v['webp_sha256']
        assert rgba(w,'WEBP')==(v['dimensions'],v['rgba_sha256'])
        if native is not None:
            fresh=actual[key]; f=native/key
            assert sha(f)==fresh['sha256']==r['sha256'] and f.stat().st_size==fresh['bytes']==r['bytes']
            assert all(fresh[x]==r[x] for x in ('camera','target','ortho_scale','all_vertices_in_frame'))
            compare(f,k)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with validation assertions enabled.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rebuild',action='store_true')
    parser.add_argument('--blender',default='blender')
    parser.add_argument('--reopened',type=Path,help='Verify a temporary PNG from the original saved scene.')
    args=parser.parse_args()
    validate()
    if args.reopened: compare(args.reopened,'front')
    if args.rebuild:
        with tempfile.TemporaryDirectory(prefix='huang-courtyard-views-') as t:
            dest=Path(t)
            for d in ('previews','qa'):(dest/d).mkdir()
            for name in ('model.stl','model.3mf','mesh.json','palette.json','render_model.py'):
                shutil.copy2(A/name,dest/name)
            subprocess.run([args.blender,'-b','-t','4','--python-exit-code','1','--python',str(dest/'render_model.py')],check=True,env=os.environ|{'BLENDER_USER_CONFIG':str(dest/'blender-user')})
            validate(dest)
    print('PASS: five active lossless WebP hashes, dimensions and RGBA; historical render bindings preserved.')


