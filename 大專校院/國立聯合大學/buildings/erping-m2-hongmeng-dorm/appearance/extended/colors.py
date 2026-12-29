import numpy as np

SOURCE_3MF = "appearance/nuum2-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・平屋頂中灰", "#888B87"),)
FRONT_DIRECTION = (-0.75, -1.4, 0.75)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    fallback = materials == 0
    flat = high - low < 0.003

    x_wall = flat[:, 0] & np.isin(np.round(low[:, 0], 2), [66, -66])
    back_wall = flat[:, 1] & np.isclose(low[:, 1], 21)
    block = (low[:, 1] >= -15.003) & (low[:, 2] >= 2.397) & (high[:, 2] <= 55.803)
    result[fallback & block & (x_wall | back_wall)] = 1

    # Carry the observed pale cladding around the same elevator shaft.
    lift = (
        (low[:, 0] >= -69.503) & (high[:, 0] <= -56.497)
        & (low[:, 1] >= -21.003) & (high[:, 1] <= 21.003)
        & (low[:, 2] >= 2.397) & (high[:, 2] <= 63.103)
    )
    result[fallback & lift] = 2

    parapet = (
        (low[:, 2] >= 55.597) & (high[:, 2] <= 57.803)
        & (low[:, 1] >= -15.003) & (high[:, 1] <= 21.003)
    )
    result[fallback & parapet & ~lift] = 2
    deck = flat[:, 2] & np.isin(np.round(low[:, 2], 2), [55.8, 63.1])
    result[fallback & deck] = 6
    return result
