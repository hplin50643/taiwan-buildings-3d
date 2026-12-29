import numpy as np

SOURCE_3MF = "appearance/ntulis-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・屋頂灰", "#848984"),)
FRONT_DIRECTION = (0.85, -1.7, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    neutral = materials == 0
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    side = np.isclose(np.abs(x), 66, atol=0.001).all(axis=1)
    rear = np.isclose(y, 45, atol=0.001).all(axis=1)
    result[neutral & (side | rear) & (lo[:, 2] >= 2.999) & (hi[:, 2] <= 77.001)] = 2
    side_low, side_high = np.abs(x).min(axis=1), np.abs(x).max(axis=1)
    for y0 in (-22, -9, 4, 17, 30, 41):
        fin = (side_low >= 65.999) & (side_high <= 67.751)
        fin &= np.abs(y - y0).max(axis=1) <= 0.801
        fin &= (lo[:, 2] >= 17.999) & (hi[:, 2] <= 77.001)
        result[neutral & fin] = 1
    slab = (lo[:, 2] >= 76.999) & (hi[:, 2] <= 79.201)
    result[neutral & slab] = 5
    result[neutral & np.isclose(z, 79.2, atol=0.001).all(axis=1)] = 6
    return result
