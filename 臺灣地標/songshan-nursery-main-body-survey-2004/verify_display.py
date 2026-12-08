"""Validate released WebPs, archival references, and an optional independent Blender replay."""
from pathlib import Path
from PIL import Image
import argparse,json,hashlib
ROOT=Path(__file__).resolve().parent

def sha(data):return hashlib.sha256(data).hexdigest()
def image(p,fmt):
    with Image.open(p) as m:
        assert m.format==fmt,p
        return m.size,m.convert('RGBA')
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--replay',type=Path);args=ap.parse_args()
    proof=json.loads((ROOT/'preview-webp.json').read_text())
    NAMES=sorted(proof['views'])
    assert len(NAMES)==7 and 'front' in NAMES
    assert {p.name for p in (ROOT/'previews').iterdir()}=={n+'.webp' for n in NAMES}
    assert {p.name for p in (ROOT/'display').iterdir()}=={n+'-640.webp' for n in NAMES}
    for n in NAMES:
        view=proof['views'][n];source=view['source']
        assert source['path']=='previews/'+n+'.png'
        assert source['commit']==proof['parent_commit']
        for rel,d in (('previews/'+n+'.webp',view['full']),('display/'+n+'-640.webp',view['thumbnail'])):
            p=ROOT/rel;assert d['path']==rel
            raw=p.read_bytes();assert raw[:4]==b'RIFF' and raw[8:12]==b'WEBP' and sha(raw)==d['sha256'] and len(raw)==d['bytes'],p
            size,im=image(p,'WEBP')
            assert list(size)==d['dimensions'],p
            assert sha(im.getchannel('A').tobytes())==d['alpha_sha256'],p
            if rel.startswith('previews/'):
                assert raw[12:16]==b'VP8L' and list(size)==source['dimensions'] and sha(im.tobytes())==source['rgba_sha256'],p
            else:assert size==(640,round(640*source['dimensions'][1]/source['dimensions'][0])),p
        if args.replay:
            size,im=image(args.replay/source['path'],'PNG')
            assert list(size)==source['dimensions'] and sha(im.tobytes())==source['rgba_sha256'],n
    sums={}
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1);assert n not in sums
        sums[n]=h
    manifest=json.loads((ROOT/'manifest.json').read_text())['files']
    assert {x['path'] for x in manifest}==set(sums)|{'SHA256SUMS'} and len(manifest)==len(sums)+1
    for row in manifest:
        p=ROOT/row['path'];assert row['sha256']==sha(p.read_bytes()) and row['bytes']==p.stat().st_size,p
        if row['path']!='SHA256SUMS':assert row['sha256']==sums[row['path']],p
    print(f'{len(NAMES)} current previews, pixel/alpha bindings and checksums pass.')
if __name__=='__main__':main()

