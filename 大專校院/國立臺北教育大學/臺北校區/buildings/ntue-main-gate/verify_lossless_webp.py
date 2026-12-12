from pathlib import Path
from PIL import Image
from urllib.request import urlopen
import argparse,hashlib,io,json
p=argparse.ArgumentParser(description="Verify active exact-pixel WebP, optionally compare publicly pinned historical PNG bytes.")
p.add_argument("model",nargs="?",type=Path,default=Path(__file__).resolve().parent)
p.add_argument("--verify-archive",action="store_true")
a=p.parse_args(); root=a.model
sha=lambda b:hashlib.sha256(b).hexdigest()
proof=json.loads((root/"display/lossless-proof.json").read_bytes())
expect={"front","rear","elevation","source-angle","left","right","top"}
assert sha((root/"appearance-freeze.json").read_bytes())==proof["original_signed_ledger_sha256"]
assert len(proof["views"])==len(expect)
for q in proof["views"]:
    n=Path(q["original"]).stem;expect.remove(n)
    assert q["original"]=="appearance/"+n+".png" and q["webp"]=="display/full/"+n+".webp"
    w=(root/q["webp"]).read_bytes()
    assert sha(w)==q["webp_sha256"] and len(w)==q["webp_bytes"] and w[12:16]==b"VP8L"
    im=Image.open(io.BytesIO(w))
    assert im.format=="WEBP" and list(im.size)==q["size"]
    rgba=im.convert("RGBA").tobytes()
    assert sha(rgba)==q["rgba_sha256"]
    if a.verify_archive:
        from urllib.parse import urlsplit
        u=urlsplit(q["archived_url"])
        assert (u.scheme,u.netloc)==("https","raw.githubusercontent.com")
        assert u.path.startswith("/hplin50643/taiwan-buildings-3d/"+proof["source_commit"]+"/") and u.path.endswith("/"+q["original"])
        with urlopen(q["archived_url"],timeout=45) as r:b=r.read()
        assert sha(b)==q["original_sha256"] and len(b)==q["original_bytes"]
        o=Image.open(io.BytesIO(b))
        assert o.format=="PNG" and o.size==im.size and o.convert("RGBA").tobytes()==rgba
assert not expect
print("NTUE_GATE_LOSSLESS_OK")
