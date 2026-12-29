"""Reuse the I023 office palette on the blank returns and roof slab."""

import numpy as np

SOURCE_3MF = "appearance/nckuaero-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_concrete_roof_deck", "#8E9085"),)
FRONT_DIRECTION = (-1.9, -2.2, 1.65)


def classify(triangles, materials):
    colors = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    eps = 0.004
    outside_base = low[:, 2] >= 3 - eps
    unknown = materials == 0
    rear = np.all(y >= 64 - eps, axis=1) & (high[:, 2] <= 53.9 + eps)
    left = np.all(x <= -53.849 + eps, axis=1) & (high[:, 2] <= 53.9 + eps)
    colors[unknown & outside_base & (rear | left)] = 1

    # Distinguish recess backs from solid piers and returns on the opposite side.
    window_plane = np.all(np.abs(x + 53.85) < eps, axis=1)
    for center in (-49, -29, -9, 11, 31, 51):
        for offset in (-4.5, 0, 4.5):
            bay = (low[:, 1] >= center + offset - 1.75 - eps)
            bay &= high[:, 1] <= center + offset + 1.75 + eps
            for floor in (9, 32):
                within_story = (low[:, 2] >= floor - eps) & (high[:, 2] <= floor + 12 + eps)
                colors[unknown & window_plane & bay & within_story] = 2

    colors[unknown & (low[:, 2] >= 53 - eps)] = 1
    deck = np.all(np.abs(z - 54.6) < eps, axis=1)
    colors[unknown & deck & (low[:, 0] >= -55 + eps) & (high[:, 0] <= 55 + eps)
           & (low[:, 1] >= -63.4 - eps) & (high[:, 1] <= 63.4 + eps)] = 5
    return colors
