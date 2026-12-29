import numpy as np

SOURCE_3MF = "appearance/nuuf2-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・裸露主屋頂灰", "#8D8C84"),)
FRONT_DIRECTION = (0.8, -1.4, 0.75)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    fallback = materials == 0
    planar = high - low < 0.002

    # The simplified rear is a solid red-brick block with two plain side walls.
    hall_walls = (
        (planar[:, 1] & np.isclose(low[:, 1], 29))
        | (planar[:, 0] & np.isclose(np.abs(low[:, 0]), 70))
    ) & (low[:, 2] >= 2.39) & (high[:, 2] <= 46.01)
    result[fallback & hall_walls] = 1

    # Extend the existing front fascia around the same roof slab.
    roof_slab = (low[:, 2] >= 45.99) & (high[:, 2] <= 47.501)
    result[fallback & roof_slab] = 5
    roof_deck = planar[:, 2] & np.isclose(low[:, 2], 47.5)
    result[fallback & roof_deck] = 8

    # The separately modeled entry stairs inherit the stone-gray post palette.
    stairs = (low[:, 1] >= -37.01) & (high[:, 1] <= -29) & (low[:, 2] >= 2.39)
    stairs &= (high[:, 2] <= 3.85) & (np.abs(triangles[:, :, 0]).max(axis=1) <= 70.01)
    result[fallback & stairs] = 2
    return result
