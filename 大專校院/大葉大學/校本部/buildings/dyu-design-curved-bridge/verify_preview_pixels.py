"""Check the six current lossless previews against the historical model witnesses."""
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
    with Image.open(path) as im:
        return list(im.size), sha(im.convert("RGBA").tobytes())

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-dir", type=Path, help="Fresh Blender output root with previews/")
    parser.add_argument("--archive-dir", type=Path, help="Original package root with previews/")
    options = parser.parse_args()
    proof = load(ROOT / "PREVIEW-PIXELS.json")
    views = load(ROOT / "render-manifest.json")["views"]
    legacy_path = ROOT / "display/preview-proof.json"
    assert sha(legacy_path.read_bytes()) == proof["legacy_proof_sha256"]
    legacy = load(legacy_path)
    for k, digest in legacy["upstream_contract"].items():
        assert sha((ROOT / k).read_bytes()) == digest, k
    assert set(proof["views"]) == {v["name"] for v in views} and len(views) == 6
    mesh = sha((ROOT / "mesh-data.npz").read_bytes())
    renderer = sha((ROOT / "render_model.py").read_bytes())
    for view in views:
        n = view["name"]
        item = proof["views"][n]
        pngname = f"previews/{n}.png"
        webpname = f"previews/{n}.webp"
        witness = load(ROOT / f"previews/{n}.render.json")
        c = view["camera"], view["target"], view["ortho_scale"]
        assert c == (witness["camera"], witness["target"], witness["ortho_scale"])
        assert mesh == witness["mesh_sha256"] and renderer == witness["renderer_script_sha256"]
        assert item["archived_sha256"] == witness["png_sha256"]
        old_view = legacy["views"][n]
        assert item["archived_sha256"] == old_view["source_sha256"]
        assert sha((ROOT / f"previews/{n}.render.json").read_bytes()) == old_view["source_signed_binding_sha256"]
        assert sha((ROOT / old_view["preview"]).read_bytes()) == old_view["preview_sha256"]
        assert item["rgba_sha256"] == old_view["rgba_sha256"]
        assert item["resolution"] == witness["resolution"] == [1200, 900]
        w = ROOT / webpname
        data = w.read_bytes()
        assert data[:4] == b"RIFF" and data[8:16] == b"WEBPVP8L"
        assert item["webp"] == webpname and item["webp_sha256"] == sha(data) and item["webp_bytes"] == len(data)
        expected = item["resolution"], item["rgba_sha256"]
        assert pixels(w) == expected
        if options.archive_dir:
            original = options.archive_dir / pngname
            data = original.read_bytes()
            assert sha(data) == item["archived_sha256"] and len(data) == item["archived_bytes"]
            assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == item["archived_git_blob"]
            assert pixels(original) == expected
        if options.render_dir:
            fresh = options.render_dir / pngname
            new = load(options.render_dir / f"previews/{n}.render.json")
            assert new["png_sha256"] == sha(fresh.read_bytes())
            assert new["mesh_sha256"] == mesh and new["renderer_script_sha256"] == renderer
            assert c == (new["camera"],new["target"],new["ortho_scale"])
            assert pixels(fresh) == expected
        print(n, "verified", item["resolution"])

if __name__ == "__main__":
    main()
