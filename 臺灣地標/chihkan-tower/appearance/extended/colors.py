"""Extend Chihkan Tower colors over structurally identified side and rear faces."""

import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (7,)
EXTRA_MATERIALS = (("Sea God Temple lower wall brick and mortar", "#9F6E57"),)
FRONT_DIRECTION = (0.56, -1.0, 0.65)


def classify(triangles, materials):
    colors = materials.copy()
    pending = materials == FALLBACK_MATERIALS[0]
    x, y, _ = triangles.transpose(2, 0, 1)
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    abs_x = np.abs(x)
    eps = 0.001

    def close(values, level):
        return (np.abs(values - level) < eps).all(axis=1)

    def height_between(low, high):
        return (lo[:, 2] >= low - eps) & (hi[:, 2] <= high + eps)

    side_base = close(x, 36) | close(x, -36)
    rear_base = close(y, 71.5)
    base_walls = (side_base | rear_base) & height_between(2.6, 15)
    terrace_rim = (close(x, 37.5) | close(x, -37.5) | close(y, 72.5))
    terrace_rim &= height_between(14.6, 16)
    colors[pending & (base_walls | terrace_rim)] = 4

    for center_y, width, depth in ((-29, 53, 42), (32, 49, 40)):
        lower_half_width = (width - 7) / 2
        lower_half_depth = (depth - 7) / 2
        upper_half_width = (width - 14) / 2
        upper_half_depth = (depth - 14) / 2
        lower_side_wall = close(x, lower_half_width) | close(x, -lower_half_width)
        lower_side_wall &= (np.abs(y - center_y).max(axis=1) <= lower_half_depth + eps)
        lower_back_wall = close(y, center_y + lower_half_depth)
        lower_back_wall &= abs_x.max(axis=1) <= lower_half_width + eps
        lower_wall = (lower_side_wall | lower_back_wall) & height_between(17, 31.8)
        colors[pending & lower_wall] = 8 if center_y == -29 else 4

        for direction in (-1, 1):
            lower_column_y = center_y + direction * (lower_half_depth + 0.4)
            for center_x in np.linspace(-lower_half_width + 1, lower_half_width - 1, 6):
                within_radius = np.hypot(x - center_x, y - lower_column_y).max(axis=1)
                plinth = (within_radius <= 1.101) & height_between(17.1, 18.2)
                lower_column = (within_radius <= 0.881) & height_between(17.1, 31.4)
                colors[pending & (plinth | lower_column)] = 4
                capital = (np.abs(x - center_x).max(axis=1) <= 1.176)
                capital &= np.abs(y - lower_column_y).max(axis=1) <= 0.751
                colors[pending & capital & height_between(29.8, 31.5)] = 2

            upper_column_y = center_y + direction * (upper_half_depth + 0.35)
            for center_x in np.linspace(-upper_half_width + 0.4, upper_half_width - 0.4, 6):
                within_radius = np.hypot(x - center_x, y - upper_column_y).max(axis=1)
                column = (within_radius <= 0.651) & height_between(34, 43.2)
                colors[pending & column] = 2

            window_recess = close(y, center_y + direction * (upper_half_depth - 0.025))
            window_recess &= abs_x.max(axis=1) <= upper_half_width + eps
            colors[pending & window_recess & height_between(36, 42)] = 3

        balcony_half_width = (width - 10) / 2
        balcony_half_depth = (depth - 10) / 2
        balcony_band = height_between(34.8, 36.75) & (
            (
                (close(x, balcony_half_width + 0.575) | close(x, -balcony_half_width - 0.575))
                & (np.abs(y - center_y).max(axis=1) <= (depth - 9) / 2 + eps)
            )
            | (
                (close(y, center_y - balcony_half_depth - 0.575)
                | close(y, center_y + balcony_half_depth + 0.575))
                & (abs_x.max(axis=1) <= (width - 9) / 2 + eps)
            )
        )
        colors[pending & balcony_band] = 5
    return colors
