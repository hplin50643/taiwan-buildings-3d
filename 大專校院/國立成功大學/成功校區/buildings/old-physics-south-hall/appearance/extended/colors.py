"""Extend the registered facade and roof palette to the same modeled hall."""

import numpy as np

SOURCE_3MF = "appearance/physics-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
FRONT_DIRECTION = (-1.4, -2.2, 1.55)


def classify(triangles, materials):
    colors = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    eps = 0.0003
    unknown = materials == 0
    side = np.all(np.isclose(np.abs(x), 70, atol=eps, rtol=0), axis=1)
    rear = np.all(np.isclose(y, 18, atol=eps, rtol=0), axis=1)
    colors[unknown & (side | rear) & (low[:, 2] >= 3 - eps)] = 1

    rear_window = unknown & (low[:, 1] >= 17.4 - eps) & (high[:, 1] <= 18 + eps)
    # The coarse rear openings already exist as two rectangular cuts in each bay.
    in_opening = np.zeros(len(triangles), dtype=bool)
    for center in range(-63, 64, 9):
        column = (low[:, 0] >= center - 2.75 - eps) & (high[:, 0] <= center + 2.75 + eps)
        for lower, upper in ((7, 18.8), (21, 26.3)):
            in_opening |= column & (low[:, 2] >= lower - eps) & (high[:, 2] <= upper + eps)
    colors[rear_window & in_opening] = 3
    colors[rear_window & in_opening & np.all(np.abs(y - 17.4) < eps, axis=1)] = 4

    # Reuse the existing front palette for the continuous eave and hipped roof.
    eave = (low[:, 2] >= 28.6 - eps) & (high[:, 2] <= 30.4 + eps)
    colors[unknown & eave] = 2
    normal_z = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])[:, 2]
    roof = (low[:, 2] >= 30 - eps) & (normal_z > 0) & (high[:, 2] > 30.4 + eps)
    colors[unknown & roof] = 8
    return colors
