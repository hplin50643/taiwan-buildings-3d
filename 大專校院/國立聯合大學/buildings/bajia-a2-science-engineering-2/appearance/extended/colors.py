import numpy as np

SOURCE_3MF = "appearance/nuua2-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
FRONT_DIRECTION = (-0.85, -1.4, 1.15)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    flat = high - low < 0.003
    fallback = materials == 0

    # Work outwards from the courtyard walls but retain unpartitioned brick bands.
    wing_wall = flat[:, 0] & np.isclose(np.abs(low[:, 0]), 61)
    wing_wall &= (low[:, 1] >= -54.003) & (high[:, 1] <= 44.003)
    back_wall = flat[:, 1] & np.isclose(low[:, 1], 50)
    main = (low[:, 2] >= 2.997) & (high[:, 2] <= 43.003)
    result[fallback & main & (wing_wall | back_wall)] = 1

    # The same rectangular cutters define the exterior and courtyard window backs.
    wing_pane = flat[:, 0] & np.isclose(np.abs(low[:, 0]), 60.25)
    back_pane = flat[:, 1] & np.isclose(low[:, 1], 49.25)
    for center in (7.1, 15.1, 23.1, 31.1, 39.1):
        pane_row = (low[:, 2] >= center - 1.703) & (high[:, 2] <= center + 1.703)
        result[fallback & (wing_pane | back_pane) & pane_row] = 3

    # Bounded edges only. Roof slopes and photovoltaic cells retain source IDs.
    hip_coping = (low[:, 2] >= 31.797) & (high[:, 2] <= 33.003)
    hip_coping &= (low[:, 1] >= -55.003) & (high[:, 1] <= -28.997)
    hip_coping &= (np.abs(triangles[:, :, 0]).min(axis=1) >= 37.997)
    main_eave = (low[:, 2] >= 42.847) & (high[:, 2] <= 44.153)
    result[fallback & (hip_coping | main_eave)] = 2
    return result
