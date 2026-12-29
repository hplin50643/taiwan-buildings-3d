"""Extend the white envelope and its back-side horizontal window bands."""
import numpy as np

SOURCE_3MF = "appearance/nthugeneral2-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_flat_roof_gray", "#9EA29A"),)
FRONT_DIRECTION = (1.1, -1.8, 0.9)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    building = (materials == 0) & (upper[:, 2] > 3.001)
    result = materials.copy()
    result[building] = 1

    def plane(axis, value):
        return (abs(lower[:, axis] - value) < 0.003) & (abs(upper[:, axis] - value) < 0.003)

    def levels(bottom, top):
        return (lower[:, 2] >= bottom - 0.003) & (upper[:, 2] <= top + 0.003)

    # The rear has five independent window cuts and vertical framing in the source mesh.
    for height in (42, 53, 64, 75, 86):
        window_band = levels(height, height + 6.7)
        result[building & window_band & (lower[:, 1] >= 39.747) & (upper[:, 1] <= 44.253)] = 3
        result[building & window_band & plane(1, 40)] = 4

    # Only the planar backs of the independently modeled end windows are assigned glazing.
    for height in (9, 22, 35, 48, 61, 74, 87):
        result[building & plane(0, -32.5) & levels(height, height + 7)] = 4
    result[building & plane(1, -40) & (lower[:, 0] >= -53.503) & (upper[:, 0] <= -44.497)] = 4

    top = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])[:, 2] > 0
    result[building & top & (plane(2, 99) | plane(2, 109))] = 6
    return result
