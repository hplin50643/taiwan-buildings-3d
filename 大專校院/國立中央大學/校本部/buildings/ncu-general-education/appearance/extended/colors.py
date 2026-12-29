import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・屋頂灰", "#858680"),)
FRONT_DIRECTION = (0.85, -1.7, 0.9)


def classify(triangles, materials):
    result = materials.copy()
    neutral = materials == 0
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    main = (lo[:, 0] >= -49.001) & (hi[:, 0] <= 63.001)
    main &= (lo[:, 1] >= -23.501) & (hi[:, 1] <= 39.501)
    main &= (lo[:, 2] >= 2.999) & (hi[:, 2] <= 64.801)
    end = np.isclose(x, 63, atol=0.001).all(axis=1)
    rear = np.isclose(y, 39.5, atol=0.001).all(axis=1)
    result[neutral & main & (end | rear)] = 2
    core = (hi[:, 0] <= -37.499) & (lo[:, 2] >= 2.999)
    core &= (lo[:, 1] >= -31.501) & (hi[:, 1] <= 41.501)
    result[neutral & core] = 1
    canopy_edge = (lo[:, 2] >= 64.499) & (hi[:, 2] <= 66.001) & (lo[:, 1] >= -33.001)
    canopy_edge &= (hi[:, 1] <= -14.999) & (lo[:, 0] >= -42.501)
    result[neutral & canopy_edge] = 3
    roof = np.isclose(z, 64.8, atol=0.001).all(axis=1) & main
    roof |= np.isclose(z, 66, atol=0.001).all(axis=1) & canopy_edge
    roof |= np.isclose(z, 70.8, atol=0.001).all(axis=1) & core
    result[neutral & roof] = 7
    return result
