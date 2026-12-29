#!/usr/bin/env python3
"""Extend explicitly unverified 3MF face colors and render the same Blender mesh."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import runpy
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import numpy as np
from PIL import Image

from color_existing_model import CORE


class Exchange:
    def __init__(self, path):
        self.path = path
        with ZipFile(path) as archive:
            model_parts = [name for name in archive.namelist() if name.endswith(".model")]
            if len(model_parts) != 1:
                raise ValueError("Expected a single 3MF model part")
            self.part = model_parts[0]
            self.root = ET.fromstring(archive.read(self.part))
        ns = {"c": CORE}
        resources = self.root.find("c:resources", ns)
        items = self.root.findall("c:build/c:item", ns)
        objects = resources.findall("c:object", ns)
        palettes = resources.findall("c:basematerials", ns)
        if (
            len(objects) != 1 or len(palettes) != 1 or len(items) != 1
            or items[0].get("objectid") != objects[0].get("id")
            or "transform" in items[0].attrib
            or self.root.get("unit", "millimeter") != "millimeter"
        ):
            raise ValueError("Expected one untransformed mesh in millimeters and one base palette")
        self.obj = objects[0]
        self.palette = palettes[0]
        self.faces = self.obj.findall("c:mesh/c:triangles/c:triangle", ns)
        vertices = self.obj.findall("c:mesh/c:vertices/c:vertex", ns)
        self.vertex_coordinates = [tuple(v.get(axis) for axis in "xyz") for v in vertices]
        self.indices = np.array([[int(face.get(f"v{i}")) for i in (1, 2, 3)] for face in self.faces])
        if not len(self.indices) or self.indices.min() < 0 or self.indices.max() >= len(vertices):
            raise ValueError("Invalid 3MF face indices")
        self.triangles = np.array(self.vertex_coordinates, dtype=np.float32)[self.indices]
        if not np.isfinite(self.triangles).all():
            raise ValueError("Invalid 3MF vertex coordinates")
        self.properties = np.array([self.material(face) for face in self.faces], dtype=np.int32)
        self.colors = [(base.get("name"), base.get("displaycolor")) for base in self.palette]
        if self.properties.min() < 0 or self.properties.max() >= len(self.colors):
            raise ValueError("3MF face has a material outside its base palette")

    def material(self, face):
        if face.get("pid", self.obj.get("pid")) != self.palette.get("id"):
            raise ValueError("3MF face uses a resource other than the base palette")
        first = face.get("p1", self.obj.get("pindex"))
        if first is None or any(face.get(key, first) != first for key in ("p2", "p3")):
            raise ValueError("Expected a single base material per face")
        return int(first)

    def write(self, target, assignments, changes, extra):
        ET.register_namespace("", CORE)
        for name, rgb in extra:
            ET.SubElement(self.palette, f"{{{CORE}}}base", name=name, displaycolor=rgb)
        for index in np.flatnonzero(changes):
            material = str(assignments[index])
            self.faces[index].attrib.update(
                pid=self.palette.get("id"), p1=material, p2=material, p3=material,
            )
        with ZipFile(self.path) as source, ZipFile(target, "w") as result:
            for entry in source.infolist():
                data = (
                    ET.tostring(self.root, encoding="utf-8", xml_declaration=True)
                    if entry.filename == self.part else source.read(entry)
                )
                result.writestr(entry, data)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build(package, blender, engine):
    target = package / "appearance" / "extended"
    recipe = runpy.run_path(str(target / "colors.py"))
    source_3mf = package / recipe["SOURCE_3MF"]
    source_blend = package / recipe["SOURCE_BLEND"]
    original = Exchange(source_3mf)
    fallback = tuple(recipe["FALLBACK_MATERIALS"])
    if not fallback or min(fallback) < 0 or max(fallback) >= len(original.colors):
        raise ValueError("Fallback entries must be original 3MF palette indices")
    extra = list(recipe.get("EXTRA_MATERIALS", ()))
    # Some historical 3MF files include an explicit opaque alpha channel.
    palette = original.colors + extra
    if any(not name or not re.fullmatch(r"#[0-9A-Fa-f]{6}([fF]{2})?", rgb or "") for name, rgb in palette):
        raise ValueError("Expected opaque sRGB 3MF base colors")
    assignments = np.asarray(recipe["classify"](original.triangles.copy(), original.properties.copy()))
    if (
        assignments.shape != original.properties.shape or not np.issubdtype(assignments.dtype, np.integer)
        or assignments.min() < 0 or assignments.max() >= len(palette)
    ):
        raise ValueError("Recipe returned invalid material assignments")
    changes = assignments != original.properties
    if not changes.any() or np.any(changes & ~np.isin(original.properties, fallback)):
        raise ValueError("Recipe must change only explicitly declared fallback faces")
    if np.any(changes & np.isin(assignments, fallback)):
        raise ValueError("A changed face still uses a fallback slot")

    before = Counter(original.properties.tolist())
    after = Counter(assignments.tolist())
    transfers = Counter(zip(original.properties[changes].tolist(), assignments[changes].tolist()))
    report = {
        "source_3mf": {"path": recipe["SOURCE_3MF"], "sha256": digest(source_3mf)},
        "source_blender": {"path": recipe["SOURCE_BLEND"], "sha256": digest(source_blend)},
        "triangle_count": len(assignments),
        "vertex_count": len(original.vertex_coordinates),
        "recolored_triangles": int(changes.sum()),
        "fallback_triangles_before": sum(before[index] for index in fallback),
        "fallback_triangles_after": sum(after[index] for index in fallback),
        "materials": [
            {"index": index, "name": name, "srgb": rgb[:7].upper(), "fallback": index in fallback,
             "triangles_before": before[index], "triangles_after": after[index]}
            for index, (name, rgb) in enumerate(palette)
        ],
        "transfers": [
            {"from": previous, "to": current, "triangles": count}
            for (previous, current), count in sorted(transfers.items())
        ],
    }

    with tempfile.TemporaryDirectory(prefix="taiwan-extend-color-") as scratch:
        output = Path(scratch)
        model_path = output / "model.3mf"
        original.write(model_path, assignments, changes, extra)
        rebuilt = Exchange(model_path)
        if (
            rebuilt.vertex_coordinates != original.vertex_coordinates
            or not np.array_equal(rebuilt.indices, original.indices)
            or not np.array_equal(rebuilt.properties, assignments)
            or rebuilt.colors != palette
        ):
            raise ValueError("Published 3MF changed mesh geometry or did not retain the assigned colors")
        report["3mf_coordinates_face_order_and_materials_verified"] = True
        np.savez(output / "faces.npz", triangles=original.triangles, assignments=assignments)
        write_json(output / "palette.json", [(name, rgb[:7]) for name, rgb in palette])
        views = {"coordinate_tolerance": 1e-5}
        if "FRONT_DIRECTION" in recipe:
            views["front"] = recipe["FRONT_DIRECTION"]
        write_json(output / "views.json", views)
        script = Path(__file__).with_name("render_colored_model.py")
        subprocess.run([
            blender, "--background", "--disable-autoexec", str(source_blend), "-t", "3",
            "--python-exit-code", "1", "--python", str(script), "--", str(output), engine,
        ], check=True, cwd=output)
        report["blender_mesh_and_materials_verified"] = True
        write_json(output / "materials.json", report)

        files = ["model.3mf", "scene.blend", "materials.json"]
        (output / "previews").mkdir()
        for view in ("front", "rear", "elevation"):
            name = f"previews/{view}.webp"
            with Image.open(output / f"{view}.png") as image:
                if image.size != (640, 480):
                    raise ValueError("Expected a 640 × 480 preview")
                image.save(output / name, "WEBP", lossless=True)
            files.append(name)

        (target / "previews").mkdir(exist_ok=True)
        for name in files:
            (target / name).write_bytes((output / name).read_bytes())
        files.extend(["colors.py", "README.md"])
        manifest = "".join(f"{digest(target / name)}  {name}\n" for name in sorted(files))
        (target / "SHA256SUMS").write_text(manifest, encoding="utf-8")

    print(
        f"{package.name}: {report['recolored_triangles']:,} faces recolored, "
        f"{report['fallback_triangles_after']:,} fallback faces remain",
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packages", nargs="+", type=Path)
    parser.add_argument("--blender", default="blender")
    parser.add_argument("--engine", choices=("workbench", "cycles"), default="workbench")
    args = parser.parse_args()
    for package in args.packages:
        build(package.resolve(), args.blender, args.engine)


if __name__ == "__main__":
    main()
