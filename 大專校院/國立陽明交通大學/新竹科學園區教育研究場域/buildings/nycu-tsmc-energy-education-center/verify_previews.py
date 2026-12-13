"""Validate current VP8L outputs and normalized rerenders against frozen PNG provenance."""
from pathlib import Path
import hashlib,json,io
from PIL import Image
A=Path(__file__).resolve().parent
VIEWS=['front','rear','elevation','top','left_oblique']
sha=lambda b:hashlib.sha256(b).hexdigest()
def load_proof():
    p=json.loads((A/'display/lossless-proof.json').read_text())
    rows=p['views']
    assert [row['png'] for row in rows]==['previews/'+x+'.png' for x in VIEWS]
    assert [row['webp'] for row in rows]==['previews/'+x+'.webp' for x in VIEWS]
    return p,rows
def rgba(b,row):
    with Image.open(io.BytesIO(b)) as im:
        assert list(im.size)==row['size']
        return im.convert('RGBA').tobytes()
def check_webp(row):
    b=(A/row['webp']).read_bytes()
    assert b[:4]==b'RIFF' and b[8:16]==b'WEBPVP8L'
    assert len(b)==row['webp_bytes'] and sha(b)==row['webp_sha256']
    px=rgba(b,row);assert sha(px)==row['rgba_sha256']
    return px
def check_rerender(row,b):
    assert b[:8]==b'\x89PNG\r\n\x1a\n'
    assert rgba(b,row)==check_webp(row),row['png']
    assert len(b)==row['png_bytes'] and sha(b)==row['png_sha256'],row['png']
