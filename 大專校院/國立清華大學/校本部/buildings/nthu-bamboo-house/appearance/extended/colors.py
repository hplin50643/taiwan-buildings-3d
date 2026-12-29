"""Extend the modeled bamboo exterior and keep the documented roof finishes."""
import numpy as np

SOURCE_3MF = "appearance/nthubamboo-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_weathered_bamboo_wall", "#B18A60"),)
FRONT_DIRECTION = (1.1, -1.8, 0.9)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    building = (materials == 0) & (upper[:, 2] > 3.001)
    result = materials.copy()
    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    vertical = abs(normal[:, 2]) < 0.001 * np.linalg.norm(normal, axis=1)
    result[building & vertical] = 5

    # Use concrete only on independent low wall faces, rather than coloring an entire mixed wall gray.
    result[building & vertical & (upper[:, 2] <= 4.501)] = 4
    result[building & ~vertical & (lower[:, 2] >= 24.999) & (normal[:, 2] < 0)] = 2
    # Low slope transitions and flat ridge details inherit the same roof group palette.
    result[building & ~vertical & (lower[:, 2] >= 23.999) & (normal[:, 2] > 0)] = 1
    return result
