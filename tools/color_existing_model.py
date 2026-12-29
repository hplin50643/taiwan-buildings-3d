#!/usr/bin/env python3
"""Apply an evidence-based palette to an existing binary STL without editing geometry."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import runpy
import struct
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
from PIL import Image

CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
TYPES = b"""<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
</Types>"""
RELATIONSHIPS = b"""<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="model" Target="/3D/3dmodel.model"
    Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>"""


def read_stl(path):
    raw = path.read_bytes()
    if len(raw) < 84:
        raise ValueError(f"Missing binary STL header: {path}")
    count = struct.unpack_from("<I", raw, 80)[0]
    if not count or len(raw) != 84 + 50 * count:
        raise ValueError(f"Expected a nonempty binary STL: {path}")
    records = np.dtype([("normal", "<f4", (3,)), ("triangle", "<f4", (3, 3)), ("extra", "<u2")])
    triangles = np.frombuffer(raw, dtype=records, offset=84)["triangle"].copy()
    if not np.isfinite(triangles).all():
        raise ValueError(f"Non-finite STL coordinate: {path}")
    return raw, triangles


def palette_for(recipe, triangles):
    code = runpy.run_path(str(recipe))
    palette = code["PALETTE"]
    labels = list(code["classify"](triangles.copy()))
    if len(labels) != len(triangles) or set(labels) - set(palette):
        raise ValueError("Classify each original face with a key from PALETTE")
    if any(not re.fullmatch(r"#[0-9A-Fa-f]{6}", color) for _, color in palette.values()):
        raise ValueError("Use #RRGGBB colors in PALETTE")
    if len({palette[label][1].upper() for label in labels}) < 2:
        raise ValueError("The model must use at least two different face colors")
    material_ids = {key: i for i, key in enumerate(palette)}
    assignments = np.array([material_ids[label] for label in labels], dtype=np.int32)
    return palette, assignments, Counter(labels)


def write_exchange(path, title, vertices, faces, palette, materials):
    ET.register_namespace("", CORE)
    model = ET.Element(f"{{{CORE}}}model", {"unit": "millimeter"})
    ET.SubElement(model, "metadata", {"name": "Title"}).text = title
    resources = ET.SubElement(model, "resources")
    base = ET.SubElement(resources, "basematerials", {"id": "1"})
    for name, rgb in palette.values():
        ET.SubElement(base, "base", {"name": name, "displaycolor": rgb.upper() + "FF"})
    item = ET.SubElement(resources, "object", {"id": "2", "type": "model", "pid": "1", "pindex": "0"})
    mesh = ET.SubElement(item, "mesh")
    positions = ET.SubElement(mesh, "vertices")
    for point in vertices:
        ET.SubElement(positions, "vertex", {axis: format(float(value), ".9g") for axis, value in zip("xyz", point)})
    triangles = ET.SubElement(mesh, "triangles")
    for (a, b, c), material in zip(faces, materials):
        ET.SubElement(triangles, "triangle", {
            "v1": str(a), "v2": str(b), "v3": str(c), "pid": "1",
            "p1": str(material), "p2": str(material), "p3": str(material),
        })
    ET.SubElement(ET.SubElement(model, "build"), "item", {"objectid": "2"})
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", TYPES)
        archive.writestr("_rels/.rels", RELATIONSHIPS)
        archive.writestr("3D/3dmodel.model", ET.tostring(model, encoding="utf-8", xml_declaration=True))


def verify_exchange(path, triangles, materials):
    with ZipFile(path) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
    ns = {"m": CORE}
    vertices = np.array([
        [float(vertex.get(axis)) for axis in "xyz"]
        for vertex in model.findall(".//m:vertices/m:vertex", ns)
    ], dtype=np.float32)
    faces = model.findall(".//m:triangles/m:triangle", ns)
    indices = np.array([[int(face.get(n)) for n in ("v1", "v2", "v3")] for face in faces])
    properties = np.array([[int(face.get(n)) for n in ("p1", "p2", "p3")] for face in faces])
    if not np.array_equal(vertices[indices], triangles):
        raise ValueError("3MF changes STL vertex coordinates or face order")
    if not np.array_equal(properties, np.repeat(materials[:, None], 3, axis=1)):
        raise ValueError("3MF does not reproduce the selected face materials")


def model_title(path):
    for line in (path / "README.md").read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.name


def build(package, blender, engine):
    appearance = package / "appearance"
    stl = package / "model.stl"
    recipe = appearance / "colors.py"
    raw, triangles = read_stl(stl)
    palette, assignments, counts = palette_for(recipe, triangles)
    vertices, faces = np.unique(triangles.reshape(-1, 3), axis=0, return_inverse=True)
    faces = faces.reshape(-1, 3)
    report = {
        "source": "../model.stl",
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "vertex_count": len(vertices),
        "triangle_count": len(triangles),
        "bounding_box_mm": [vertices.min(axis=0).tolist(), vertices.max(axis=0).tolist()],
        "3mf_exact_geometry_and_materials": True,
        "materials": [
            {"key": key, "name": name, "srgb": color.upper(), "triangles": counts[key]}
            for key, (name, color) in palette.items()
        ],
    }
    script = Path(__file__).with_name("render_colored_model.py")

    with tempfile.TemporaryDirectory(prefix="taiwan-model-color-") as scratch:
        output = Path(scratch)
        write_exchange(output / "model.3mf", model_title(package), vertices, faces, palette, assignments)
        verify_exchange(output / "model.3mf", triangles, assignments)
        np.savez(output / "faces.npz", triangles=triangles, assignments=assignments)
        (output / "palette.json").write_text(json.dumps(list(palette.values()), ensure_ascii=False), encoding="utf-8")
        subprocess.run([
            blender, "--background", "--disable-autoexec", str(package / "scene.blend"),
            "-t", "4", "--python-exit-code", "1", "--python", str(script), "--",
            str(output), engine,
        ], check=True)
        report["blender_exact_geometry_and_materials"] = True
        (output / "materials.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
        )
        previews = appearance / "previews"
        previews.mkdir(exist_ok=True)
        for view in ("front", "rear", "elevation"):
            with Image.open(output / f"{view}.png") as image:
                image.save(output / f"{view}.webp", "WEBP", lossless=True)

        # Complete the exchange, scene and renders before touching package outputs.
        for name in ("model.3mf", "scene.blend", "materials.json"):
            (appearance / name).write_bytes((output / name).read_bytes())
        for view in ("front", "rear", "elevation"):
            (previews / f"{view}.webp").write_bytes((output / f"{view}.webp").read_bytes())
    print(f"{package.name}: verified {len(triangles)} original faces, {len(counts)} materials", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packages", type=Path, nargs="+")
    parser.add_argument("--blender", default="blender", help="Blender 4.3+ executable")
    parser.add_argument("--engine", choices=("workbench", "cycles"), default="workbench")
    args = parser.parse_args()
    for package in args.packages:
        build(package.resolve(), args.blender, args.engine)


if __name__ == "__main__":
    main()
