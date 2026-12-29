import numpy as np

SOURCE_3MF = "appearance/nuum8-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
FRONT_DIRECTION = (-0.85, -1.4, 0.85)


def classify(triangles, materials):
    result = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    fallback = materials == 0
    flat = high - low < 0.003
    behind = flat[:, 1] & np.isclose(low[:, 1], 46)
    left = flat[:, 0] & np.isclose(low[:, 0], -64)
    floor_zone = (low[:, 2] >= 7.997) & (high[:, 2] <= 76.003)
    result[fallback & floor_zone & (behind | left)] = 1

    # Discrete left-wall window backs can be distinguished from their returns.
    for y in (-4, 7, 18, 29, 40):
        for z in (17, 29, 41, 53):
            recess = (
                (low[:, 0] >= -64.003) & (high[:, 0] <= -62.997)
                & (low[:, 1] >= y - 2.003) & (high[:, 1] <= y + 2.003)
                & (low[:, 2] >= z - 0.003) & (high[:, 2] <= z + 2.103)
            )
            back = flat[:, 0] & np.isclose(low[:, 0], -63)
            result[fallback & recess] = 1
            result[fallback & recess & back] = 3

    # Continue the roof addition's metallic envelope along the opaque rear.
    upper_rear = behind & (low[:, 2] >= 75.697) & (high[:, 2] <= 87.203)
    result[fallback & upper_rear] = 2
    return result
