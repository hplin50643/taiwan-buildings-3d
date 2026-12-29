"""Extend the oval library's tile and glazing to matching modeled surfaces."""

import numpy as np

SOURCE_3MF = "appearance/nuulib-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("estimated_roof_surface", "#7E8585"),)
FRONT_DIRECTION = (0.75, -1.5, 0.75)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    fallback = materials == 0

    def box(x0, x1, y0, y1, z0, z1):
        return (
            np.all(lower >= (x0 - 0.002, y0 - 0.002, z0 - 0.002), axis=1)
            & np.all(upper <= (x1 + 0.002, y1 + 0.002, z1 + 0.002), axis=1)
        )

    extended = materials.copy()
    podium = fallback & (upper[:, 2] > 3.001) & (upper[:, 2] <= 5.002)
    extended[podium] = 6
    body = fallback & (upper[:, 2] > 5.002) & (upper[:, 2] <= 51.402)
    extended[body] = 1

    ring = (lower[:, 2] >= 55.998) & (upper[:, 2] <= 58.002)
    supports = (lower[:, 2] >= 50.498) & (upper[:, 2] <= 56.002)
    extended[fallback & supports] = 6
    extended[fallback & ring] = 1

    tower = box(-50.75, -33.25, -34, -10, 3.55, 61.05)
    extended[fallback & tower] = 2

    # Match only the fully bounded recess-back plane of each original arc window.
    radial_rows = (
        (100, 2.7, ((47.9, 2.8), (21, 3.4), (29, 3.4), (37, 3.4))),
        (74, 3.7, ((10.6, 7.4),)),
    )
    fallback_ids = np.flatnonzero(fallback)
    xy = triangles[fallback_ids, :, :2].astype(np.float64)
    low_z = lower[fallback_ids, 2]
    high_z = upper[fallback_ids, 2]
    for count, width, rows in radial_rows:
        for angle in np.linspace(0, 2 * np.pi, count, endpoint=False):
            sine, cosine = np.sin(angle), np.cos(angle)
            outward = np.array((cosine / 62, sine / 31))
            outward /= np.linalg.norm(outward)
            tangent = np.array((-outward[1], outward[0]))
            local_xy = xy - (62 * cosine, 31 * sine)
            width_limit = 0.70 * 2 * np.pi / 100 * np.hypot(62 * sine, 31 * cosine)
            half_width = min(width, width_limit) / 2
            back = np.all(np.abs(local_xy @ outward + 0.8) <= 0.002, axis=1)
            opening = np.all(np.abs(local_xy @ tangent) <= half_width + 0.002, axis=1)
            for height, span in rows:
                level = (low_z >= height - span / 2 - 0.002) & (high_z <= height + span / 2 + 0.002)
                extended[fallback_ids[back & opening & level]] = 4

    upward = (normal[:, 2] > 0) & (upper[:, 2] - lower[:, 2] < 0.002)
    main_roof = np.abs(upper[:, 2] - 51.4) <= 0.002
    extended[fallback & upward & main_roof] = 6
    tower_roof = np.abs(upper[:, 2] - 61.05) <= 0.002
    extended[fallback & upward & tower_roof] = 8
    # The lower canopy is a separate thin feature with unresolved material.
    lower_canopy = box(-43.5, 45.5, -42, -34, 14.55, 16.05)
    extended[fallback & lower_canopy] = 0
    return extended
