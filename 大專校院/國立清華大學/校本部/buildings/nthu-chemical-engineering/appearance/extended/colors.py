"""Extend the modeled 1990s light-rose Chemical Engineering Building finishes."""
import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (1,)
EXTRA_MATERIALS = (
    ("inferred_pre_renovation_rose_masonry", "#CCA89F"),
    ("inferred_muted_glazing", "#596B70"),
    ("inferred_roof_gray", "#929995"),
)
FRONT_DIRECTION = (1.15, -1.8, 0.9)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    fallback = (materials == 1) & (upper[:, 2] > 3.001)
    result = materials.copy()
    result[fallback] = 2

    def plane(axis, value):
        return (abs(lower[:, axis] - value) < 0.002) & (abs(upper[:, axis] - value) < 0.002)

    # Front openings are 1.8 mm deep and the source side slots use the same cut width.
    for height in (7, 18, 29, 40, 51, 62, 73):
        window_height = (lower[:, 2] >= height - 0.002) & (upper[:, 2] <= height + 6.002)
        result[fallback & window_height & (plane(1, -28.1) | plane(0, 55.1))] = 3
    for height in (19, 74):
        window_height = (lower[:, 2] >= height - 0.002) & (upper[:, 2] <= height + 6.002)
        result[fallback & window_height & (plane(1, -33.6) | plane(1, -33.5))] = 3
    result[fallback & plane(1, -27.8) & (upper[:, 2] <= 12.002) & (lower[:, 0] >= -15.002) & (upper[:, 0] <= 15.002)] = 3

    portico = (lower[:, 1] >= -48.502) & (upper[:, 1] <= -27.498)
    portico &= (lower[:, 0] >= -24.002) & (upper[:, 0] <= 24.002) & (upper[:, 2] <= 20.402)
    stairs = (upper[:, 1] <= -46.098) & (upper[:, 2] <= 6.252)
    result[fallback & (portico | stairs) & (lower[:, 1] <= -34.5)] = 0

    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    cap = (lower[:, 2] >= 85.998) & (upper[:, 2] > 87.802)
    result[fallback & (normal[:, 2] > 0) & (plane(2, 87.8) | cap)] = 4
    return result
