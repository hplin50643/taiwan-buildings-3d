import numpy as np

SOURCE_3MF = "appearance/nuub3-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・平屋面灰", "#858B88"),)
FRONT_DIRECTION = (0.95, -1.6, 0.82)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    flat = high - low < 0.003
    fallback = materials == 0
    rear = flat[:, 1] & np.isin(np.round(low[:, 1], 2), [25.5, 28.5])
    ends = flat[:, 0] & np.isin(np.round(low[:, 0], 2), [-72.5, -2.5, 1.5, 62.5])
    wings = (low[:, 2] >= 2.397) & (high[:, 2] <= 57.303) & (low[:, 1] >= -7.503)
    result[fallback & wings & (rear | ends)] = 1

    # Roof caps and main roofing surfaces are separate modelled solids.
    for floor, roof in ((42.8, 44.1), (56.7, 58.1)):
        cap = (low[:, 2] >= floor - 0.003) & (high[:, 2] <= roof + 0.003)
        result[fallback & cap & (low[:, 1] >= -8.303)] = 4
        deck = flat[:, 2] & np.isclose(low[:, 2], roof)
        result[fallback & deck] = 8
    cylinder_cap = (low[:, 0] >= -6.153) & (high[:, 0] <= 6.153)
    cylinder_cap &= (low[:, 1] >= -16.003) & (high[:, 1] <= -3.997) & (low[:, 2] >= 62.597)
    result[fallback & cylinder_cap] = 4

    # Only the separated rear-pane backs inherit the front window color.
    rear_windows = (
        flat[:, 1] & np.isin(np.round(low[:, 1], 2), [24.75, 27.75])
        & (high[:, 2] < 56)
    )
    left_windows = flat[:, 0] & np.isclose(low[:, 0], -71.75)
    right_windows = flat[:, 0] & np.isclose(low[:, 0], 61.75)
    result[fallback & (rear_windows | left_windows | right_windows)] = 5
    return result
