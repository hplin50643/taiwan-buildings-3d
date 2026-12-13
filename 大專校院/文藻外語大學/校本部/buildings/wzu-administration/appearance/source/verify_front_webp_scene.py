"""Run unchanged author scene validation from an isolated, reconstructed exact front PNG."""
from pathlib import Path
import hashlib
import json
import runpy
import shutil
import struct
import tempfile

import bpy

A = Path(__file__).resolve().parents[1]
def sha(data):
    return hashlib.sha256(data).hexdigest()

proof = json.loads((A / "display/lossless-proof.json").read_bytes())
row, = [v for v in proof["files"] if v["source"] == "previews/front.png"]
manifest = (A / "qa-continuous-walls/render-manifest.json").read_bytes()
assert sha(manifest) == proof["source_sha256"]
native_row, = [v for v in json.loads(manifest)["files"] if v["path"] == row["source"]]
assert row["retired"] is True
assert native_row["sha256"] == row["original_sha256"] and native_row["bytes"] == row["original_bytes"]
assert row["webp"] == "display/full/front.webp"
webp = (A / row["webp"]).read_bytes()
assert len(webp) == row["webp_bytes"] and sha(webp) == row["webp_sha256"]
old_validator = A / "source/verify_continuous_scene.py"
assert sha(old_validator.read_bytes()) == proof["locks"]["appearance/source/verify_continuous_scene.py"]

with tempfile.TemporaryDirectory(prefix="wzu-admin-native-front-") as td:
    root = Path(td)
    for dirname in ("previews", "source", "qa-continuous-walls"):
        (root / dirname).mkdir()
    for name in ("scene.blend", "wzu-administration-appearance.3mf", "palette.json"):
        shutil.copyfile(A / name, root / name)
    shutil.copyfile(old_validator, root / "source/verify_continuous_scene.py")
    bpy.ops.wm.open_mainfile(filepath=str(root / "scene.blend"))
    front = root / "previews/front.png"
    bpy.context.scene.render.filepath = str(front)
    bpy.ops.render.render(write_still=True)
    raw = front.read_bytes()
    clean = bytearray(raw[:8])
    offset = 8
    while offset < len(raw):
        length = struct.unpack_from(">I", raw, offset)[0]
        end = offset + length + 12
        assert end <= len(raw)
        if raw[offset + 4:offset + 8] not in (b"tEXt", b"zTXt", b"iTXt", b"eXIf"):
            clean.extend(raw[offset:end])
        offset = end
    # Recreate the original exact native output, not just a lossless pixel copy.
    # verify_lossless_webp.py separately verifies VP8L and the corresponding RGBA.
    assert len(clean) == native_row["bytes"] and sha(clean) == native_row["sha256"]
    front.write_bytes(clean)
    runpy.run_path(str(root / "source/verify_continuous_scene.py"), run_name="__main__")
    report = "qa-continuous-walls/scene-validation.json"
    assert (root / report).read_bytes() == (A / report).read_bytes()
print("PASS: original native validation and signed report reproduced without a live front PNG")
