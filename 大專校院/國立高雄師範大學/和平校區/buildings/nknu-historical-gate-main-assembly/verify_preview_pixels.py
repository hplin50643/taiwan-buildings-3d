"""Verify lossless previews, optionally with fresh Blender and archived PNG evidence."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def load(path):
    return json.loads(path.read_text())

def pixels(path):
    with Image.open(path) as image:
        return list(image.size), sha(image.convert("RGBA").tobytes())

def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--render-dir", type=Path)
    arg.add_argument("--archive-dir", type=Path)
    options = arg.parse_args()
    proof = load(ROOT / "PREVIEW-PIXELS.json")
    legacy = ROOT / "display/render-proof.json"
    assert sha(legacy.read_bytes()) == proof["historical_proof_sha256"]
    old = load(legacy)
    mesh = sha((ROOT / "mesh-data.npz").read_bytes())
    script = sha((ROOT / "render_model.py").read_bytes())
    assert mesh == old["source_mesh_sha256"]
    assert sha((ROOT / "scene.blend").read_bytes()) == old["source_scene_sha256"]
    views = load(ROOT / "render-manifest.json")["views"]
    assert len(views) == 6 and {v["name"] for v in views} == set(proof["views"])
    for view in views:
        n = view["name"]
        row = proof["views"][n]
        png = f"previews/{n}.png"
        receipt = load(ROOT / f"previews/{n}.render.json")
        camera = view["camera"],view["target"],view["ortho_scale"]
        assert camera == (receipt["camera"],receipt["target"],receipt["ortho_scale"])
        assert receipt["mesh_sha256"] == mesh and receipt["renderer_script_sha256"] == script
        assert row["original_sha256"] == receipt["png_sha256"]
        assert row["resolution"] == receipt["resolution"] == [1200,900]
        if n in old["views"]:
            witness = old["views"][n]
            assert row["rgba_sha256"] == witness["rgba_sha256"]
            assert row["webp"] == witness["lossless"] and row["webp_sha256"] == witness["lossless_sha256"]
        else:
            assert row["webp"] == f"display/{n.replace('_','-')}.webp"
        expectation = row["resolution"],row["rgba_sha256"]
        img = ROOT / row["webp"]
        data = img.read_bytes()
        assert data[:4] == b"RIFF" and data[8:16] == b"WEBPVP8L"
        assert len(data) == row["webp_bytes"] and sha(data) == row["webp_sha256"] and pixels(img) == expectation
        if options.archive_dir:
            source = options.archive_dir / png
            data = source.read_bytes()
            assert len(data) == row["original_bytes"] and sha(data) == row["original_sha256"]
            assert hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest() == row["original_git_blob"]
            assert pixels(source) == expectation
        if options.render_dir:
            source = options.render_dir / png
            witness = load(options.render_dir / f"previews/{n}.render.json")
            assert sha(source.read_bytes()) == witness["png_sha256"]
            assert witness["mesh_sha256"] == mesh and witness["renderer_script_sha256"] == script
            assert camera == (witness["camera"],witness["target"],witness["ortho_scale"])
            assert pixels(source) == expectation
        print(n,"verified", row["resolution"])

if __name__ == "__main__":
    main()
