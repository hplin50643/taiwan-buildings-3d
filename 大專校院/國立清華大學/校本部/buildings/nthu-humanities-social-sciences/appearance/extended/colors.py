"""Distinguish the wings, belfry, roof slabs, and modeled courtyard recesses."""
import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (1,)
EXTRA_MATERIALS = (
    ("inferred_muted_rose_wall", "#BEA59A"),
    ("inferred_dark_window_recess", "#676E6D"),
    ("inferred_concrete_roof", "#8F9187"),
)
FRONT_DIRECTION = (1.04, -1.85, 1.0)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    building = (materials == 1) & (upper[:, 2] > 3.001)
    result = materials.copy()
    result[building] = 2

    def plane(axis, value):
        return (abs(lower[:, axis] - value) < 0.003) & (abs(upper[:, axis] - value) < 0.003)

    def levels(bottom, top):
        return (lower[:, 2] >= bottom - 0.003) & (upper[:, 2] <= top + 0.003)

    # Match the separate backs of the existing window cuts, not the surrounding frames.
    for height in (9, 20, 31, 42, 53):
        behind_left = (plane(1, -41.25) & (upper[:, 0] < -24.49)) | plane(0, -26.25)
        result[building & behind_left & levels(height, height + 5.7)] = 3
    for height in (9, 21, 33, 45, 57, 69):
        behind_right = (plane(1, -43) & (lower[:, 0] > 14.99)) | plane(0, 17)
        result[building & behind_right & levels(height, height + 6)] = 3

    # The belfry itself and the separately projecting ledges stay in the existing concrete family.
    result[building & (lower[:, 2] >= 119.497)] = 0
    for height in (18, 30, 42, 54, 66, 78):
        result[building & levels(height, height + 1.8) & (lower[:, 0] >= 11.997) & (upper[:, 0] <= 16.003)] = 0
    stairs = (upper[:, 2] <= 13.803) & (lower[:, 0] >= -21.003) & (upper[:, 0] <= 13.003)
    result[building & stairs] = 0

    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    flat_roof = plane(2, 48) | plane(2, 61) | plane(2, 66) | plane(2, 81)
    result[building & flat_roof & (normal[:, 2] > 0)] = 4
    angled_eave = (lower[:, 0] >= -8.003) & (upper[:, 0] <= 49.003) & (lower[:, 2] >= 62.997)
    angled_eave &= (abs(normal[:, 2]) > 0.002) & (upper[:, 2] <= 102.003)
    result[building & angled_eave & ~flat_roof] = 0
    return result
