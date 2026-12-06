"""Check report hashes against actual delivery files; no artifact repair."""
from pathlib import Path
import json,hashlib,zipfile,sys
sys.dont_write_bytecode=True
from verify_display import verify
A=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256((A/p).read_bytes()).hexdigest()
stl=sha('model.stl')
for f,k in [('release.json','stl_sha256'),('qa-topology.json','sha256'),('qa-layers.json','stl_sha256'),('qa/local-features.json','stl_sha256'),('qa/exchange-validation.json','source_STL_SHA256')]:assert json.loads((A/f).read_text())[k]==stl,f
assert json.loads((A/'qa/scene-validation.json').read_text())['scene_sha256']==sha('scene.blend')
verify()
assert zipfile.ZipFile(A/'model.3mf').testzip() is None
assert not list(A.rglob('*.pyc'))
assert len(list((A/'previews').glob('*.webp')))==5
assert not list((A/'previews').glob('*.png'))
assert not any(f.suffix.lower() in {'.jpg','.jpeg','.pdf','.html'} for f in A.rglob('*'))
print('Model and QA hashes verified against delivered files and pinned proof; no source imagery.')
