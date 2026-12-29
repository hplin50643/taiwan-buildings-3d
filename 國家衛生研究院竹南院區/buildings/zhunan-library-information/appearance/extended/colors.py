"""Extend the library stone, glazing and fascia to the less visible elevations."""

import numpy as np

SOURCE_3MF = "appearance/nhrilib-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("roof_finish_inferred", "#939D9B"),
    ("display_plinth", "#90948B"),
)
FRONT_DIRECTION = (1.35, -2.25, 1.4)

STONE = 1
FASCIA = 2
SANDSTONE = 3
GLAZING = 4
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

    paint(fallback, STONE)
    paint(high[:, 2] <= 3 + TOLERANCE, PLINTH)
    roof = np.logical_or.reduce([on_plane(2, level) for level in (32.8, 34.8, 43.8, 63.8)])
    paint(roof & (normals[:, 2] > 0), ROOF)

    # Continue the fascia around the corners of the same front volume.
    front_end = (on_plane(0, -62) | on_plane(0, 70)) & within(1, -34.5, 2.5)
    paint(front_end & within(2, 24, 34.8), FASCIA)
    # The original side windows are cut into the low wing's eastern face.
    back_wall = on_plane(0, 70.1 - 1.7 / 2)
    for y in (-19, -11, -3, 5, 13, 21):
        paint(back_wall & within(1, y - 2.5, y + 2.5) & within(2, 12, 15.5), GLAZING)
    terrace = within(0, 22, 66) & within(1, -45, -33) & on_plane(2, 12)
    paint(terrace & (normals[:, 2] > 0), SANDSTONE)
    return colors
