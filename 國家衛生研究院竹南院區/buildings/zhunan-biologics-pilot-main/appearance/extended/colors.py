"""Continue the pilot plant's observed pale facade onto modeled surfaces."""

import numpy as np

SOURCE_3MF = "appearance/nhribio-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("estimated_roof_surface", "#929993"),)
FRONT_DIRECTION = (0.75, -1.5, 0.75)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    fallback = materials == 0

    def box(x0, x1, y0, y1, z0, z1):
        return (
            np.all(lower >= (x0 - 0.005, y0 - 0.005, z0 - 0.005), axis=1)
            & np.all(upper <= (x1 + 0.005, y1 + 0.005, z1 + 0.005), axis=1)
        )

    # The broad rear and side walls continue the pale primary structure.
    building = fallback & (upper[:, 2] > 3.001)
    extended = materials.copy()
    extended[building] = 1

    # These modeled low-wing panes and mullions have matching front geometry.
    for sill in (6, 19):
        panes = box(58.2, 58.2, -49, 5, sill, sill + 9.8)
        extended[building & panes] = 2
        for center in range(-45, 3, 8):
            mullion = box(58.15, 59.95, center - 0.5, center + 0.5, sill, sill + 9.8)
            extended[building & mullion] = 3

    # Match stone returns to the long-side piers. Keep the mixed recess backs.
    for center in (-49, -29, -9, 11, 31, 51):
        returns = box(-44, -43.15, center - 7.15, center + 7.15, 5, 17)
        backs = np.all(np.abs(triangles[:, :, 0] + 43.15) < 0.005, axis=1)
        extended[building & returns & ~backs] = 4
        extended[building & returns & backs] = 0

    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = (normal[:, 2] > 0) & (upper[:, 2] - lower[:, 2] < 0.005)
    roof = np.any(np.abs(upper[:, 2, None] - (31.8, 81.8, 84.4)) < 0.005, axis=1)
    extended[building & upward & roof] = 5
    return extended
