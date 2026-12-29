"""Extend the white General Building I envelope around the observed solar roofs."""
import numpy as np

SOURCE_3MF = "appearance/nthugeneral-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_high_rear_masonry", "#ABACA3"),)
FRONT_DIRECTION = (1.0, -1.85, 1.1)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    building = (materials == 0) & (upper[:, 2] > 3.001)
    result = materials.copy()
    result[building] = 1

    def plane(axis, value):
        return (abs(lower[:, axis] - value) < 0.003) & (abs(upper[:, axis] - value) < 0.003)

    # Only fully enclosed high-block faces take an inferred gray masonry tone.
    rear_tower = (lower[:, 0] >= -31.003) & (upper[:, 0] <= 11.003)
    rear_tower &= (lower[:, 1] >= -5.503) & (upper[:, 1] <= 33.503)
    rear_tower &= upper[:, 2] <= 48.803
    result[building & rear_tower] = 6

    # Retain the original palette distinction between array infill and roof.
    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    deck = plane(2, 31.8) | plane(2, 33.8) | plane(2, 34) | plane(2, 48.8) | plane(2, 49)
    result[building & deck & (normal[:, 2] > 0)] = 5
    result[building & plane(1, -30.9) & (upper[:, 2] <= 11.903) & (lower[:, 0] >= -0.003) & (upper[:, 0] <= 18.003)] = 3
    return result
