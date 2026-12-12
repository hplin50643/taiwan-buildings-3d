"""Check or encode a published 2018 Dream Fountain preview without modifying the package."""
from pathlib import Path
from PIL import Image,features
import hashlib,json,sys
A=Path(__file__).resolve().parent
VIEWS=('front','rear','elevation','top','left_oblique')
CORE=('model.stl','model.3mf','mesh.json','palette.json')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def rgba(p):
    with Image.open(p) as im:return list(im.size),hashlib.sha256(im.convert('RGBA').tobytes()).hexdigest()
def encode(src,dst):
    if (Image.__version__,features.version('webp'))!=('13.0.0','1.6.0'):
        raise RuntimeError('For byte-identical encoding use Pillow 13.0.0 and libwebp 1.6.0.')
    with Image.open(src) as im: im.convert('RGBA').save(dst,'WEBP',lossless=True,quality=75,method=4,exact=True)
    assert rgba(src)==rgba(dst) and dst.read_bytes()[12:16]==b'VP8L'
def records():return json.loads((A/'qa/preview-webp.json').read_text())['views']
def compare(src,view):
    r=records()[view];assert rgba(src)==(r['dimensions'],r['rgba_sha256']),view
if __name__=='__main__':compare(Path(sys.argv[1]),sys.argv[2])
