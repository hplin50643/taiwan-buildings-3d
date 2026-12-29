"""Continue facade materials onto the wings and color the existing roof arrays."""

import numpy as np

SOURCE_3MF = "appearance/yuntay-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("roof_finish_inferred", "#8D938F"),
    ("existing_solar_array_bluegray_inferred", "#3C515E"),
)
FRONT_DIRECTION = (1.8, 1.8, 1.15)

STONE = 1
CORNICE = 2
TRIM = 3
GLAZING = 4
STEPS = 5
ROOF = 7
SOLAR_ARRAY = 8
TOLERANCE = 0.0002


def classify(triangles, materials):
    # The builder shifts the quarter-circle center to (-46, -46).
    points = triangles + np.array([46, 46, 0])
    colors = materials.copy()
    fallback = np.isin(materials, FALLBACK_MATERIALS)
    low = points.min(axis=1)
    high = points.max(axis=1)
    normals = np.cross(points[:, 1] - points[:, 0], points[:, 2] - points[:, 0])

    def within(axis, lower, upper):
        return (low[:, axis] >= lower - TOLERANCE) & (high[:, axis] <= upper + TOLERANCE)

    def on_plane(axis, coordinate):
        return np.all(abs(points[:, :, axis] - coordinate) < TOLERANCE, axis=1)

    def paint(mask, material):
        colors[fallback & mask] = material

    def recess(axis, coordinate, span_center, width, bottom, height):
        span_axis = 1 - axis
        paint(
            on_plane(axis, coordinate)
            & within(span_axis, span_center - width / 2, span_center + width / 2)
            & within(2, bottom, bottom + height),
            GLAZING,
        )

    paint(fallback, STONE)
    roof = np.logical_or.reduce([on_plane(2, level) for level in (31.1, 32.5, 32.6, 32.8, 33.9, 35.5)])
    paint(roof & (normals[:, 2] > 0), ROOF)
    # The geometry already contains three distinct sector-shaped arrays. Roof
    # triangles that meet them do not all lie in these height and angle ranges.
    angles = np.degrees(np.arctan2(points[:, :, 1], points[:, :, 0]))
    for start, end in ((10, 29), (31, 50), (52, 71)):
        angular_band = np.all((angles >= start - 0.001) & (angles <= end + 0.001), axis=1)
        paint(angular_band & within(2, 33.9, 34.7), SOLAR_ARRAY)

    # Glazing follows the backing planes of the street portal and of the
    # existing backstage openings. Its surrounding jambs remain stone.
    recess(1, -24 + 7 / 2, 64, 24, 4.2, 13.5)
    recess(1, -23.2 + 2 / 2, 64, 22, 24, 3.5)
    for x in (40, 49, 87):
        for z, height in ((6, 7.5), (21, 5.5)):
            recess(1, -23.1 + 2.4 / 2, x, 5.4, z, height)
    for y in (12, 26, 40, 54, 68, 82, 96):
        for z in (6, 21):
            recess(0, -14.1 + 2.3 / 2, y, 5.5, z, 6)
    for x in (55, 60, 65, 70, 75):
        paint(within(0, x - 0.45, x + 0.45) & within(1, -21.9, -20.1) & within(2, 4.5, 17), TRIM)
    paint(within(0, 52, 76) & within(1, -21.9, -20.1) & within(2, 13.5, 14.5), TRIM)
    paint(within(0, 51, 77) & within(1, -27.9, -23.4) & within(2, 2.7, 4.5), STEPS)
    paint(within(0, 49.5, 78.5) & within(1, -25.4, -21.4) & on_plane(2, 22.6), CORNICE)
    return colors
