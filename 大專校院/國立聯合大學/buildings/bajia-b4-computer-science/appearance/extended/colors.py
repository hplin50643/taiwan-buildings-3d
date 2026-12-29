import numpy as np

SOURCE_3MF = "appearance/nuub4-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・平屋面灰", "#838985"),)
FRONT_DIRECTION = (0.95, -1.55, 0.82)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    flat = high - low < 0.003
    fallback = materials == 0
    rear = flat[:, 1] & np.isclose(low[:, 1], 25)
    ends = flat[:, 0] & np.isin(np.round(low[:, 0], 2), [-67, 67])
    hall = (low[:, 2] >= 2.397) & (high[:, 2] <= 68.303) & (low[:, 1] >= -23.003)
    result[fallback & hall & (rear | ends)] = 1

    # The short roof slab is bounded separately from the service housings.
    coping = (low[:, 2] >= 67.997) & (high[:, 2] <= 69.103)
    result[fallback & coping] = 2
    deck = flat[:, 2] & np.isin(np.round(low[:, 2], 2), [69.1, 72.8, 73.2])
    roof_objects = (low[:, 2] >= 69.097) & (high[:, 2] <= 73.203)
    result[fallback & roof_objects] = 1
    result[fallback & deck] = 8

    for floor in (8, 20.5, 33, 45.5, 58):
        rows = (low[:, 2] >= floor - 0.003) & (high[:, 2] <= floor + 7.003)
        rear_back = flat[:, 1] & np.isclose(low[:, 1], 24.3)
        side_back = flat[:, 0] & np.isclose(low[:, 0], -66.25)
        result[fallback & rows & (rear_back | side_back)] = 5
    return result
