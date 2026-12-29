"""Extend the published Presidential Office palette over the exterior wings."""

import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (5,)
FRONT_DIRECTION = (0.56, -1.0, 0.65)


def classify(triangles, materials):
    colors = materials.copy()
    pending = materials == FALLBACK_MATERIALS[0]
    x, y, z = triangles.transpose(2, 0, 1)
    low = z.min(axis=1)
    high = z.max(axis=1)
    abs_x = np.abs(x)
    abs_y = np.abs(y)
    normal = np.cross(
        triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]
    )
    eps = 0.001

    def close(values, level):
        return (np.abs(values - level) < eps).all(axis=1)

    def on_either_plane(values, level):
        return close(values, level) | close(values, -level)

    def beyond_either_side(values, level):
        return (values.min(axis=1) >= level) | (values.max(axis=1) <= -level)

    side_walls = on_either_plane(x, 70) | on_either_plane(x, 70.5)
    rear_walls = close(y, 42.5) | close(y, 43.5)
    side_corners = on_either_plane(y, 25.5) & beyond_either_side(x, 53.5 - eps)
    court_walls = (
        (on_either_plane(x, 54) | on_either_plane(x, 8.5))
        & (abs_y.max(axis=1) <= 26.5 + eps)
    ) | (on_either_plane(y, 26.5) & (abs_x.max(axis=1) <= 54 + eps))
    central_shaft = (
        (on_either_plane(x, 5.25) | close(y, -28.5))
        & (y.min(axis=1) >= -40.5 - eps)
        & (y.max(axis=1) <= -28.5 + eps)
        & (abs_x.max(axis=1) <= 5.25 + eps)
        & (low >= 32 - eps)
        & (high <= 53.4 + eps)
    )
    walls = (
        (side_walls | rear_walls | side_corners | court_walls)
        & (low >= 3 - eps)
        & (high <= 33 + eps)
    )
    colors[pending & (walls | central_shaft)] = 0

    # First-floor stonework, raised molding bands and the rear porch's pilasters.
    bands = np.zeros(len(materials), dtype=bool)
    for level in (6.5, 8, 17, 24, 27.8):
        on_band = (low >= level - 0.325 - eps) & (high <= level + 0.325 + eps)
        bands |= on_band & (
            (y.min(axis=1) >= 42.499) | beyond_either_side(x, 69.999)
        )
    for level in (6.4, 8.1, 10, 22.4, 24.2, 29.1, 31.8):
        on_band = (low >= level - 0.375 - eps) & (high <= level + 0.375 + eps)
        bands |= on_band & beyond_either_side(x, 53.149) & beyond_either_side(y, 25.149)
    rear_relief = (
        (y.min(axis=1) >= 42.499)
        & beyond_either_side(x, 15)
        & (low >= 6 - eps)
        & (high <= 28.2 + eps)
        & (
            (y.max(axis=1) <= 43.626)
            & (y.max(axis=1) >= 43.099)
            | (close(y, 44.55) & beyond_either_side(x, 68.34))
        )
    )
    eaves = (low >= 28.2 - eps) & (high <= 29.3 + eps) & (
        beyond_either_side(x, 53.699) | beyond_either_side(y, 26.199)
    )
    pale_stone = (walls & (high <= 8.33)) | bands | rear_relief | eaves
    colors[pending & pale_stone] = 1

    recess_backs = (
        close(y, 41.45) & (abs_x.max(axis=1) <= 53.101)
        | on_either_plane(x, 69.05) & (abs_y.max(axis=1) <= 26.201)
    )
    colors[pending & recess_backs & (low >= 8.199) & (high <= 23.751)] = 2

    # The original gray-green surfaces are low-pitched wing roofs. Extend only
    # onto complete triangles on the matching slopes, including their court sides.
    side_slope = 32.35 - np.abs(abs_x - 62) * 3.2 / 8.35
    front_rear_slope = 32.35 - np.abs(abs_y - 34.5) * 3.2 / 8.35
    same_side_roof = close(z - side_slope, 0) & (abs_y.max(axis=1) <= 25.501)
    same_side_roof &= np.isclose(np.abs(normal[:, 0]), normal[:, 2] * 3.2 / 8.35, rtol=0.001)
    same_wing_roof = close(z - front_rear_slope, 0) & (abs_x.max(axis=1) <= 53.501)
    same_wing_roof &= np.isclose(np.abs(normal[:, 1]), normal[:, 2] * 3.2 / 8.35, rtol=0.001)
    roof = (same_side_roof | same_wing_roof) & (normal[:, 2] > 0) & (low >= 29.149)
    colors[pending & roof] = 3
    return colors
