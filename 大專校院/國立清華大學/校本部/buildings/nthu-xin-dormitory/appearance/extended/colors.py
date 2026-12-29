"""Continue Xin Dormitory's pale wall family and existing window colors."""

import numpy as np

SOURCE_3MF = "appearance/nthuxin-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("estimated_roof_surface", "#8A8586"),)
FRONT_DIRECTION = (-0.95, -1.8, 0.85)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    fallback = materials == 0

    def box(x0, x1, y0, y1, z0, z1):
        return (
            np.all(lower >= (x0 - 0.005, y0 - 0.005, z0 - 0.005), axis=1)
            & np.all(upper <= (x1 + 0.005, y1 + 0.005, z1 + 0.005), axis=1)
        )

    extended = materials.copy()
    building = fallback & (upper[:, 2] > 3.001)
    forecourt = box(-28, 28, -64, -30, 3, 6)
    extended[building & ~forecourt] = 2

    # Only the existing rectangular backs of shallow rear window cuts get glass.
    for sill in (42, 54, 66, 78, 90):
        for center in (-35, -17, 0, 17, 35):
            pane = box(center - 4, center + 4, 24.5, 24.5, sill, sill + 7)
            extended[fallback & pane] = 3

    # Wide gallery recesses mix several materials in the source and the old mesh.
    for center, y in ((-44, 8), (-18, 13), (13, 13), (45, 8)):
        for floor in range(12, 97, 12):
            gallery_back = box(center - 5.5, center + 5.5, y - 12.5, y - 12.5, floor, floor + 6)
            extended[fallback & gallery_back] = 0

    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = normal[:, 2] > 0
    flat = (upper[:, 2] - lower[:, 2]) < 0.005
    roof_levels = np.any(np.abs(upper[:, 2, None] - (101, 107)) <= 0.005, axis=1)
    gable = box(5.5, 20.5, -2, 28, 99, 105)
    extended[building & upward & ((flat & roof_levels) | gable)] = 4
    return extended
