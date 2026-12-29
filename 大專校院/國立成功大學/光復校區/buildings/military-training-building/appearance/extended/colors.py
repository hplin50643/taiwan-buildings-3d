"""Carry the observed ochre walls and pale corridor palette around the shell."""

import numpy as np

SOURCE_3MF = "appearance/military-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_low_hip_roof_gray", "#8C8880"),)
FRONT_DIRECTION = (1.65, -2.65, 1.55)


def classify(triangles, materials):
    colors = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    eps = 0.0003
    unknown = materials == 0
    rear = np.all(np.abs(y - 31) < eps, axis=1)
    short_end = np.all(np.abs(x - 66) < eps, axis=1)
    colors[unknown & (rear | short_end) & (low[:, 2] >= 3 - eps)] = 1

    for center in range(-55, 56, 11):
        opening = (low[:, 0] >= center - 3.75 - eps) & (high[:, 0] <= center + 3.75 + eps)
        opening &= (low[:, 1] >= 29.6 - eps) & (high[:, 1] <= 31 + eps)
        for lower, upper in ((6, 16), (23, 33)):
            rear_bay = opening & (low[:, 2] >= lower - eps) & (high[:, 2] <= upper + eps)
            colors[unknown & rear_bay] = 1
            back = np.all(np.abs(y - 29.6) < eps, axis=1)
            colors[unknown & rear_bay & back] = 2

    normal_z = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])[:, 2]
    roof = low[:, 2] >= 36 - eps
    colors[unknown & roof & (normal_z > 0)] = 6
    colors[unknown & roof & (normal_z < 0)] = 2
    return colors
