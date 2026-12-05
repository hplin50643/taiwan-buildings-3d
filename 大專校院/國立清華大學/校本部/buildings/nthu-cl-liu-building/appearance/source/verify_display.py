"""Verify the current WebP previews; optionally verify an independent Blender PNG replay."""
from pathlib import Path
import argparse, hashlib, json
from PIL import Image
A = Path(__file__).resolve().parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def pixels(p, size, fmt):
    with Image.open(p) as im:
        if im.format != fmt or list(im.size) != size: raise ValueError(f"Format/dimensions: {p}")
        image = im.convert("RGBA")
        if image.getchannel("A").getextrema() != (255,255): raise ValueError(f"Unexpected alpha: {p}")
        return hashlib.sha256(image.tobytes()).hexdigest()
def require(cond, label):
    if not cond: raise ValueError(label)
def check(replay):
    proof = json.loads((A/"display/preview-proof.json").read_text())
    render = json.loads((A/"qa-continuous-walls/render-manifest.json").read_text())
    frozen = {Path(r["path"]).stem:r for r in render["files"]}
    require(set(proof["views"]) == set(frozen) == {"front","rear","elevation","top"}, "Views")
    for name, v in proof["views"].items():
        original = frozen[name]
        png = A/"previews"/(name+".png")
        full = png.with_suffix(".webp")
        thumb = A/"display"/(name+"-640.webp")
        require(not png.exists() and original["path"] == v["png_path"] == f"previews/{name}.png", name+" legacy path")
        require(original["sha256"] == v["png_sha256"] and original["bytes"] == v["png_bytes"], name+" frozen PNG digest")
        require(sha(full) == v["full_sha256"] and full.stat().st_size == v["full_bytes"], name+" WebP digest")
        require(pixels(full, render["resolution"], "WEBP") == v["rgba_sha256"], name+" full pixels")
        require(sha(thumb) == v["thumb_sha256"] and thumb.stat().st_size == v["thumb_bytes"], name+" thumbnail digest")
        pixels(thumb, [640,640], "WEBP")
        if replay:
            p = replay/png.name
            require(sha(p) == original["sha256"] and pixels(p, render["resolution"], "PNG") == v["rgba_sha256"], name+" replay")
    require(not list((A/"previews").glob("*.png")), "Active PNG present")
    for path, h in proof["source_sha256"].items():
        require(sha(A.parent/path) == h, path+" source digest")
if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("replay", nargs="?", type=Path)
    check(cli.parse_args().replay)
    print("Verified four lossless WebPs, four thumbnails and frozen evidence")
