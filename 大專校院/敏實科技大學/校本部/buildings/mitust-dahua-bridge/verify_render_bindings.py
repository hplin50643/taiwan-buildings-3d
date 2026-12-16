"""Validate current WebP images and optionally compare prior PNGs and fresh renders."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(path):
    return json.loads(path.read_text())

def pixels(path):
    with Image.open(path) as image:
        return list(image.size), sha(image.convert("RGBA").tobytes())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-dir", type=Path, help="Fresh renderer root, containing previews/")
    parser.add_argument("--archive-dir", type=Path, help="Pinned original package root, containing previews/")
    args = parser.parse_args()
    proof = read_json(ROOT / "PREVIEW-PIXELS.json")
    manifest = read_json(ROOT / "render-manifest.json")["views"]
    mesh = sha((ROOT / "mesh-data.npz").read_bytes())
    renderer = sha((ROOT / "render_model.py").read_bytes())
    assert len(manifest) == 6 and set(proof["views"]) == {v["name"] for v in manifest}
    assert mesh == proof["mesh_sha256"] and renderer == proof["renderer_sha256"]
    for v in manifest:
        n = v["name"]
        p = proof["views"][n]
        png = f"previews/{n}.png"
        webp = f"previews/{n}.webp"
        evidence = read_json(ROOT / f"previews/{n}.render.json")
        camera = (v["camera"], v["target"], v["ortho_scale"])
        assert evidence["mesh_sha256"] == mesh and evidence["renderer_script_sha256"] == renderer
        assert camera == (evidence["camera"], evidence["target"], evidence["ortho_scale"])
        assert p["original_sha256"] == evidence["png_sha256"]
        assert p["resolution"] == evidence["resolution"] == [1200, 900]
        current = ROOT / webp
        data = current.read_bytes()
        assert p["webp"] == webp and sha(data) == p["webp_sha256"] and len(data) == p["webp_bytes"]
        assert data[:4] == b"RIFF" and data[8:16] == b"WEBPVP8L"
        expected = p["resolution"], p["rgba_sha256"]
        assert pixels(current) == expected
        if args.archive_dir:
            original = args.archive_dir / png
            b = original.read_bytes()
            assert len(b) == p["original_bytes"] and sha(b) == p["original_sha256"]
            assert hashlib.sha1(f"blob {len(b)}\0".encode() + b).hexdigest() == p["original_git_blob"]
            assert pixels(original) == expected
        if args.render_dir:
            fresh = args.render_dir / png
            witness = read_json(args.render_dir / f"previews/{n}.render.json")
            assert witness["mesh_sha256"] == mesh and witness["renderer_script_sha256"] == renderer
            assert witness["png_sha256"] == sha(fresh.read_bytes())
            assert camera == (witness["camera"], witness["target"], witness["ortho_scale"])
            assert pixels(fresh) == expected
        print(n, "verified", p["resolution"])
if __name__ == "__main__":
    main()
