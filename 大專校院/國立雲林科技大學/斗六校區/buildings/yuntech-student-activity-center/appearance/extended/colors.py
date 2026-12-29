"""Continue the two photographed facades around the ends and courtyard."""

import numpy as np

SOURCE_3MF = "appearance/student-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("flat_end_roof_finish_inferred", "#A1A6A0"),
    ("courtyard_concrete_inferred", "#B6B8AF"),
)
FRONT_DIRECTION = (0.9, 2.2, 1.1)

STONE = 1
GLAZING = 2
ROOF = 4
CONCRETE = 5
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

    def end_glazing(x, y, z, width, height):
        paint(on_plane(0, x) & within(1, y - width / 2, y + width / 2) & within(2, z, z + height), GLAZING)

    paint(fallback, STONE)
    flat_roof = on_plane(2, 14.2) | on_plane(2, 15.1) | on_plane(2, 18.1) | on_plane(2, 18.3)
    paint(flat_roof & (normals[:, 2] > 0), ROOF)
    court_floor = within(0, -26, 26) & within(2, 2.8, 15.6)
    paint(court_floor & (normals[:, 2] > 0) & (high[:, 2] - low[:, 2] < TOLERANCE), CONCRETE)

    # Fill the east and west gable ends of the existing glazed atrium separately
    # from the neighboring flat roofs and stone walls.
    upper_gallery_end = on_plane(0, -54) | on_plane(0, 54)
    paint(upper_gallery_end & within(1, -9.4, 9.4) & within(2, 18.1, 21.3), GLAZING)
    for z in (4.5, 8.7, 12):
        for y in (-14, -6, 2, 10):
            end_glazing(-69.1 + 2.4 / 2, y, z, 3.3, 2)
    for y in (-15, -5, 5, 15):
        end_glazing(69.55 - 2.5 / 2, y, 5.2, 3.5, 4)
    # The central drum is mostly stone in this simplified mesh. Only its
    # individually modeled front opening gets the glazing material.
    paint(on_plane(1, -21.55 + 2 / 2) & within(0, -1.35, 1.35) & within(2, 3.4, 6.4), GLAZING)
    return colors
