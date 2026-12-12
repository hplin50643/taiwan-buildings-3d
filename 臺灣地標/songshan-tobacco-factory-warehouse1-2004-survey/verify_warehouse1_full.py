#!/usr/bin/env python3
"""Validate signed Warehouse 1 delivery locally. Native work writes only isolated scratch."""
from pathlib import Path
import argparse, importlib.metadata, hashlib, io, json, re, shutil, struct, subprocess, sys, tempfile, zlib
from PIL import Image

P='songshan-tobacco-factory-warehouse1-2004-survey'
PIN='f8e1dbe99efe279d405be5fe603adc1468d409ff'
NAMES=['east_elevation','front','north_detail','north_elevation','rear','south_detail','south_elevation','top','west_elevation']
SRC=['build_model.py','validate_model.py','render_model.py','normalize_previews.py','verify_scene.py','requirements.txt','review/check_model.py']
GEO=['model.stl','model.3mf','mesh-data.npz','construction-parts.json','editable-parts.json','build-summary.json']
LOCKS=[*SRC,*GEO,'scene.blend','render-manifest.json','REBUILD-QA.json','BLEND-QA.json','QA.json','SOURCES.md','sources.json','review/model-independent-check.json','review/source-summary.json','review/visual-review.json']
def sha(b): return hashlib.sha256(b).hexdigest()
def j(p): return json.loads(p.read_bytes())
def rgba(b,form):
    with Image.open(io.BytesIO(b)) as x:
        assert x.format==form and getattr(x,'n_frames',1)==1 and x.getexif().get(274,1)==1
        assert not any(k in x.info for k in ('icc_profile','xmp','exif'))
        return list(x.size),sha(x.convert('RGBA').tobytes())
def png_guard(b):
    assert b[:8]==b'\x89PNG\r\n\x1a\n'
    i=8; done=False
    while i<len(b):
        n=struct.unpack_from('>I',b,i)[0];typ=b[i+4:i+8]
        assert i+12+n<=len(b) and zlib.crc32(b[i+4:i+8+n])==struct.unpack_from('>I',b,i+8+n)[0]
        assert typ not in (b'tEXt',b'zTXt',b'iTXt',b'eXIf',b'tIME')
        i+=12+n
        if typ==b'IEND':done=True;break
    assert done and i==len(b)
def exact_png(f,r):
    b=f.read_bytes();png_guard(b)
    assert len(b)==r['png_bytes'] and sha(b)==r['png_sha256'] and rgba(b,'PNG')==(r['dimensions'],r['rgba_sha256']),str(f)
def exact_webp(f,r):
    b=f.read_bytes()
    assert len(b)>=26 and b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and b[20]==0x2f
    n=struct.unpack_from('<I',b,16)[0]
    assert len(b)==struct.unpack_from('<I',b,4)[0]+8==20+n+(n&1)
    assert not(n&1) or b[-1:]==b'\0'
    assert len(b)==r['webp_bytes'] and sha(b)==r['webp_sha256'] and rgba(b,'WEBP')==(r['dimensions'],r['rgba_sha256']),str(f)
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent);p.add_argument('--blender',default='blender');p.add_argument('--scratch-parent',type=Path);p.add_argument('--report',type=Path);p.add_argument('--static-only',action='store_true');a=p.parse_args()
    R=a.out.resolve()
    if a.report:
        path=a.report.resolve();assert not path.is_relative_to(R),'Report must stay outside artifact'
    meta=j(R/'display/lossless-proof.json')
    assert meta['schema']=='songshan-warehouse1-full-webp-v1' and meta['original_full_previews_commit']==PIN
    assert set(meta['preserved_sha256'])==set(LOCKS)
    for n,digest in meta['preserved_sha256'].items():
        assert re.fullmatch('[0-9a-f]{64}',digest) and sha((R/n).read_bytes())==digest,n
    q=j(R/'REBUILD-QA.json');render=j(R/'render-manifest.json')
    assert q['fresh_renderer_with_normalization'] and q['scene_reopen_pass']
    assert set(q['geometry_exact'])==set(GEO)-{'build-summary.json'} and all(q['geometry_exact'].values())
    assert all(q['preview_files_exact'].values()) and all(q['preview_pixels_exact'].values())
    assert set(v['name'] for v in render['views'])==set(NAMES)
    assert set(q['preview_files_exact'])==set(q['preview_pixels_exact'])=={x+'.png' for x in NAMES}
    assert render['samples']==40 and render['seed']==0 and render['reference_images_embedded']==0
    rows={v['png']:v for v in meta['files']}
    assert len(meta['files'])==len(rows)==9 and set(rows)=={'previews/'+n+'.png' for n in NAMES}
    assert {f.name for f in (R/'display/full').iterdir()}=={n+'.webp' for n in NAMES}
    assert not list((R/'previews').glob('*.png'))
    for n,row in rows.items():
        assert row['webp']=='display/full/'+Path(n).stem+'.webp' and row['dimensions']==[1800,950]
        exact_webp(R/row['webp'],row)
    report=dict(status='PASS',scope=P,strict_retired=True,static_only=a.static_only,actual_native_rebuild=False,actual_delivered_scene_reopened=False,actual_delivered_front_rendered=False,signed_nine_webp_pass=True)
    if not a.static_only:
        expected={n:v for n,v in (line.split('==',1) for line in (R/'requirements.txt').read_text().splitlines() if line.strip())}
        assert expected=={'numpy':'2.5.4','trimesh':'5.2.0','manifold3d':'3.5.4'},expected
        for n,v in expected.items():
            try: installed=importlib.metadata.version(n)
            except importlib.metadata.PackageNotFoundError: installed='not installed'
            assert installed==v, f'{n}: required {v}, found {installed}; use pinned Warehouse 1 environment'
        assert re.search(r'\bBlender 4\.3\.2\b',subprocess.check_output([a.blender,'--version'],text=True)), 'Use native Blender 4.3.2'
        def run(*args):subprocess.run([str(x) for x in args],check=True)
        with tempfile.TemporaryDirectory(prefix='warehouse1-frozen-rebuild-',dir=a.scratch_parent) as t:
            T=Path(t);B=T/'build';S=T/'saved'
            for n in SRC:
                p=B/n;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/n,p)
            run(sys.executable,B/'build_model.py')
            run(sys.executable,B/'validate_model.py')
            run(sys.executable,B/'review/check_model.py')
            assert j(B/'QA.json')['passed'] and j(B/'review/model-independent-check.json')['passed']
            assert all((B/n).read_bytes()==(R/n).read_bytes() for n in GEO)
            # Original render writes source PNGs and normalizes ancillary metadata exclusively in clean scratch.
            run(a.blender,'-Y','--factory-startup','-b','-t','4','--python-exit-code','1','--python',B/'render_model.py','--','--out',B)
            assert {f.name for f in (B/'previews').iterdir()}=={n+'.png' for n in NAMES}
            assert (B/'render-manifest.json').read_bytes()==(R/'render-manifest.json').read_bytes()
            for n,v in rows.items():exact_png(B/n,v)
            # Check regenerated scene and actual signed delivery independently without changing either.
            def reopen(d):
                run(a.blender,'-Y','--factory-startup','-b',d/'scene.blend','-t','4','--python-exit-code','1','--python',B/'verify_scene.py')
                k=j(d/'BLEND-QA.json')
                assert k['passed'] and k['hidden_editable_components']==j(R/'BLEND-QA.json')['hidden_editable_components'] and k['no_external_images'] and k['scope_metadata_correct'] and k['coordinate_metadata_correct']
            reopen(B)
            S.mkdir()
            for n in ('scene.blend','mesh-data.npz','construction-parts.json','editable-parts.json'):shutil.copyfile(R/n,S/n)
            reopen(S)
            # Fresh front from the actual unchanged delivered camera and scene, not from rebuilding it.
            front=S/'front-rerender.png'; helper=S/'render_front.py'
            helper.write_text(f'import bpy,pathlib,runpy\np=pathlib.Path({str(front)!r})\ns=bpy.context.scene\nassert s.camera and s.render.resolution_x==1800 and s.render.resolution_y==950\ns.render.filepath=str(p)\nbpy.ops.render.render(write_still=True)\nrunpy.run_path({str(B/"normalize_previews.py")!r})["normalize"](p)\n')
            run(a.blender,'-Y','--factory-startup','-b',S/'scene.blend','-t','4','--python-exit-code','1','--python',helper)
            exact_png(front,rows['previews/front.png'])
            assert sha((S/'scene.blend').read_bytes())==meta['preserved_sha256']['scene.blend']
        report.update(actual_native_rebuild=True,actual_delivered_scene_reopened=True,actual_delivered_front_rendered=True,native_views=9)
    if a.report:a.report.write_text(json.dumps(report,ensure_ascii=False)+'\n')
    print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__': main()


