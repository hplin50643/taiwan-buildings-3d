"""Continue the north-side cladding and recess materials across the building."""

import numpy as np

SOURCE_3MF = "appearance/nhriadmin-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("roof_finish_inferred", "#9DA39F"),
    ("display_plinth", "#90958F"),
)
FRONT_DIRECTION = (1.0, -2.2, 1.3)

CLADDING = 1
GLAZING = 3
ROOF = 4
PLINTH = 5
TOLERANCE = 0.003


def classify(triangles, materials):
    colors = materials.copy()
    fallback = np.isin(materials, FALLBACK_MATERIALS)
    x, y, z = triangles.transpose(2, 0, 1)
    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])

    def within(values, lower, upper):
        return np.all((values >= lower - TOLERANCE) & (values <= upper + TOLERANCE), axis=1)

    def on_plane(values, coordinate):
        return np.all(abs(values - coordinate) < TOLERANCE, axis=1)

    def paint(mask, material):
        colors[fallback & mask] = material

    paint(fallback, CLADDING)
    paint(z.max(axis=1) <= 2.4 + TOLERANCE, PLINTH)
    roof = within(z, 32, 42.75) & (normals[:, 2] > 0)
    paint(roof, ROOF)

    # The three wings differ in depth, spacing and orientation. Their rear
    # recesses have the same local coordinates as their modeled north recesses.
    for cx, cy, width, depth, height, angle, margin in (
        (-46, 2, 43, 23, 32, 0, 4),
        (-1, 2, 49, 24, 37, 0, 5),
        (46, -1.2, 43, 23, 33, -8, 4),
    ):
        a = np.deg2rad(angle)
        u = (x - cx) * np.cos(a) + (y - cy) * np.sin(a)
        v = -(x - cx) * np.sin(a) + (y - cy) * np.cos(a)
        count = max(4, round((width - 2 * margin) / 6.4))
        pitch = (width - 2 * margin) / count
        half_width = (pitch - 1.25) / 2
        backing_plane = on_plane(v, depth / 2 - 0.55)
        for column in range(count):
            center = -width / 2 + margin + pitch * (column + 0.5)
            bay = within(u, center - half_width, center + half_width)
            for bottom in (10, 16.1, 22.2, 28.3):
                if bottom + 4.5 < 2.4 + height - 2:
                    paint(backing_plane & bay & within(z, bottom, bottom + 4.5), GLAZING)

    west_backing = on_plane(x, -46 - 43 / 2 + 0.55)
    for center in (-2, 4, 10):
        bay = within(y, center - 1.55, center + 1.55)
        for bottom in (10, 16.1, 22.2):
            paint(west_backing & bay & within(z, bottom, bottom + 4), GLAZING)
    return colors
