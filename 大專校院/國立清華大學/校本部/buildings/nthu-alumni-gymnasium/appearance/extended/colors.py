"""Extend the same gymnasium metal envelope and separate the roof deck."""
import numpy as np

SOURCE_3MF = "appearance/nthugym-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_high_roof_metal", "#959D9A"),)
FRONT_DIRECTION = (1.1, -1.8, 0.95)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    result = materials.copy()
    building = (materials == 0) & (upper[:, 2] > 3.001)
    result[building] = 1
    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])

    # Apply the existing repeated roof material to all separately bounded folds.
    for x in range(-26, 64, 12):
        folded = (lower[:, 0] >= x - 0.003) & (upper[:, 0] <= x + 11.003)
        folded &= (lower[:, 1] >= -27.503) & (upper[:, 1] <= 35.503)
        folded &= (lower[:, 2] >= 31.797) & (upper[:, 2] <= 34.003)
        result[building & folded] = 2

    top = (abs(lower[:, 2] - upper[:, 2]) < 0.003) & (normal[:, 2] > 0)
    result[building & top & (abs(lower[:, 2] - 31.8) < 0.003)] = 2
    result[building & top & (abs(lower[:, 2] - 44) < 0.003)] = 4
    return result
