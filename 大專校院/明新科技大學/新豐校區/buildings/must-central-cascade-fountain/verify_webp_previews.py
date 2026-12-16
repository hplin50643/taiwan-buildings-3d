"""Check lossless WebP outputs and optionally match isolated native PNG rebuilds."""
import argparse
import hashlib
import io
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
VIEWS = ("front", "rear", "elevation", "top", "left_oblique")
ORIGINAL_WITNESS = "qa/isolated-rebuild.json"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def pixels(data, image_format, dimensions):
    with Image.open(io.BytesIO(data)) as image:
        require(image.format == image_format and list(image.size) == dimensions,
                f"Unexpected {image_format} format or dimensions")
        return sha(image.convert("RGBA").tobytes())


def verify(root=ROOT, fresh=None):
    proof = json.loads((root / "webp-preview-proof.json").read_text(encoding="utf-8"))
    records = proof["images"]
    require([x["view"] for x in records] == list(VIEWS), "Missing or unexpected preview view")
    witness = (root / ORIGINAL_WITNESS).read_bytes()
    require(sha(witness) == proof["historical_encoded_witness_sha256"], "Original encoded witness changed")
    original = json.loads(witness)["files_identical"]
    for record in records:
        view = record["view"]
        png = f"previews/{view}.png"
        webp = f"previews/{view}.webp"
        require(record["png"] == png and record["webp"] == webp, f"{view}: path mismatch")
        require(original[png] == record["png_sha256"], f"{view}: original SHA mismatch")
        dimensions = record["dimensions"]
        require(dimensions == [1200, 1200], f"{view}: source dimensions changed")
        data = (root / webp).read_bytes()
        require(data[:4] == b"RIFF" and data[8:16] == b"WEBPVP8L",
                f"{view}: expected VP8L lossless WebP")
        require(len(data) == record["webp_size"] and sha(data) == record["webp_sha256"],
                f"{view}: encoded WebP checksum mismatch")
        require(pixels(data, "WEBP", dimensions) == record["rgba_sha256"], f"{view}: WebP RGBA mismatch")
        if fresh is not None:
            rebuilt = (fresh / png).read_bytes()
            require(len(rebuilt) == record["png_size"] and sha(rebuilt) == original[png],
                    f"{view}: freshly encoded PNG differs from original")
            require(pixels(rebuilt, "PNG", dimensions) == record["rgba_sha256"], f"{view}: fresh PNG RGBA mismatch")
    print(f"Verified {len(records)} full-size lossless WebP files" +
          (" against exact fresh Blender PNGs." if fresh is not None else "."))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--fresh-output", type=Path, help="Compare native PNGs in a clean rebuild output directory")
    arguments = cli.parse_args()
    verify(fresh=arguments.fresh_output)
