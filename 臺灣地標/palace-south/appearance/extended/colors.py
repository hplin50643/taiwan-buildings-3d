"""Identify material surfaces on the original Palace Museum Southern Branch sweeps."""

import ast
from pathlib import Path

import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (5,)
FRONT_DIRECTION = (0.56, -1.0, 0.65)


def source_paths():
    """Use the original model's path interpolation and path control points."""
    source = Path(__file__).resolve().parents[2] / "build_model.py"
    definitions = ast.parse(source.read_text(encoding="utf-8")).body
    use = []
    for statement in definitions:
        if isinstance(statement, ast.FunctionDef) and statement.name == "sample_path":
            use.append(statement)
        if isinstance(statement, ast.Assign) and isinstance(statement.targets[0], ast.Name):
            if statement.targets[0].id in {"ink_path", "glass_path"}:
                use.append(statement)
    scope = {"np": np}
    exec(compile(ast.Module(body=use, type_ignores=[]), str(source), "exec"), scope)
    return scope["ink_path"], scope["glass_path"]


def skin(path, include_roof):
    """Yield the existing sweep's triangulated side or roof surface panels."""
    xy = path[:, :2]
    adjacent = np.vstack((xy[1] - xy[0], xy[2:] - xy[:-2], xy[-1] - xy[-2]))
    directions = adjacent / np.linalg.norm(adjacent, axis=1)[:, None]
    outward = directions[:, [1, 0]] * [-1, 1]
    section = np.linspace(1, -1, 9)
    offsets = np.r_[-1, 1, section * 0.94]
    points = xy[:, None, :] + (
        outward[:, None, :] * path[:, 2, None, None] * offsets[None, :, None]
    )
    heights = np.c_[
        np.full((len(path), 2), 2.8),
        path[:, 3, None] - 1.4 * section[None, :] ** 2,
    ]
    rings = np.concatenate((points, heights[:, :, None]), axis=2)
    panels = list(zip(range(2, 10), range(3, 11))) if include_roof else [(1, 2), (10, 0)]
    for j in range(len(path) - 1):
        horizontal_outward = (outward[j] + outward[j + 1]) * 0.5
        for a, b in panels:
            aa, ab = rings[j, [a, b]]
            ba, bb = rings[j + 1, [a, b]]
            wanted = [0, 0, 1] if include_roof else (*horizontal_outward, 0)
            if a == 10:
                wanted = -np.asarray(wanted)
            for points_on_face in (np.array([aa, ab, bb]), np.array([aa, bb, ba])):
                normal = np.cross(points_on_face[1] - points_on_face[0], points_on_face[2] - points_on_face[0])
                if np.dot(normal, wanted) < 0:
                    points_on_face = points_on_face[[0, 2, 1]]
                yield points_on_face


def match_panels(triangles, normals, candidate, panels):
    """Select complete original faces contained in a corresponding skin panel."""
    tolerance = 0.016
    selected = np.zeros(len(triangles), dtype=bool)
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    for panel in panels:
        origin, first, second = panel
        u, v = first - origin, second - origin
        cross = np.cross(u, v)
        length = np.linalg.norm(cross)
        panel_normal = cross / length
        in_box = (
            (lo >= panel.min(axis=0) - tolerance).all(axis=1)
            & (hi <= panel.max(axis=0) + tolerance).all(axis=1)
        )
        ids = np.flatnonzero(candidate & ~selected & in_box)
        if not len(ids):
            continue
        displacement = triangles[ids] - origin
        plane_distance = np.abs(displacement @ panel_normal)
        same_normal = (normals[ids] @ panel_normal) > 0.97
        local_u = np.cross(displacement, v) @ panel_normal / length
        local_v = np.cross(u, displacement) @ panel_normal / length
        good = (plane_distance <= tolerance).all(axis=1) & same_normal
        # Compare the projected distance to all three sides in millimeters.
        good &= (local_u * length >= -tolerance * np.linalg.norm(v)).all(axis=1)
        good &= (local_v * length >= -tolerance * np.linalg.norm(u)).all(axis=1)
        good &= ((local_u + local_v - 1) * length <= tolerance * np.linalg.norm(v - u)).all(axis=1)
        selected[ids[good]] = True
    return selected


def classify(triangles, materials):
    colors = materials.copy()
    pending = materials == FALLBACK_MATERIALS[0]
    cross = np.cross(
        triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]
    )
    normals = cross / np.linalg.norm(cross, axis=1, keepdims=True)
    # The display base and bridge support are outside the reconstructed skins.
    available = pending & (triangles[:, :, 2].max(axis=1) > 3.02)
    ink, glass = source_paths()
    ink_panels = list(skin(ink, False)) + list(skin(ink, True))
    ink_skin = match_panels(triangles, normals, available, ink_panels)
    colors[ink_skin] = 0
    available &= ~ink_skin

    glass_skin = match_panels(triangles, normals, available, skin(glass, False))
    colors[glass_skin] = 2
    colors[match_panels(triangles, normals, available & ~glass_skin, skin(glass, True))] = 3
    return colors
