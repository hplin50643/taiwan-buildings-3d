import numpy as np

SOURCE_3MF = "appearance/ntuoldgym-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・主屋面灰", "#8B8F88"),)
FRONT_DIRECTION = (0.8, -1.7, 0.95)


def classify(triangles, materials):
    result = materials.copy()
    x, y, z = triangles.transpose(2, 0, 1)
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    fallback = materials == 0
    wings = (np.abs(x).min(axis=1) >= 65.499) & (np.abs(x).max(axis=1) <= 66.501)
    wings &= (lo[:, 1] >= -55.001) & (hi[:, 1] <= 55.001)
    walls = np.isclose(np.abs(x), 66.5, atol=0.001).all(axis=1)
    result[fallback & walls & (lo[:, 2] >= 2.999) & (hi[:, 2] <= 50.801)] = 1
    for y0 in (-39, -23, -7, 9, 25, 41):
        for z0 in (9, 30):
            slot = wings & (np.abs(y-y0).max(axis=1) <= 4.501)
            slot &= (lo[:, 2] >= z0 - 0.001) & (hi[:, 2] <= z0 + 12.001)
            result[fallback & slot] = 4
            result[fallback & slot & np.isclose(np.abs(x), 65.5, atol=0.001).all(axis=1)] = 3
    result[fallback & np.isclose(z, 51, atol=0.001).all(axis=1)] = 1
    result[fallback & np.isclose(z, 50.8, atol=0.001).all(axis=1)] = 7
    return result
