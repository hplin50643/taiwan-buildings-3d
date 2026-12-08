from pathlib import Path
from PIL import Image
import hashlib, json
def hash_bytes(x): return hashlib.sha256(x).hexdigest()
def rgba(file):
    with Image.open(file) as im:
        return im.convert("RGBA")
def verify(root, rebuilt=None):
    proof = json.loads((root/"DISPLAY-WEBP.json").read_text())
    for rel,digest in proof["model"].items():
        assert hash_bytes((root/rel).read_bytes()) == digest, rel
    assert len(proof["views"]) == 6
    views = {v["name"]:v for v in json.loads((root/"render-manifest.json").read_text())["views"]}
    for v in proof["views"]:
        b=root/v["render_binding"]; assert hash_bytes(b.read_bytes())==v["render_binding_sha256"]
        j=json.loads(b.read_text()); c=views[v["name"]]
        assert j["png_sha256"]==v["base_png_sha256"] and j["mesh_sha256"]==proof["model"]["mesh-data.npz"]
        assert j["renderer_script_sha256"]==proof["model"]["render_model.py"] and j["resolution"]==v["dimensions"]
        assert (j["camera"],j["target"],j["ortho_scale"])==(c["camera"],c["target"],c["ortho_scale"])
    rows = []
    for v in proof["views"]:
        full = root/v["full"]
        thumb = root/v["thumb"]
        img = rgba(full)
        assert list(img.size) == v["dimensions"]
        assert hash_bytes(img.tobytes()) == v["rgba_sha256"], v["full"]
        for file,key in ((full,"full"),(thumb,"thumb")):
            assert hash_bytes(file.read_bytes()) == v[key+"_sha256"], file
            with Image.open(file) as im:
                assert im.format == "WEBP" and not any(k in im.info for k in ("exif","xmp","icc_profile")), file
        small = img.copy()
        small.thumbnail((640,640), Image.Resampling.LANCZOS)
        th = rgba(thumb)
        assert small.size == th.size and small.getchannel("A").tobytes() == th.getchannel("A").tobytes(), thumb
        if rebuilt is not None:
            source = rebuilt/v["source"]
            orig = rgba(source)
            assert img.size == orig.size and img.tobytes() == orig.tobytes(), source
            orig_hash=hash_bytes(source.read_bytes())
            fresh=json.loads((rebuilt/v["render_binding"]).read_text())
            historical=json.loads((root/v["render_binding"]).read_text())
            assert fresh["png_sha256"]==orig_hash
            for key in ("mesh_sha256","renderer_script_sha256","camera","target","ortho_scale","resolution"):
                assert fresh[key]==historical[key], key
        rows.append({"file":v["full"],"dimensions":list(img.size),"pixels_identical":True,
                     "sha256":v["full_sha256"],"rebuilt_png_bytes_identical":rebuilt is not None and orig_hash==v["base_png_sha256"]})
    return rows
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parent)
    p.add_argument("--rebuilt",type=Path)
    a=p.parse_args()
    print(json.dumps(verify(a.root,a.rebuilt),indent=2))




