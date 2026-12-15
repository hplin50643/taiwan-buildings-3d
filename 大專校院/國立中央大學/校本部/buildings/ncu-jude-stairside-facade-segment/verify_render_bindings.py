"""Verify published lossless previews and, optionally, a fresh temporary render."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def image_proof(path, fmt):
    with Image.open(path) as im:
        if im.format != fmt or im.n_frames != 1:
            raise ValueError(f"Expected one {fmt} image: {path}")
        return list(im.size), hashlib.sha256(im.convert("RGBA").tobytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(root, render_dir=None):
    migrated = read(root / "PREVIEW-PIXELS.json")
    views = read(root / "render-manifest.json")["views"]
    legacy = read(root / "RENDER-BINDING-QA.json")
    expected_names = [v["name"] for v in views]
    require(len(expected_names) == len(set(expected_names)) == 6, "Six distinct views required")
    require(set(migrated["views"]) == set(expected_names), "Preview ledger view mismatch")
    require(legacy["passed"] and [r["view"] for r in legacy["checks"]] == expected_names,
            "Historical encoded-render report mismatch")
    mesh, script = sha(root / "mesh-data.npz"), sha(root / "render_model.py")
    for v, report in zip(views, legacy["checks"]):
        n = v["name"]
        entry = migrated["views"][n]
        binding = read(root / "previews" / f"{n}.render.json")
        old_hash = entry["original_png_sha256"]
        require(binding["view"] == n and binding["png_sha256"] == report["png_sha256"] == old_hash
                and report["passed"] and all(report["checks"].values())
                and binding["rendered_at_utc"] == report["rendered_at_utc"],
                f"{n}: original encoded binding mismatch")
        require(binding["mesh_sha256"] == mesh and binding["renderer_script_sha256"] == script
                and all(binding[k] == v[k] for k in ("camera", "target", "ortho_scale")),
                f"{n}: original mesh, renderer or camera mismatch")
        full = root / entry["full_webp"]
        require(full.read_bytes()[12:16] == b"VP8L", f"{n}: full-size WebP is not lossless")
        thumb = root / entry["thumb_webp"]
        thumb_size, _ = image_proof(thumb, "WEBP")
        require(thumb_size == [640, 480] and sha(thumb) == entry["thumb_sha256"],
                f"{n}: display thumbnail mismatch")
        size, rgba = image_proof(full, "WEBP")
        require(size == entry["resolution"] == binding["resolution"]
                and rgba == entry["rgba_sha256"] and sha(full) == entry["lossless_webp_sha256"],
                f"{n}: published WebP digest, pixels or dimensions mismatch")
        if render_dir is not None:
            regenerated = render_dir / "previews" / f"{n}.png"
            rec = read(render_dir / "previews" / f"{n}.render.json")
            require(sha(regenerated) == rec["png_sha256"] and rec["view"] == n
                    and all(rec[k] == binding[k] for k in ("mesh_sha256", "renderer_script_sha256",
                            "camera", "target", "ortho_scale", "resolution")),
                    f"{n}: fresh encoded render/camera binding mismatch")
            require(image_proof(regenerated, "PNG") == (size, rgba), f"{n}: fresh RGBA mismatch")
    proof = read(root / "display" / "RENDER-PROOF.json")
    require(len(proof["views"]) == len(views), "Historical display proof view count mismatch")
    for record in proof["views"]:
        n = record["name"]
        entry = migrated["views"][n]
        require(record["png_sha256"] == entry["original_png_sha256"]
                and record["webp_sha256"] == entry["lossless_webp_sha256"]
                and record["resolution"] == entry["resolution"]
                and record["display_path"] == Path(entry["full_webp"]).name,
                f"{n}: historical display evidence mismatch")
    for name, record in proof["source_release_native_objects"].items():
        data = (root / name).read_bytes()
        blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        require(len(data) == record["bytes"] and blob == record["git_blob"]
                and sha(root / name) == record["sha256"], f"{name}: original model bytes mismatch")
    cover = proof["card_thumbnail"]
    require(cover["path"] == Path(migrated["views"]["front"]["thumb_webp"]).name
            and cover["sha256"] == migrated["views"]["front"]["thumb_sha256"],
            "Original front cover mismatch")
    print(f"Verified {len(views)} lossless WebP views" + (" and fresh renders" if render_dir else ""))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--render-dir", type=Path, help="Separate directory produced by the original renderer")
    verify(Path(__file__).resolve().parent, cli.parse_args().render_dir)

