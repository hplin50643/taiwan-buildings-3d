"""Extend brick and roof colors around the existing museum mass."""

import numpy as np

SOURCE_3MF = "appearance/museum-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_portico_flat_coping", "#918675"),)
FRONT_DIRECTION = (1.5, -2.3, 1.55)


def classify(triangles, materials):
    colors = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    eps = 0.0004
    unknown = materials == 0
    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    side = np.all(np.abs(np.abs(x) - 70) < eps, axis=1)
    rear = np.all(np.abs(y - 21.5) < eps, axis=1)
    colors[unknown & (side | rear) & (low[:, 2] >= 2.8 - eps)] = 1

    central_returns = (
        (high[:, 2] <= 35.7 + eps) & (low[:, 2] >= 22.5 - eps)
        & np.all(np.abs(np.abs(x) - 14) < eps, axis=1)
    )
    portico_returns = (
        (high[:, 2] <= 21.7 + eps) & (low[:, 2] >= 2.8 - eps)
        & np.all(np.abs(np.abs(x) - 14.5) < eps, axis=1)
    )
    central_gable_back = np.all(np.abs(y + 13) < eps, axis=1) & (low[:, 2] >= 35.5 - eps)
    colors[unknown & (central_returns | portico_returns | central_gable_back)] = 1

    roof = (low[:, 2] >= 31.4 - eps) & (high[:, 2] <= 38.4 + eps) & (normal[:, 2] > 0)
    colors[unknown & roof] = 5
    eave_underside = np.all(np.abs(z - 31.4) < eps, axis=1) & (normal[:, 2] < 0)
    colors[unknown & eave_underside] = 2
    colors[unknown & np.all(np.abs(z - 22.5) < eps, axis=1) & (high[:, 1] <= -15 + eps)] = 7
    return colors
