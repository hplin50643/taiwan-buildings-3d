"""Check current full-size WebP bytes, exact RGBA and immutable render metadata."""
import argparse, hashlib, json, shutil, subprocess, tempfile
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path): return json.loads(path.read_text())
def pixels(path, expected_format):
    with Image.open(path) as img:
        assert img.format == expected_format and getattr(img, 'n_frames', 1) == 1, path
        return list(img.size), hashlib.sha256(img.convert('RGBA').tobytes()).hexdigest()

def check(native=None):
    manifest=read(root/'render-manifest.json')
    proof=read(root/'display/lossless-proof.json')
    assert sha(root/'render-manifest.json') == proof['render_manifest_sha256']
    geometry=sha(root/'mesh-data.npz')
    renderer=sha(root/'render_model.py')
    views={v['name']:v for v in manifest['views']}
    assert len(views)==len(manifest['views'])==len(proof['views'])==6
    assert views.keys()==proof['views'].keys()
    for name,v in views.items():
        item=proof['views'][name]
        source_binding=root/'previews'/f'{name}.render.json'
        b=read(source_binding)
        webp=root/'previews'/f'{name}.webp'
        assert webp.read_bytes()[12:16]==b'VP8L', name
        assert sha(webp)==item['webp_sha256'] and webp.stat().st_size==item['webp_bytes'], name
        assert sha(source_binding)==item['original_binding_sha256'], name
        assert item['original_png_sha256']==b['png_sha256'], name
        assert pixels(webp,'WEBP')==(b['resolution'],item['decoded_rgba_sha256']), name
        assert item['dimensions']==b['resolution'], name
        assert name==b['view'] and geometry==b['mesh_sha256'] and renderer==b['renderer_script_sha256'], name
        assert all(v[k]==b[k] for k in ('camera','target','ortho_scale')), name
        if native is not None:
            fresh_png=native/'previews'/f'{name}.png'
            fresh=read(native/'previews'/f'{name}.render.json')
            assert sha(fresh_png)==fresh['png_sha256'], name
            assert all(fresh[k]==b[k] for k in ('view','mesh_sha256','renderer_script_sha256','camera','target','ortho_scale','resolution')), name
            assert pixels(fresh_png,'PNG')==pixels(webp,'WEBP'), name
    if native is not None:
        assert read(native/'render-manifest.json')==manifest

if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without Python optimization so validation checks are enabled')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--rebuild',action='store_true',help='Rebuild all six native views in a temporary directory, then compare exact pixels.')
    p.add_argument('--blender',default='blender')
    a=p.parse_args()
    check()
    if a.rebuild:
        with tempfile.TemporaryDirectory(prefix='zhenwu-previews-') as d:
            dest=Path(d)
            for n in ('mesh-data.npz','editable-parts.json','construction-parts.json'):
                shutil.copy2(root/n,dest/n)
            subprocess.run([a.blender,'-b','-t','4','--python-exit-code','1','--python',str(root/'render_model.py'),'--','--out',str(dest)],check=True)
            check(dest)
    print('PASS: six lossless previews and six historical render bindings'+('; exact fresh Blender RGBA' if a.rebuild else ''))
