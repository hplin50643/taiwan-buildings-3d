"""Extend the documented exterior materials across R1, R2 and their crossing."""

import numpy as np

SOURCE_3MF = "appearance/nhrir12-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("roof_finish_inferred", "#929B99"),
    ("display_plinth", "#92958E"),
)
FRONT_DIRECTION = (1.0, -2.35, 1.45)

CLADDING = 1
SANDSTONE = 4
ROOF = 5
PLINTH = 6
TOLERANCE = 0.003


def classify(triangles, materials):
    colors = materials.copy()
    fallback = np.isin(materials, FALLBACK_MATERIALS)
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])

    def within(axis, lower, upper):
        return (low[:, axis] >= lower - TOLERANCE) & (high[:, axis] <= upper + TOLERANCE)

    def on_plane(axis, coordinate):
        return np.all(abs(triangles[:, :, axis] - coordinate) < TOLERANCE, axis=1)

    def paint(mask, material):
        colors[fallback & mask] = material

    paint(fallback, CLADDING)
    paint(high[:, 2] <= 3 + TOLERANCE, PLINTH)
    roof_levels = (44.0, 50.3, 53.5, 54.05, 57.6, 60.4)
    roof = np.logical_or.reduce([on_plane(2, level) for level in roof_levels])
    paint(roof & (normals[:, 2] > 0), ROOF)

    paint(within(0, -4.25, 4.25) & within(1, -33.95, -29.95) & within(2, 3, 4.2), SANDSTONE)
    return colors
