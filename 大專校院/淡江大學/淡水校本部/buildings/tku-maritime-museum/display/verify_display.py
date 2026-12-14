"""Validate immutable approved PNG derivatives served by the display gallery."""
from pathlib import Path
from hashlib import sha256
import json
from PIL import Image
import numpy as np
from io import BytesIO
from zipfile import ZipFile
D=Path(__file__).resolve().parent; M=D.parent
def digest(p):return sha256(p.read_bytes()).hexdigest()
p=json.loads((D/'preview-proof.json').read_text())
assert p['native_linux_diagnostics']['different_pixels_passed_as_exact'] is False
# Keep the complete approved release evidence valid without network access.
# Only the two historical documentation files have a separate current ledger.
ARCHIVE_COMMIT = 'd56f7718ae26d5a86ca849debc1831ab66b71282'
assert p['approved_release_fixed_commit'] == ARCHIVE_COMMIT
with ZipFile(D/'approved-release-readme.zip') as old_docs:
    assert old_docs.namelist() == ['README.md']
    old_readme = old_docs.read('README.md')
archived = p['release_artifacts']
assert sha256(old_readme).hexdigest() == archived['README.md']
# The sole root ledger change was the README hash. Reverse just that field,
# preserving every byte and line ending of the approved original ledger.
ledger = (M/'SHA256SUMS.txt').read_bytes()
current_entry = (digest(M/'README.md') + '  README.md').encode('ascii')
original_entry = (archived['README.md'] + '  README.md').encode('ascii')
assert ledger.splitlines().count(current_entry) == 1
assert ledger.splitlines().count(original_entry) == 0
old_ledger = ledger.replace(current_entry, original_entry)
assert sha256(old_ledger).hexdigest() == archived['SHA256SUMS.txt']
for f,expected in archived.items():
    if f not in {'README.md','SHA256SUMS.txt'}:
        assert digest(M/f)==expected, f

def validate_checksums(root, manifest, required):
    names=set()
    for line in (root/manifest).read_text().splitlines():
        expected, rel = line.split(maxsplit=1)
        path = (root/rel).resolve()
        assert path.is_relative_to(root) and rel not in names and digest(path)==expected, rel
        names.add(rel)
    assert required.issubset(names), manifest
    return names

root_names = validate_checksums(M,'SHA256SUMS.txt',{'README.md','model.stl','scene.blend','previews/render-manifest.json'})
display_names = validate_checksums(D,'SHA256SUMS.txt',{'README.md','preview-proof.json','verify_display.py','approved-release-readme.zip'})
assert {f for f in p['release_artifacts'] if f != 'SHA256SUMS.txt'}.issubset(root_names)
assert {r['thumbnail']['path'] for r in p['views'].values()}.issubset(display_names)

signed=json.loads((M/'previews/render-manifest.json').read_text())
records={v['file']:v['sha256'] for v in signed['views']}
assert set(records)==set(p['views']) and len(records)==10
for f,row in p['views'].items():
 source=M/f; assert digest(source)==records[f]==row['png_sha256'],f
 im=Image.open(source).convert('RGBA'); expected=im.tobytes()
 assert list(im.size)==row['dimensions'] and sha256(expected).hexdigest()==row['approved_rgba_sha256']
 for fmt,key in [('thumbnail','thumbnail')]:
  item=row[key]; b=(D/item['path']).read_bytes()
  assert b[:4]==b'RIFF' and b[8:12]==b'WEBP' and len(b)==item['bytes'] and sha256(b).hexdigest()==item['sha256']
  with Image.open(BytesIO(b)) as i:
   assert i.format=='WEBP' and list(i.size)==item['dimensions']
   assert max(i.size)==640,item['path']
   im.thumbnail((640,640),Image.Resampling.LANCZOS); a=np.asarray(im).astype(np.int16); rg=np.asarray(i.convert('RGBA')).astype(np.int16); delta=abs(a-rg); assert np.array_equal(a[:,:,3],rg[:,:,3]); assert round(float(delta[:,:,:3].mean()),8)==round(item['mean_abs_rgb_from_approved_downsample'],8)<3.0,item['path']
print('PASS: exact frozen release documents; current root and display ledgers; 10 checksum-locked source PNGs → 10 bounded WebP thumbnails.')
