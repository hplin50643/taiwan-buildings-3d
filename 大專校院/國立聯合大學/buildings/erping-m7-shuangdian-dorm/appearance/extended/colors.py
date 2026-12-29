import numpy as np

SOURCE_3MF = "appearance/nuum7-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・屋面低彩度灰", "#888A86"),)
FRONT_DIRECTION = (-0.82, -1.4, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    flat = high - low < 0.003
    fallback = materials == 0
    faces_y = flat[:, 1] & np.isin(np.round(low[:, 1], 2), [-58, 45])
    faces_x = flat[:, 0] & np.isin(np.round(low[:, 0], 2), [58, -34])
    wings = (low[:, 2] >= 5.995) & (high[:, 2] <= 73.003)
    result[fallback & wings & (faces_x | faces_y)] = 1

    # The low parapet is part of the same pale slab edge around both roofs.
    coping = (low[:, 2] >= 72.697) & (high[:, 2] <= 74.003)
    result[fallback & coping] = 2
    deck = flat[:, 2] & np.isclose(low[:, 2], 74)
    result[fallback & deck] = 8

    # These are separated window backs cut into the modelled short end.
    end_pane = flat[:, 1] & np.isclose(low[:, 1], -57)
    for floor in (10, 22.2, 34.4, 46.6, 58.8):
        window_height = (low[:, 2] >= floor - 0.003) & (high[:, 2] <= floor + 9.803)
        result[fallback & end_pane & window_height] = 3
    return result
