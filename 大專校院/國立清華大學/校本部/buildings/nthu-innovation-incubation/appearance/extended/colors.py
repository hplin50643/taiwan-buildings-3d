"""Extend the incubator brick, curtain wall, shading, and rooftop finishes."""
import numpy as np

SOURCE_3MF = "appearance/nthu-innovation-incubation-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("estimated_pale_silver_vertical_fins", "#BFBEAF"),
    ("estimated_muted_blue_gray_glazing", "#677F85"),
    ("estimated_green_roof_canopy", "#788766"),
    ("estimated_roof_service_surface", "#99988E"),
)
FRONT_DIRECTION = (1.2, -1.8, 1.1)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    building = (materials == 0) & (upper[:, 2] > 3.001)
    result = materials.copy()
    result[building] = 1

    def plane(axis, value):
        return (abs(lower[:, axis] - value) < 0.003) & (abs(upper[:, axis] - value) < 0.003)

    def level(bottom, top):
        return (lower[:, 2] >= bottom - 0.003) & (upper[:, 2] <= top + 0.003)

    # Recessed windows and the separate projecting grids are present in the original mesh.
    high_grid = (lower[:, 1] >= 13.747) & (upper[:, 1] <= 18.253) & level(40.99, 97.71)
    high_grid &= (lower[:, 0] >= -59.003) & (upper[:, 0] <= 59.003)
    result[building & high_grid] = 2
    result[building & high_grid & plane(1, 18)] = 4
    for height in (42, 52, 62, 72, 82, 92):
        interval = level(height, height + 6.5)
        result[building & interval & (lower[:, 1] >= 47.997) & (upper[:, 1] > 48.003)] = 3
        result[building & interval & plane(1, 46)] = 4

    result[building & level(15, 35) & (lower[:, 1] >= 47.997) & (upper[:, 1] > 48.003)] = 3
    result[building & (level(15, 35) | level(5, 11)) & (plane(1, 46) | plane(1, 46.5))] = 4
    result[building & (np.max(np.abs(triangles[:, :, 0]), axis=1) > 63.003) & (upper[:, 1] < -22.99) & level(15, 33)] = 3

    sloped_glass = (upper[:, 1] <= -47.997) & level(14, 36) & (normal[:, 1] < 0)
    result[building & sloped_glass] = 4
    low_fascia = (upper[:, 1] <= -16.997) & level(35, 37.2)
    result[building & low_fascia] = 2
    result[building & low_fascia & plane(2, 37.2) & (normal[:, 2] > 0)] = 5
    result[building & plane(2, 103) & (normal[:, 2] > 0)] = 6
    return result
