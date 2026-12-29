import numpy as np

SOURCE_3MF = "appearance/nuum1-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・平屋頂低彩度暖灰", "#898783"),)
FRONT_DIRECTION = (-0.95, -1.4, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    fallback = materials == 0
    flat = high - low < 0.003
    rear = flat[:, 1] & np.isclose(low[:, 1], 44)
    outer_edges = flat[:, 0] & np.isin(np.round(low[:, 0], 2), [-66, 62])
    walls = (rear | outer_edges) & (low[:, 2] >= 4.395) & (high[:, 2] <= 57.91)
    result[fallback & walls] = 1

    # Extend the red-brick bands and the pale undersides around the same wings.
    cross = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    outside_band = (high[:, 0] <= -64.19) | (low[:, 0] >= 61.19)
    for bottom in (20, 37.5, 55):
        band = outside_band & (low[:, 2] >= bottom - 0.003) & (high[:, 2] <= bottom + 3.403)
        result[fallback & band] = 1
        result[fallback & band & flat[:, 2] & (cross[:, 2] < 0)] = 2

    # Modelled perimeter rims and rooftop screen are distinct from the decks.
    roof_screen = (
        (low[:, 0] >= -50.003) & (high[:, 0] <= -19.997)
        & (low[:, 1] >= 25.997) & (high[:, 1] <= 38.003)
        & (low[:, 2] >= 57.597)
    )
    tall_rim = (low[:, 2] >= 57.897) & (high[:, 2] <= 59.503)
    short_rim = (low[:, 2] >= 40.497) & (high[:, 2] <= 42.103)
    result[fallback & (roof_screen | tall_rim | short_rim)] = 2
    deck = flat[:, 2] & np.isin(np.round(low[:, 2], 2), [39.8, 57.9])
    result[fallback & deck & ~roof_screen & (cross[:, 2] > 0)] = 6
    return result
