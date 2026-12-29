"""Extend the facade materials to modeled side, rear and roof surfaces."""

import numpy as np

SOURCE_3MF = "appearance/library-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("terrace_and_roof_finish_inferred", "#A4A79D"),
    ("roof_skylight_inferred", "#81969D"),
)
FRONT_DIRECTION = (1.0, -2.4, 1.4)

STONE = 1
FRAME = 2
GLAZING = 3
ROOF = 6
SKYLIGHT = 7
TOLERANCE = 0.0002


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

    def recess(axis, coordinate, bay_center, width, bottom, height):
        span_axis = 1 - axis
        paint(
            on_plane(axis, coordinate)
            & within(span_axis, bay_center - width / 2, bay_center + width / 2)
            & within(2, bottom, bottom + height),
            GLAZING,
        )

    paint(fallback, STONE)
    # Retain the lighter stone on vertical walls and parapets. The roof finish
    # follows existing horizontal terrace, roof and light-well surfaces.
    levels = (28, 31, 36, 43, 44, 44.4, 44.5, 45.4, 47, 59.6, 62, 67, 70)
    roof = np.logical_or.reduce([on_plane(2, level) for level in levels])
    paint(roof & (normals[:, 2] > 0), ROOF)
    paint(within(0, -29, -19) & within(1, 11.7, 21.7) & within(2, 62.6, 66), SKYLIGHT)

    rear = 44 - 675 * 0.017
    for x in np.linspace(-54, 49, 18):
        for z, height in ((6, 5), (16, 4.2), (26, 4.2), (36, 4.2), (47.8, 4.5), (55.5, 4.3)):
            recess(1, rear + 0.12 - 2.2 / 2, x, 3.4, z, height)
    for x, direction in ((-66, 1), (57.59, -1)):
        recess(0, x + direction * 2.5 / 2, 21.5, 4.2, 5, 46.5)
        for y in (11, 31):
            for z in (7, 18, 29, 40, 55):
                recess(0, x + direction * 2.3 / 2, y, 3.4, z, 4.4)
    for y in (36, 25, 14, 3, -8, -19, -30):
        for z in (6, 19):
            recess(0, 69.06 - 2.4 / 2, y, 4.8, z, 7)
    for x in (51, 61):
        for z, height in ((5, 10), (21, 6)):
            recess(1, -32.6 + 2.2 / 2, x, 4.6, z, height)

    lobby = 44 - 5175 * 0.017
    recess(1, lobby - 0.15 + 2.5 / 2, 31, 21, 20, 20)
    recess(1, -49.25 + 2.7 / 2, 32, 12, 4.2, 11.5)
    frame_depth = within(1, lobby + 0.35, lobby + 1.55)
    for x in (23, 27, 31, 35, 39):
        paint(frame_depth & within(0, x - 0.5, x + 0.5) & within(2, 20, 40), FRAME)
    for z in (25, 30, 35):
        paint(frame_depth & within(0, 20.5, 41.5) & within(2, z, z + 1), FRAME)
    return colors
