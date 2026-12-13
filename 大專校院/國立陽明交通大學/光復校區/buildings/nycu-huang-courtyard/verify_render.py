"""Rerender the original saved camera in a temp folder; verify encoded PNG and active WebP."""
from pathlib import Path
import bpy,hashlib,json,os,struct,subprocess,tempfile
A=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(A/'scene.blend'))
with tempfile.TemporaryDirectory(prefix='huang-courtyard-saved-front-') as t:
    p=Path(t)/'front.png'
    bpy.context.scene.render.filepath=str(p)
    bpy.ops.render.render(write_still=True)
    raw=p.read_bytes();clean=raw[:8];pos=8
    while pos<len(raw):
        n=struct.unpack('>I',raw[pos:pos+4])[0];kind=raw[pos+4:pos+8]
        if kind not in [b'tEXt',b'zTXt',b'iTXt',b'eXIf']:clean+=raw[pos:pos+n+12]
        pos+=n+12
    b=json.loads((A/'qa/preview-webp.json').read_text())['views']['front']
    assert hashlib.sha256(clean).hexdigest()==b['archive_png_sha256']
    subprocess.run([os.environ.get('MODEL_VERIFY_PYTHON','python3'),'-B',str(A/'preview_pixels.py'),'--reopened',str(p)],check=True)

