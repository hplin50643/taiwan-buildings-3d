"""Verify current lossless preview files and optional fresh-render pixels."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def pixel(path):
    with Image.open(path) as image:
        return list(image.size), sha(image.convert("RGBA").tobytes())

def git_blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-dir", type=Path, help="Temporary output root from render_model.py")
    parser.add_argument("--archive-dir", type=Path, help="Folder containing the original previews/ files")
    args = parser.parse_args()
    proof = json.loads((root / "PREVIEW-PIXELS.json").read_text())
    legacy = json.loads((root / "display/render-proof.json").read_text())
    manifest = json.loads((root / "render-manifest.json").read_text())["views"]
    assert set(proof["views"]) == set(legacy["views"]) == {v["name"] for v in manifest}
    mesh = sha((root / "mesh-data.npz").read_bytes())
    renderer = sha((root / "render_model.py").read_bytes())
    assert mesh == legacy["mesh_sha256"] and renderer == legacy["published_renderer_sha256"]
    assert sha((root / "scene.blend").read_bytes()) == legacy["scene_sha256"]
    for v in manifest:
        name = v["name"]
        record, old = proof["views"][name], legacy["views"][name]
        png_name, webp_name = f"previews/{name}.png", f"previews/{name}.webp"
        original_proof = json.loads((root / f"previews/{name}.render.json").read_text())
        assert record["webp"] == webp_name and old["png"].endswith("/" + png_name)
        assert record["original"] == {k: old[k] for k in ("png", "png_git_blob", "png_sha256", "png_bytes")}
        assert record["rgba_sha256"] == old["source_rgba_sha256"]
        assert original_proof["png_sha256"] == old["png_sha256"]
        assert original_proof["mesh_sha256"] == mesh and original_proof["renderer_script_sha256"] == renderer
        assert (v["camera"], v["target"], v["ortho_scale"]) == (original_proof["camera"], original_proof["target"], original_proof["ortho_scale"])
        assert record["resolution"] == original_proof["resolution"] == [1200, 900]
        comparison = record["resolution"], record["rgba_sha256"]
        current = root / webp_name
        data = current.read_bytes()
        assert data[:4] == b"RIFF" and data[8:16] == b"WEBPVP8L"
        assert len(data) == record["webp_bytes"] and sha(data) == record["webp_sha256"]
        assert pixel(current) == comparison
        if args.archive_dir:
            archived = args.archive_dir / png_name
            original_bytes = archived.read_bytes()
            assert sha(original_bytes) == old["png_sha256"] and len(original_bytes) == old["png_bytes"]
            assert git_blob(original_bytes) == old["png_git_blob"] and pixel(archived) == comparison
        if args.render_dir:
            fresh = args.render_dir / png_name
            witness = json.loads((args.render_dir / f"previews/{name}.render.json").read_text())
            assert sha(fresh.read_bytes()) == witness["png_sha256"]
            assert witness["mesh_sha256"] == mesh and witness["renderer_script_sha256"] == renderer
            assert (v["camera"], v["target"], v["ortho_scale"]) == (witness["camera"], witness["target"], witness["ortho_scale"])
            assert pixel(fresh) == comparison
        print(f"{name}: {comparison[0]} RGBA verified")
if __name__ == "__main__":
    main()
