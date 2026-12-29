"""Extend the contractor-photo palette onto the modeled dormitory massing."""

import numpy as np

SOURCE_3MF = "appearance/nhridorm2-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("estimated_roof_surface", "#89847A"),)
FRONT_DIRECTION = (0.75, -1.5, 0.75)

PROJECTING_BAYS = (
    (-54, 24), (-45, 24), (-36, 44), (-27, 44), (-18, 71), (-9, 71),
    (18, 77), (27, 77), (36, 46), (45, 46), (54, 25), (63, 25),
)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    fallback = materials == 0
    building = fallback & (upper[:, 2] > 3.001)

    extended = materials.copy()
    # Continue the warm ivory of the exposed residential block and end piers.
    extended[building] = 1
    for center, height in PROJECTING_BAYS:
        bay = (
            (lower[:, 0] >= center - 4.505)
            & (upper[:, 0] <= center + 4.505)
            & (upper[:, 1] <= -7.795)
            & (upper[:, 2] <= height + 3.005)
        )
        # Side returns and reveals belong to the same gray-beige bay shell.
        extended[building & bay] = 2

    # Distinguish upward coplanar roof slabs from horizontal recess sills.
    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = (normal[:, 2] > 0) & (upper[:, 2] - lower[:, 2] < 0.005)
    roof_levels = (27, 28, 47, 49, 67.8, 74, 74.3, 75, 76.25, 76.3, 80)
    roof = np.any(np.abs(upper[:, 2, None] - roof_levels) < 0.005, axis=1)
    extended[building & upward & roof] = 6
    return extended
