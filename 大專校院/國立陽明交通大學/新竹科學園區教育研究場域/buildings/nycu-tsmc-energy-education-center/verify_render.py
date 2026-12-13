"""Reopen unchanged Blender scene and check saved front against full-size WebP and frozen PNG."""
import bpy,struct,tempfile,sys
from pathlib import Path
A=Path(__file__).resolve().parent
# Blender's Python need not have Pillow. The caller's Python does.
bpy.ops.wm.open_mainfile(filepath=str(A/'scene.blend'))
def normalized_front():
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/'front.png'
        bpy.context.scene.render.filepath=str(p)
        bpy.ops.render.render(write_still=True)
        raw=p.read_bytes()
    clean=raw[:8]; pos=8
    while pos<len(raw):
        n=struct.unpack('>I',raw[pos:pos+4])[0]; kind=raw[pos+4:pos+8]
        if kind not in [b'tEXt',b'zTXt',b'iTXt',b'eXIf']: clean+=raw[pos:pos+n+12]
        pos+=n+12
    assert pos==len(raw)
    return clean
assert '--' in sys.argv,'Pass a fresh output PNG path after --'
p=Path(sys.argv[sys.argv.index('--')+1]).resolve()
assert A not in p.parents and not p.exists(),'Use a new temporary path outside this package'
with p.open('xb') as f:f.write(normalized_front())
