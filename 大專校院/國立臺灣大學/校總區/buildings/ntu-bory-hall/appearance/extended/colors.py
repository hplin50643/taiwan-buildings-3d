import numpy as np

SOURCE_3MF = "appearance/ntubory-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・屋頂灰", "#787E7D"),)
FRONT_DIRECTION = (0.85, -1.7, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    neutral = materials == 0
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    # The two side walls and reverse wall are part of the same rectangular shell.
    side = (np.abs(x).min(1) >= 68.99) & (np.abs(x).max(1) <= 69.51)
    side &= (lo[:, 1] >= -21.01) & (hi[:, 1] <= 33.01)
    rear = np.isclose(y, 32.5, atol=0.001).all(axis=1)
    result[neutral & (side | rear) & (lo[:, 2] >= 2.99)] = 1
    # Retain the separate relief strips around both narrow ends.
    for z0 in range(6, 102, 4):
        strip = side & (lo[:, 2] >= z0 - 0.001) & (hi[:, 2] <= z0 + 0.751)
        result[neutral & strip] = 2
    roof = (lo[:, 2] >= 102.999) & (hi[:, 2] <= 104.701)
    result[neutral & roof] = 6
    deck = np.isclose(z, 104.7, atol=0.001).all(axis=1)
    result[neutral & deck] = 8
    return result
