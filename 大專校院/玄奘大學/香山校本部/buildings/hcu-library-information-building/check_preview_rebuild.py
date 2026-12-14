"""Re-render all five locked actual-STL views in isolation and validate current WebPs."""
from pathlib import Path
import argparse, hashlib, json, shutil, subprocess, tempfile
from PIL import Image, features

R=Path(__file__).resolve().parent
VIEWS=('front','rear','left','right','top')
PROOF='previews/display-webp/full-size-proof.json'
def require(ok,why):
    if not ok:raise ValueError(why)
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def decode(f,fmt):
    with Image.open(f) as im:
        require(im.format==fmt and im.n_frames==1,f'Wrong image format or frame count: {f}')
        return list(im.size),hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()
def locked(root=R):
    q=json.loads((root/PROOF).read_text())
    require(set(q['views'])==set(VIEWS) and len(q['views'])==5,'Five unique named views required')
    require(q['dimensions']==[1200,900],'Incorrect locked dimensions')
    for name,rel in [('stl_sha256','model.stl'),('renderer_sha256','render_preview.py'),('scene_sha256','scene.blend')]:
        require(q[name]==sha(root/rel),f'Changed model/renderer lock: {rel}')
    old=json.loads((root/'preview-rebuild-check.json').read_text())
    require(old['passed'] is True,'Historical preview report failed')
    mapping={v['file']:v for v in old['images']}
    require(len(old['images'])==5 and len(mapping)==5,'Historical five-view report missing')
    current_source=json.loads((root/'NO-TEXT-QA.json').read_text())
    require(current_source['status']=='PASS' and current_source['original_stl_geometry_exact'] and current_source['stamp_disabled'] and current_source['no_visible_font_objects'],'No-text current release QA missing')
    require(set(current_source['images_sha256'])=={f'previews/{n}.png' for n in VIEWS},'No-text current release view set differs')
    for n in VIEWS:
        r=q['views'][n]
        prev=f'previews/{n}.png'; web=f'previews/{n}.webp'
        require(r['archive_png']==prev and r['webp']==web, n)
        require(mapping[prev]['sha256']==mapping[prev]['rebuild_sha256'],f'Historic pre-no-text report no longer self-consistent: {n}')
        require(current_source['images_sha256'][prev]==r['archive_png_sha256'],f'Current no-text PNG release binding: {n}')
    return q
def verify_current(root=R):
    q=locked(root)
    names={f.name for f in (root/'previews').glob('*.webp')}
    require(names=={f'{n}.webp' for n in VIEWS} and not list((root/'previews').glob('*.png')),'Incorrect set of current full previews')
    for n in VIEWS:
        r=q['views'][n]; p=root/r['webp']; size,rgba=decode(p,'WEBP')
        require(size==q['dimensions'] and rgba==r['rgba_sha256'],f'Current WebP RGBA mismatch: {n}')
        require(sha(p)==r['webp_sha256'] and p.stat().st_size==r['webp_bytes'],f'Current WebP encoded bytes mismatch: {n}')
    return q
def verify_rebuild(tmp,root=R):
    q=verify_current(root)
    require(sha(tmp/'model.stl')==q['stl_sha256'] and sha(tmp/'render_preview.py')==q['renderer_sha256'],'Unapproved rebuild inputs')
    have={f.name for f in (tmp/'previews').glob('*.png')}
    require(have=={f'{n}.png' for n in VIEWS},'Exactly five native rebuilt PNGs required')
    require(Image.__version__=='13.0.0' and features.version('webp')=='1.6.0','Exact WebP reproduction requires Pillow 13.0.0/libwebp 1.6.0')
    result=[]
    for n in VIEWS:
        r=q['views'][n]; f=tmp/r['archive_png']
        dim,digest=decode(f,'PNG')
        require(dim==q['dimensions'] and digest==r['rgba_sha256'],f'Native rebuilt RGBA mismatch: {n}')
        require(sha(f)==r['archive_png_sha256'] and f.stat().st_size==r['archive_png_bytes'],f'Native rebuilt PNG file bytes mismatch: {n}')
        with tempfile.TemporaryFile() as buf, Image.open(f) as im:
            im.convert('RGBA').save(buf,format='WEBP',lossless=True,quality=75,method=4,exact=True)
            width=buf.tell();buf.seek(0);c=buf.read()
        require(hashlib.sha256(c).hexdigest()==r['webp_sha256'] and width==r['webp_bytes'],f'Native regenerated WebP bytes mismatch: {n}')
        result.append({'view':n,'dimensions':dim,'archive_png_sha256':sha(f),'rgba_sha256':digest,'current_webp_sha256':r['webp_sha256']})
    return {'passed':True,'checks':{'all_five_native_png_byte_locks':True,'all_five_native_rgba_locks':True,'all_five_lossless_webp_byte_locks':True,'renderer_and_stl_exact':True},'views':result}
def run(blender,threads,output):
    with tempfile.TemporaryDirectory(prefix='hcu-preview-rebuild-') as td:
        t=Path(td)
        for n in ['model.stl','render_preview.py']:shutil.copyfile(R/n,t/n)
        subprocess.run([blender,'-b','-t',str(threads),'--python-exit-code','19','--python',str(t/'render_preview.py')],cwd=t,check=True,capture_output=True)
        q=verify_rebuild(t,R)
    output.write_text(json.dumps(q,ensure_ascii=False,indent=2)+'\n')
    print('PASS five isolated stock PNG file hashes, raw RGBA hashes and current full-size WebP file hashes')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--blender',default='blender')
    p.add_argument('--threads',type=int,default=2)
    p.add_argument('--output',type=Path,default=R/'full-size-rebuild-check.json')
    arg=p.parse_args()
    run(arg.blender,arg.threads,arg.output)
