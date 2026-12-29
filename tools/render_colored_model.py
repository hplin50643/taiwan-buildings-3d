"""Blender-side geometry verification and rendering for color_existing_model.py."""

from collections import defaultdict, deque
from itertools import product
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector
import numpy as np


def triangle_key(points):
    return tuple(sorted(tuple(float(value) for value in point) for point in points))


def srgb_linear(channel):
    component = int(channel, 16) / 255
    return component / 12.92 if component <= 0.04045 else ((component + 0.055) / 1.055) ** 2.4


def match_faces(model, triangles, assignments, tolerance=0):
    # Preserve color on duplicate geometric faces only when their source assignment agrees.
    by_face = defaultdict(deque)
    for triangle, material in zip(triangles, assignments):
        by_face[triangle_key(triangle)].append(int(material))
    if tolerance and any(len(set(queue)) > 1 for queue in by_face.values()):
        raise ValueError("Coincident 3MF faces carry ambiguous materials")

    mesh = model.data
    world_faces = [
        [tuple(model.matrix_world @ mesh.vertices[i].co) for i in polygon.vertices]
        for polygon in mesh.polygons
    ]
    if tolerance and np.allclose(world_faces, triangles, atol=min(1e-8, tolerance), rtol=0):
        # Original Blender and 3MF exporters commonly keep the same vertex
        # order within each face. Verify every coordinate before using it.
        return assignments.tolist()
    scene_keys = list(map(triangle_key, world_faces))
    planned = [None] * len(scene_keys)
    unmatched = []
    for index, key in enumerate(scene_keys):
        matches = by_face.get(key)
        if matches:
            planned[index] = matches.popleft()
        else:
            unmatched.append(index)

    if unmatched:
        if not tolerance:
            raise ValueError("The Blender scene does not contain the same faces as the exchange mesh")

        def cell(key):
            return tuple(math.floor(value / tolerance) for value in np.mean(key, axis=0))

        # Decimal export may round some source vertices. Match only among
        # remaining faces and require a unique candidate with all vertices
        # inside the tolerance. A near-coincident face never wins by sort order.
        spatial = defaultdict(list)
        for key, matches in by_face.items():
            if matches:
                spatial[cell(key)].append(key)
        offsets = tuple(product((-1, 0, 1), repeat=3))
        for index in unmatched:
            key = scene_keys[index]
            x, y, z = cell(key)
            candidates = [
                candidate
                for dx, dy, dz in offsets
                for candidate in spatial.get((x + dx, y + dy, z + dz), ())
                if by_face[candidate] and np.allclose(key, candidate, atol=tolerance, rtol=0)
            ]
            if len(candidates) != 1:
                raise ValueError("Could not uniquely match a Blender face to the rounded 3MF coordinates")
            planned[index] = by_face[candidates[0]].popleft()
    if any(by_face.values()):
        raise ValueError("Some exchange mesh faces are missing from the Blender scene")
    return planned


def apply_materials(model, triangles, assignments, palette, tolerance=0):
    mesh = model.data
    planned = match_faces(model, triangles, assignments, tolerance)

    mesh.materials.clear()
    for name, rgb in palette:
        rgba = tuple(srgb_linear(rgb[start:start + 2]) for start in (1, 3, 5)) + (1.0,)
        material = bpy.data.materials.new(name)
        material.diffuse_color = rgba
        material.use_nodes = True
        shader = next(node for node in material.node_tree.nodes if node.type == "BSDF_PRINCIPLED")
        shader.inputs["Base Color"].default_value = rgba
        shader.inputs["Roughness"].default_value = 0.72
        mesh.materials.append(material)
    mesh.polygons.foreach_set("material_index", planned)
    mesh.update()
    if [face.material_index for face in mesh.polygons] != planned:
        raise ValueError("Blender did not retain the selected face materials")


def add_area(scene, center, span, name, direction, intensity, size, color):
    lamp = bpy.data.lights.new(name, "AREA")
    lamp.energy = intensity * span ** 2
    lamp.shape = "DISK"
    lamp.size = span * size
    lamp.color = color
    obj = bpy.data.objects.new(name, lamp)
    scene.collection.objects.link(obj)
    obj.location = center + Vector(direction) * span
    obj.rotation_euler = (center - obj.location).to_track_quat("-Z", "Y").to_euler()


def configure_renderer(scene, engine, center, span):
    scene.view_settings.view_transform = "Standard"
    scene.render.resolution_x = 640
    scene.render.resolution_y = 480
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    if engine == "workbench":
        scene.render.engine = "BLENDER_WORKBENCH"
        scene.display.shading.color_type = "MATERIAL"
        scene.display.shading.light = "STUDIO"
        return

    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 16
    scene.cycles.use_denoising = True
    scene.world.use_nodes = True
    background = next(node for node in scene.world.node_tree.nodes if node.type == "BACKGROUND")
    background.inputs["Color"].default_value = (0.16, 0.18, 0.22, 1.0)
    background.inputs["Strength"].default_value = 0.55
    add_area(scene, center, span, "Color preview key", (-1.1, -1.3, 1.8), 13.0, 1.2, (1.0, 0.94, 0.88))
    add_area(scene, center, span, "Color preview fill", (0.9, 1.2, 1.3), 9.0, 1.3, (0.89, 0.94, 1.0))


def place_camera(camera, corners, center, span, direction):
    camera.location = center + direction.normalized() * span * 3
    camera.rotation_euler = (center - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera.data.type = "ORTHO"
    camera.data.clip_end = span * 8
    rotation = camera.rotation_euler.to_matrix().transposed()
    projected = [rotation @ (point - center) for point in corners]
    width = max(point.x for point in projected) - min(point.x for point in projected)
    height = max(point.y for point in projected) - min(point.y for point in projected)
    camera.data.ortho_scale = max(width, height * 4 / 3) * 1.15


def main():
    folder, engine = sys.argv[sys.argv.index("--") + 1:]
    output = Path(folder)
    with np.load(output / "faces.npz") as data:
        triangles, assignments = data["triangles"], data["assignments"]
    palette = json.loads((output / "palette.json").read_text(encoding="utf-8"))
    scene = bpy.context.scene
    meshes = [obj for obj in scene.objects if obj.type == "MESH" and len(obj.data.polygons) == len(triangles)]
    if len(meshes) != 1 or scene.camera is None:
        raise ValueError("Expected the original printable mesh and preview camera")
    model = meshes[0]
    view_path = output / "views.json"
    views = json.loads(view_path.read_text(encoding="utf-8")) if view_path.exists() else {}
    apply_materials(model, triangles, assignments, palette, tolerance=views.get("coordinate_tolerance", 0))

    corners = [model.matrix_world @ Vector(point) for point in model.bound_box]
    center = sum(corners, Vector()) / len(corners)
    extent = [max(point[i] for point in corners) - min(point[i] for point in corners) for i in range(3)]
    span = max(extent)
    camera = scene.camera
    front = Vector(views["front"]).normalized() if "front" in views else (camera.location - center).normalized()
    rear = Vector((-front.x, -front.y, front.z))
    elevation = (
        Vector((0, math.copysign(1, front.y), 0))
        if abs(front.y) >= abs(front.x)
        else Vector((math.copysign(1, front.x), 0, 0))
    )
    configure_renderer(scene, engine, center, span)
    for name, direction in (("front", front), ("rear", rear), ("elevation", elevation)):
        place_camera(camera, corners, center, span, direction)
        scene.render.filepath = str(output / f"{name}.png")
        bpy.ops.render.render(write_still=True)

    place_camera(camera, corners, center, span, front)
    scene.render.image_settings.file_format = "WEBP"
    scene.render.filepath = "//previews/front.webp"
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(output / "scene.blend"), compress=True)


if __name__ == "__main__":
    main()
