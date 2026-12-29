"""Extend the published Deyue Tower colors around the same tower shaft."""

import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (4,)
FRONT_DIRECTION = (0.56, -1.0, 0.65)


def classify(triangles, materials):
    colors = materials.copy()
    pending = materials == FALLBACK_MATERIALS[0]
    x, y, z = triangles.transpose(2, 0, 1)
    abs_x, abs_y = np.abs(x), np.abs(y)
    low = z.min(axis=1)
    high = z.max(axis=1)
    eps = 0.001

    def close(values, level):
        return (np.abs(values - level) < eps).all(axis=1)

    def on_either_plane(values, level):
        return close(values, level) | close(values, -level)

    def beyond_either_side(values, level):
        return (values.min(axis=1) >= level) | (values.max(axis=1) <= -level)

    side_shaft = on_either_plane(x, 21.5) & (abs_y.max(axis=1) <= 20 + eps)
    rear_shaft = close(y, 20) & (abs_x.max(axis=1) <= 21.5 + eps)
    shaft = (side_shaft | rear_shaft) & (low >= 12.1 - eps) & (high <= 132 + eps)
    colors[pending & shaft] = 5

    pilasters = (
        beyond_either_side(x, 18.4 - eps)
        & (abs_x.max(axis=1) <= 21.6 + eps)
        & beyond_either_side(y, 16.95 - eps)
        & (abs_y.max(axis=1) <= 20.05 + eps)
        & (low >= 14.95 - eps)
        & (high <= 130)
    )
    trim = pilasters.copy()
    for level, thickness in ((14, 2.2), (17, 1.1), (92, 1.8), (94, 1), (130, 2.3)):
        trim |= (low >= level - thickness / 2 - eps) & (high <= level + thickness / 2 + eps)

    plinth_courses = (
        (low >= 4 - eps)
        & (high <= 12.1 + eps)
        & (abs_x.max(axis=1) <= 23.5 + eps)
        & (abs_y.max(axis=1) <= 22 + eps)
    )
    crown = (low >= 132 - eps) & (
        beyond_either_side(x, 21.5 - eps) | beyond_either_side(y, 20.5 - eps)
    )
    opening_frames = (
        (on_either_plane(y, 21.3) & (abs_x.max(axis=1) <= 14.6 + eps))
        | (on_either_plane(x, 21.3) & (abs_y.max(axis=1) <= 14.6 + eps))
    ) & (low >= 46.3 - eps) & (high <= 116.7 + eps)
    colors[pending & (trim | plinth_courses | crown | opening_frames)] = 1

    normal = np.cross(
        triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]
    )
    soffit = close(z, 132) & (normal[:, 2] < 0)
    colors[pending & soffit] = 2
    shaft_recesses = (
        (on_either_plane(y, 19.4) | on_either_plane(y, 19))
        & (abs_x.max(axis=1) <= 14.6 + eps)
    ) | (
        (on_either_plane(x, 19.4) | on_either_plane(x, 19))
        & (abs_y.max(axis=1) <= 14.6 + eps)
    )
    crown_recesses = on_either_plane(x, 22.85) | on_either_plane(y, 22.85)
    shade = (
        shaft_recesses & (low >= 46.3 - eps) & (high <= 116.7 + eps)
        | crown_recesses & (low >= 142.45 - eps) & (high <= 144.55 + eps)
    )
    colors[pending & shade] = 3
    return colors
