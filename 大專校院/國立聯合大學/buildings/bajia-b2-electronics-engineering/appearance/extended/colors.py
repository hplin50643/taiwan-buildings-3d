import numpy as np

SOURCE_3MF = "appearance/nuub2-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・平屋面灰", "#858982"),)
FRONT_DIRECTION = (0.8, -1.4, 0.75)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    # The retained original model uses f(x) for both faces of the curved body.
    depth = y - (-8 + 10 * (x / 70) ** 2)
    fallback = materials == 0

    rear_wing = (depth.min(axis=1) >= 18.95) & (low[:, 2] >= 2.399)
    side_wing = (np.abs(x).min(axis=1) >= 69.24) & (low[:, 2] >= 2.399)
    result[fallback & (rear_wing | side_wing)] = 1

    roof = (low[:, 2] >= 34.999) & (high[:, 2] <= 37.101)
    service = (low[:, 0] >= -36.751) & (high[:, 0] <= -29.249)
    service &= (low[:, 1] >= 8.749) & (high[:, 1] <= 15.251) & (low[:, 2] >= 35.999)
    result[fallback & (roof | service)] = 1
    flat_deck = np.isclose(low[:, 2], 36.1, atol=0.001) & np.isclose(high[:, 2], 36.1, atol=0.001)
    result[fallback & flat_deck] = 8

    # Discrete rear recesses reuse the front frame and glazing colors. Invert
    # the same local rotation used to cut the original rectangular openings.
    for center in np.arange(-64, 65, 6.4):
        angle = np.arctan(20 * center / 4900)
        dx = x - center
        dy = y - (-8 + 10 * (center / 70) ** 2 + 20)
        across = np.cos(angle) * dx + np.sin(angle) * dy
        inset = -np.sin(angle) * dx + np.cos(angle) * dy
        within_recess = (
            (np.abs(across).max(axis=1) <= 1.801)
            & (inset.min(axis=1) >= -0.801) & (inset.max(axis=1) <= 0.801)
        )
        back = np.isclose(inset, -0.8, atol=0.001).all(axis=1)
        for base in (6, 12.1, 18.2, 24.3, 30.4):
            window = fallback & within_recess & (low[:, 2] >= base - 0.001)
            window &= high[:, 2] <= base + 2.601
            result[window] = 6
            result[window & back] = 4

    for center_y in (8, 14):
        for base in (8, 14.5, 21, 28):
            window = fallback & side_wing & (np.abs(y - center_y).max(axis=1) <= 1.501)
            window &= (low[:, 2] >= base - 0.001) & (high[:, 2] <= base + 3.001)
            back = np.isclose(np.abs(x), 69.25, atol=0.001).all(axis=1)
            result[window] = 6
            result[window & back] = 4
    return result
