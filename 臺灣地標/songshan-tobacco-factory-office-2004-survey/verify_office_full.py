#!/usr/bin/env python3
"""Verify Songshan Office authored full WebP; optional full native replay in temporary storage."""
import argparse, hashlib, io, json, os, pathlib, re, shutil, struct, subprocess as sp, sys, tempfile, zlib
from importlib.metadata import version
from PIL import Image
P=pathlib.Path
V='clock_detail east_elevation front gallery_detail north_elevation rear south_elevation top west_elevation'.split()
S=('build_model.py','validate_model.py','render_model.py','normalize_previews.py','verify_scene.py','requirements.txt')
G=('model.stl','model.3mf','mesh-data.npz','construction-parts.json','editable-parts.json')
LOCK=(*S,*G,'scene.blend','REBUILD-QA.json','BLEND-QA.json','review/visual-review.json','display/preview-proof.json','SOURCES.md','render-manifest.json')
PIN='f8e1dbe99efe279d405be5fe603adc1468d409ff'
sha=lambda b:hashlib.sha256(b).hexdigest()
def json_at(p):return json.loads(p.read_bytes())
def png_chunks(raw):
    assert raw[:8]==b'\x89PNG\r\n\x1a\n'
    at=8; tags=[]; aux={}
    while at<len(raw):
        assert at+12<=len(raw)
        n=struct.unpack_from('>I',raw,at)[0]; tag=raw[at+4:at+8]; end=at+12+n
        assert end<=len(raw) and tag not in (b'tEXt',b'zTXt',b'iTXt',b'eXIf',b'tIME')
        assert zlib.crc32(raw[at+4:end-4])==struct.unpack_from('>I',raw,end-4)[0]
        tags.append(tag)
        if tag in (b'oFFs',b'pHYs'):aux[tag.decode()]=raw[at+8:end-4].hex()
        at=end
        if tag==b'IEND':break
    assert at==len(raw) and tags[0]==b'IHDR' and tags[-1]==b'IEND'
    return sorted({q.decode() for q in tags}),aux
def rgba(raw,fmt):
    with Image.open(io.BytesIO(raw)) as im:
        assert im.format==fmt and getattr(im,'n_frames',1)==1 and not im.info.get('icc_profile') and im.getexif().get(274,1)==1
        assert list(im.size)==[1800,950]
        return sha(im.convert('RGBA').tobytes())
def validate_png(path,r):
    raw=path.read_bytes()
    assert sha(raw)==r['png_sha256'] and len(raw)==r['png_bytes']
    types,aux=png_chunks(raw)
    assert types==r['png_encoded_chunk_types'] and aux==r['original_png_auxiliary_chunk_payload_hex']
    assert rgba(raw,'PNG')==r['rgba_sha256']
def main():
    q=argparse.ArgumentParser(description=__doc__)
    q.add_argument('--out',type=P,default=P(__file__).resolve().parent)
    q.add_argument('--blender',default='blender')
    q.add_argument('--static-only',action='store_true',help='skip rebuild and native render')
    q.add_argument('--strict-retired',action='store_true')
    q.add_argument('--scratch-parent',type=P)
    a=q.parse_args(); root=a.out.resolve()
    proof=root/'display/lossless-proof.json'; r=json_at(proof)
    assert r['schema']=='songshan-office-full-webp-v1' and r['model_version']=='v3' and r['original_full_previews_commit']==PIN
    assert set(r['preserved_sha256'])==set(LOCK)
    sums={n:h for h,n in re.findall(r'^([0-9a-f]{64})  (.+)$',(root/'SHA256SUMS').read_text(),re.M)}
    assert sha(proof.read_bytes())==sums['display/lossless-proof.json']
    for n,h in r['preserved_sha256'].items():assert sha((root/n).read_bytes())==sums[n]==h,n
    old=json_at(root/'REBUILD-QA.json'); review=json_at(root/'review/visual-review.json'); vis={x['path']:x for x in review['previews']}
    prior=json_at(root/'display/preview-proof.json'); cover={q['image']:q for q in prior['files']}
    m=json_at(root/'manifest.json'); mfiles={x['path']:x for x in m['files']}
    assert m['model_version']=='v3' and not m['source_media_included'] and not m['physical_trial_print']
    assert old['fresh_renderer_with_normalization'] and old['scene_reopen_pass'] and set(old['geometry_exact'])==set(G) and all(old['geometry_exact'].values())
    assert review['passed'] and not review['unresolved_blocking_findings']
    rows={x['file']:x for x in r['files']}
    assert len(rows)==len(r['files'])==9 and set(rows)==set(vis)==set(cover)=={f'previews/{n}.png' for n in V}
    assert set(old['preview_pixels_exact'])==set(old['preview_files_exact'])=={n+'.png' for n in V}
    assert {n.name for n in (root/'display/full').glob('*.webp')}=={v+'.webp' for v in V}
    for v in V:
        n=f'previews/{v}.png'; row=rows[n]; f=f'display/full/{v}.webp'; b=(root/f).read_bytes()
        assert row['webp']==f and row['dims']==[1800,950]
        assert row['png_sha256']==vis[n]['sha256']==cover[n]['sha256'] and vis[n]['passed'] and row['rgba_sha256']==cover[n]['rgba_sha256']
        assert old['preview_pixels_exact'][v+'.png'] and old['preview_files_exact'][v+'.png']
        assert b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L' and b[20]==0x2f and struct.unpack_from('<I',b,4)[0]+8==len(b)
        z=struct.unpack_from('<I',b,16)[0];assert 20+z+(z%2)==len(b) and (not z%2 or b[-1:]==b'\0')
        assert sha(b)==row['webp_sha256']==sums[f]==mfiles[f]['sha256'] and len(b)==row['webp_bytes']==mfiles[f]['bytes']
        assert rgba(b,'WEBP')==row['rgba_sha256']
        if a.strict_retired:assert n not in sums and n not in mfiles and not (root/n).exists(),n
    if a.static_only:
        print(json.dumps(dict(status='PASS',scope='songshan-office-v3',strict_retired=a.strict_retired,static_only=True,fresh_native_ran=False,full_webp_files=9)))
        return
    # Fail closed before launching Blender if reconstruction runtime deviates.
    assert sys.version_info[:2]==(3,12),sys.version
    required={'numpy':'2.5.4','trimesh':'5.2.0','manifold3d':'3.5.4'}
    assert (root/'requirements.txt').read_text().strip().splitlines()==[k+'=='+v for k,v in required.items()]
    actual={k:version(k) for k in required};assert actual==required,actual
    # The external build Python uses the pinned environment; Blender must retain its vendor Python.
    benv={k:v for k,v in os.environ.items() if k not in ('PYTHONPATH','PYTHONHOME','PYTHONUSERBASE')}
    assert re.match(r'^Blender 4\.3\.2\b',sp.check_output([a.blender,'--version'],text=True,env=benv))
    def run(cmd):sp.run(list(map(str,cmd)),check=True,env=benv if cmd[0]==a.blender else None)
    with tempfile.TemporaryDirectory(prefix='songshan-office-full-',dir=a.scratch_parent) as t:
        A=P(t)/'rebuilt';A.mkdir()
        for n in S:shutil.copyfile(root/n,A/n)
        run([sys.executable,A/'build_model.py'])
        run([sys.executable,A/'validate_model.py'])
        for n in G:assert (A/n).read_bytes()==(root/n).read_bytes(),n
        run([a.blender,'-b','--factory-startup','--python-exit-code','1','-t','4','--python',A/'render_model.py','--','--out',A])
        for n,r0 in rows.items():validate_png(A/n,r0)
        run([a.blender,'-b',A/'scene.blend','--python-exit-code','1','-t','4','--python',A/'verify_scene.py'])
        assert json_at(A/'BLEND-QA.json')['passed']
        # Structural reopen of the exact delivered scene, independently from regenerated scene.
        B=P(t)/'reopen-delivery';(B/'previews').mkdir(parents=True)
        for n in ('scene.blend','mesh-data.npz','construction-parts.json','editable-parts.json'):shutil.copyfile(root/n,B/n)
        run([a.blender,'-b',B/'scene.blend','--python-exit-code','1','-t','4','--python',A/'verify_scene.py'])
        assert json_at(B/'BLEND-QA.json')['passed']
        front=B/'previews/front.png'
        expr="import bpy; bpy.context.scene.render.filepath="+repr(str(front))+"; bpy.ops.render.render(write_still=True)"
        run([a.blender,'-b',B/'scene.blend','--python-exit-code','1','-t','4','--python-expr',expr])
        run([sys.executable,A/'normalize_previews.py',front.parent])
        validate_png(front,rows['previews/front.png'])
        assert sha((B/'scene.blend').read_bytes())==r['preserved_sha256']['scene.blend']
    print(json.dumps(dict(status='PASS',scope='songshan-office-v3',strict_retired=a.strict_retired,full_webp_files=9,fresh_native_ran=True,exact_geometry_bytes=5,fresh_normalized_png_bytes_and_rgba=9,checked_delivered_scene_reopened_and_front_rendered=True)))
if __name__=='__main__':main()
