import numpy as np

SOURCE_3MF = "appearance/tomatake-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・屋頂灰", "#85867D"),)
FRONT_DIRECTION = (0.85, -1.7, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    neutral = materials == 0
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    side = (np.abs(x).min(axis=1) >= 67.099) & (np.abs(x).max(axis=1) <= 68.901)
    side &= (lo[:, 1] >= -19.001) & (hi[:, 1] <= 29.001) & (lo[:, 2] >= 2.999)
    rear = np.isclose(y, 29, atol=0.001).all(axis=1)
    result[neutral & (side | rear) & (lo[:, 2] >= 2.999) & (hi[:, 2] <= 56.001)] = 1
    for z0 in (3, 15, 28, 41, 54):
        band = side & (lo[:, 2] >= z0 - 0.001) & (hi[:, 2] <= z0 + 2.301)
        result[neutral & band] = 2
    slab = (lo[:, 2] >= 55.999) & (hi[:, 2] <= 57.601) & (lo[:, 1] >= -20.501)
    result[neutral & slab] = 2
    deck = np.isclose(z, 57.6, atol=0.001).all(axis=1)
    cap = np.isclose(z, 61.5, atol=0.001).all(axis=1)
    result[neutral & (deck | cap)] = 6
    return result
