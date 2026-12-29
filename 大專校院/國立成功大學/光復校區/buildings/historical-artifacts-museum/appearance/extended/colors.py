"""Use the observed brick and gray tile materials on the rest of the model."""

import numpy as np

SOURCE_3MF = "appearance/artifact-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
FRONT_DIRECTION = (-1.55, -2.3, 1.65)


def classify(triangles, materials):
    colors = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    eps = 0.0003
    unknown = materials == 0
    above_base = low[:, 2] >= 3 - eps
    right_wall = np.all(np.abs(x - 32.5) < eps, axis=1)
    rear_wall = np.all(np.abs(y - 69) < eps, axis=1)
    colors[unknown & above_base & (right_wall | rear_wall)] = 1

    for center in (-65, -42, -22, -2, 18, 38, 66):
        pilaster = (low[:, 0] >= 32.05 - eps) & (high[:, 0] <= 33.55 + eps)
        pilaster &= (low[:, 1] >= center - 1.5 - eps) & (high[:, 1] <= center + 1.5 + eps)
        colors[unknown & above_base & pilaster & (high[:, 2] <= 26.2 + eps)] = 1
    for center in (-52, -32, -12, 8, 28, 48):
        opening = (low[:, 1] >= center - 3.85 - eps) & (high[:, 1] <= center + 3.85 + eps)
        opening &= (low[:, 0] >= 31.5 - eps) & (high[:, 0] <= 32.5 + eps)
        opening &= (low[:, 2] >= 8 - eps) & (high[:, 2] <= 21.5 + eps)
        colors[unknown & opening] = 3
        colors[unknown & opening & np.all(np.abs(x - 31.5) < eps, axis=1)] = 4

        sill = (low[:, 1] >= center - 4.6 - eps) & (high[:, 1] <= center + 4.6 + eps)
        sill &= (low[:, 0] >= 32.25 - eps) & (high[:, 0] <= 33.75 + eps)
        sill &= (low[:, 2] >= 7.2 - eps) & (high[:, 2] <= 8.2 + eps)
        colors[unknown & sill] = 2

    eave = (low[:, 2] >= 25.3 - eps) & (high[:, 2] <= 27.1 + eps)
    colors[unknown & eave] = 2
    normal_z = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])[:, 2]
    roof = (low[:, 2] >= 26.7 - eps) & (high[:, 2] <= 37.3 + eps) & (normal_z > 0)
    colors[unknown & roof] = 5
    return colors
