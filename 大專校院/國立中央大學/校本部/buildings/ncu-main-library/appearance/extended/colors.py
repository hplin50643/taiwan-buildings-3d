import numpy as np

SOURCE_3MF = "appearance/ncu-main-library-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・屋頂灰", "#97998C"),)
FRONT_DIRECTION = (0.85, -1.7, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    neutral = materials == 0
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    edge = (lo[:, 2] >= 106.999) & (hi[:, 2] <= 109.001)
    result[neutral & edge] = 3
    result[neutral & np.isclose(z, 109, atol=0.001).all(axis=1)] = 4
    side = (lo[:, 0] >= 61.499) & (hi[:, 0] <= 63.001)
    side &= np.abs(y - 20).max(axis=1) <= 4.501
    for z0 in (18, 32, 46, 60, 74, 88):
        reveal = neutral & side & (lo[:, 2] >= z0 - 0.001) & (hi[:, 2] <= z0 + 4.001)
        result[reveal] = 2
        result[reveal & np.isclose(x, 61.5, atol=0.001).all(axis=1)] = 1
    return result
