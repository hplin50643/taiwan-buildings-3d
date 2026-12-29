"""Extend the published Fort San Domingo finishes onto the rear and sides."""

import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (4,)
FRONT_DIRECTION = (0.56, -1.0, 0.65)


def classify(triangles, materials):
    colors = materials.copy()
    pending = materials == FALLBACK_MATERIALS[0]
    x, y, z = triangles.transpose(2, 0, 1)
    abs_x = np.abs(x)
    low = z.min(axis=1)
    high = z.max(axis=1)
    eps = 0.001

    def close(values, level):
        return (np.abs(values - level) < eps).all(axis=1)

    main_side = close(x, 46) | close(x, -46)
    rear_wall = close(y, 56)
    rear_window_returns = (y.min(axis=1) >= 54.9 - eps) & (y.max(axis=1) <= 56 + eps)
    rear_window_returns &= (low >= 22 - eps) & (high <= 44.5 + eps)
    rear_window_returns &= abs_x.max(axis=1) <= 24.75 + eps
    rear_window_returns &= ~close(y, 54.9)
    plaster = rear_wall | rear_window_returns | (main_side & (y.min(axis=1) >= -36 - eps))
    colors[pending & plaster] = 0

    # Leave any triangle that crosses the plaster/brick junction at y = -36.
    side_apron = main_side & (y.max(axis=1) <= -36 + eps) & (high <= 33.1 + eps)
    northeast_turret = (x.min(axis=1) >= 37.999) & (x.max(axis=1) <= 54.001)
    northeast_turret &= (y.min(axis=1) >= 47.999) & (y.max(axis=1) <= 64.001)
    turret_brick = northeast_turret & (low >= 53.999) & (high <= 72.851)
    turret_recesses = close(x, 53.25) | close(y, 63.25)
    colors[pending & (side_apron | (turret_brick & ~turret_recesses))] = 1

    east_turret_coping = (x.min(axis=1) >= 36.999) & (x.max(axis=1) <= 55.001)
    east_turret_coping &= (y.min(axis=1) >= 46.999) & (y.max(axis=1) <= 65.001)
    east_turret_coping &= (low >= 72.849) & (high <= 74.151)
    base_courses = (low >= 3.099) & (high <= 5.101) & (
        close(y, 57) | close(x, 47) | close(x, -47)
    )
    rear_coping = (y.min(axis=1) >= 53.049) & (y.max(axis=1) <= 56.951)
    rear_coping &= (low >= 63.974) & (high <= 65.126)
    colors[pending & (east_turret_coping | base_courses | rear_coping)] = 2

    colors[pending & (close(y, 54.9) & (low >= 22 - eps) & (high <= 44.5 + eps))] = 3
    colors[pending & turret_brick & turret_recesses] = 3
    return colors
