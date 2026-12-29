import numpy as np

SOURCE_3MF = "appearance/nuus1-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・門廳平屋面灰", "#858B87"),)
FRONT_DIRECTION = (0.9, -1.4, 0.86)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    flat = high - low < 0.003
    fallback = materials == 0
    long_hall = (low[:, 1] >= -43.003) & (high[:, 1] <= 69.003) & (low[:, 2] >= 2.397)
    hall_wall = long_hall & (high[:, 2] <= 32.003)
    result[fallback & hall_wall] = 1

    # Original periodic window cuts are 0.8 mm inward from each long wall.
    pane_back = flat[:, 0] & np.isclose(np.abs(low[:, 0]), 30.2)
    pane_height = (low[:, 2] >= 6.997) & (high[:, 2] <= 21.003)
    result[fallback & long_hall & pane_back & pane_height] = 3
    trim = (
        (low[:, 0] >= 30.697) & (high[:, 0] <= 32.503)
    ) | (
        (low[:, 0] >= -32.503) & (high[:, 0] <= -30.697)
    )
    trim &= (low[:, 2] >= 15.997) & (high[:, 2] <= 17.103)
    result[fallback & long_hall & trim] = 4

    foyer = (low[:, 1] >= -69.003) & (high[:, 1] <= -37.497)
    foyer &= (low[:, 2] >= 2.397) & (high[:, 2] <= 30.303)
    result[fallback & foyer & ~flat[:, 2]] = 1
    deck = foyer & flat[:, 2] & np.isin(np.round(low[:, 2], 2), [22.3, 30.3])
    result[fallback & deck] = 7
    return result
