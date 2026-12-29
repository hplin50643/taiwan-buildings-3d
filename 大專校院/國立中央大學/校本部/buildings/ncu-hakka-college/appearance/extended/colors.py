import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "appearance.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("推定・平屋面灰褐", "#91897A"),)
FRONT_DIRECTION = (0.8, -1.7, 1.15)


def classify(triangles, materials):
    result = materials.copy()
    x, y, z = triangles.transpose(2, 0, 1)
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    fallback = materials == 0
    # Outer faces of the courtyard teaching bar and end tower carry brick.
    outer_wall = np.isclose(y, 48, atol=0.001).all(axis=1)
    outer_wall |= np.isclose(y, 48.5, atol=0.001).all(axis=1)
    outer_wall |= np.isclose(x, 69, atol=0.001).all(axis=1)
    outer_wall |= np.isclose(x, -61.5, atol=0.001).all(axis=1)
    outer_wall |= np.isclose(y, 41, atol=0.001).all(axis=1) & (hi[:, 0] <= -36.499)
    outer_wall |= np.isclose(y, -31, atol=0.001).all(axis=1) & (hi[:, 0] <= -36.499)
    # The two low halls share another set of modeled brick side and rear walls.
    for center in (-38, 35):
        hall = (np.abs(x-center).max(axis=1) <= 12.001) & (hi[:, 2] <= 22.801)
        hall &= (lo[:, 1] >= -44.501) & (hi[:, 1] <= -9.499)
        outer_wall |= hall & (np.isclose(y, -9.5, atol=0.001).all(axis=1)
                              | np.isclose(np.abs(x-center), 12, atol=0.001).all(axis=1))
    result[fallback & outer_wall & (lo[:, 2] >= 2.999)] = 1
    for level in (42.8, 86.8, 103.8):
        result[fallback & np.isclose(z, level, atol=0.001).all(axis=1)] = 6
    cap = (lo[:, 0] >= 48.999) & (hi[:, 0] <= 73.001)
    cap &= (lo[:, 1] >= 16.999) & (hi[:, 1] <= 51.001)
    rail = cap & (lo[:, 2] >= 86.999) & (hi[:, 2] <= 89.201)
    result[fallback & rail] = 2
    return result
