import numpy as np

SOURCE_3MF = "appearance/nuum4-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・平屋頂中灰", "#858987"),)
FRONT_DIRECTION = (0.85, -1.1, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    fallback = materials == 0
    flat = high - low < 0.003
    side = flat[:, 0] & np.isclose(low[:, 0], -27)
    rear = flat[:, 1] & np.isclose(low[:, 1], 69)
    block = (low[:, 2] >= 2.397) & (high[:, 2] <= 48.303)
    result[fallback & block & (side | rear)] = 1

    parapet = (low[:, 2] >= 49.397) & (high[:, 2] <= 51.403)
    result[fallback & parapet] = 2
    deck = flat[:, 2] & np.isclose(low[:, 2], 49.6)
    result[fallback & deck] = 7
    return result
