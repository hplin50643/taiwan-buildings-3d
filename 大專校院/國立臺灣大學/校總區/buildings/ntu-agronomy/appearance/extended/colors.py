import numpy as np

SOURCE_3MF = "appearance/ntuagron-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・屋頂灰", "#898981"),)
FRONT_DIRECTION = (0.85, -1.7, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    neutral = materials == 0
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    side = np.isclose(np.abs(x), 68, atol=0.001).all(axis=1)
    rear = np.isclose(y, 25, atol=0.001).all(axis=1)
    result[neutral & (side | rear) & (lo[:, 2] >= 2.99) & (hi[:, 2] <= 63.01)] = 2
    fascia = (lo[:, 2] >= 62.999) & (hi[:, 2] <= 65.001) & (lo[:, 1] >= -16.501)
    result[neutral & fascia] = 1
    headhouse = (lo[:, 2] >= 64.999) & (np.abs(x).max(axis=1) <= 8.501)
    headhouse &= (lo[:, 1] >= -1.001) & (hi[:, 1] <= 15.001)
    result[neutral & headhouse] = 2
    deck = np.isclose(z, 65, atol=0.001).all(axis=1)
    head_roof = headhouse & (lo[:, 2] >= 70.999) & (hi[:, 2] > 71.001)
    result[neutral & (deck | head_roof)] = 5
    return result
