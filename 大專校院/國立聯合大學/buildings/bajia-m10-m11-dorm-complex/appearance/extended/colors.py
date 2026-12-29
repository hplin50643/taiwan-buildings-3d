import numpy as np

SOURCE_3MF = "appearance/nuum1011-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・低彩度平屋面灰", "#858A8C"),)
FRONT_DIRECTION = (0.72, -1.5, 0.85)


def classify(triangles, materials):
    result = materials.copy()
    fallback = materials == 0

    for side in (-1, 1):
        # Undo the authored wing rotation, keeping assignments local to each slab.
        angle = np.deg2rad(-side * 24)
        dx = triangles[:, :, 0] - side * 38
        dy = triangles[:, :, 1] - 8
        local = np.stack((
            np.cos(angle) * dx + np.sin(angle) * dy,
            -np.sin(angle) * dx + np.cos(angle) * dy,
            triangles[:, :, 2],
        ), axis=2)
        low = local.min(axis=1)
        high = local.max(axis=1)
        wing = (low[:, 0] >= -33.003) & (high[:, 0] <= 33.003)
        flat = high - low < 0.003
        back_wall = flat[:, 1] & np.isclose(low[:, 1], 10.5, atol=0.003)
        slab_wall = (low[:, 2] >= 9.297) & (high[:, 2] <= 58.003)
        result[fallback & wing & slab_wall & back_wall] = 2

        for x in np.linspace(-30.5, 30.5, 27):
            fin = (low[:, 0] >= x - 0.503) & (high[:, 0] <= x + 0.503)
            fin &= (low[:, 1] >= 9.747) & (high[:, 1] <= 12.253)
            fin &= (low[:, 2] >= 9.097) & (high[:, 2] <= 59.203)
            result[fallback & fin] = 1

        panes = flat[:, 1] & np.isclose(low[:, 1], 9.7, atol=0.003)
        panes &= (low[:, 0] >= -30.033) & (high[:, 0] <= 30.033)
        for floor in (11, 18.5, 26, 33.5, 41, 48.5):
            row = (low[:, 2] >= floor - 0.003) & (high[:, 2] <= floor + 4.803)
            result[fallback & panes & row] = 4

        slab_roof = wing & (low[:, 1] >= -11.003) & (high[:, 1] <= 11.003)
        slab_roof &= (low[:, 2] >= 57.997) & (high[:, 2] <= 59.303)
        result[fallback & slab_roof] = 1
        result[fallback & slab_roof & flat[:, 2] & np.isclose(low[:, 2], 59.3)] = 6
        service_deck = wing & (low[:, 1] >= -6.003) & (high[:, 1] <= 9.003)
        service_deck &= (low[:, 0] >= side * 24 - 6.003) & (high[:, 0] <= side * 24 + 6.003)
        service_deck &= flat[:, 2] & np.isclose(low[:, 2], 65.9)
        result[fallback & service_deck] = 6
    return result
