"""Extend known pink masonry and window materials to the original modeled envelope."""
import numpy as np

SOURCE_3MF = "appearance.3mf"
SOURCE_BLEND = "scene.blend"
FALLBACK_MATERIALS = (1,)
EXTRA_MATERIALS = (
    ("inferred_pale_rose_masonry", "#C6A097"),
    ("inferred_muted_glazing", "#65777C"),
    ("inferred_roof_gray", "#909A97"),
)
FRONT_DIRECTION = (1.05, -1.8, 0.92)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    fallback = (materials == 1) & (upper[:, 2] > 3.001)
    result = materials.copy()
    result[fallback] = 2

    def plane(axis, value):
        return (abs(lower[:, axis] - value) < 0.002) & (abs(upper[:, axis] - value) < 0.002)

    # The original recess cuts separate opaque masonry from window backs.
    for height in (20, 30, 40, 50, 60, 70, 80):
        window_height = (lower[:, 2] >= height - 0.002) & (upper[:, 2] <= height + 5.802)
        result[fallback & window_height & (plane(1, -47.25) | plane(0, -63.25) | plane(0, -38.75))] = 3
    result[fallback & plane(0, 67.6) & (lower[:, 1] >= -30.502) & (upper[:, 1] <= -23.498)] = 3
    result[fallback & plane(1, -46.75) & (lower[:, 2] >= 86.998) & (upper[:, 2] <= 91.302)] = 3

    # The low curved volume and high wings only have flat roof surfaces.
    roof_planes = plane(2, 20.8) | plane(2, 93.8) | plane(2, 97) | plane(2, 98)
    up = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])[:, 2] > 0
    result[fallback & roof_planes & up] = 4

    steps = (lower[:, 1] >= 37.49) & (upper[:, 2] <= 8.601)
    entrance = (upper[:, 1] <= -44.49) & (lower[:, 0] >= -60.502) & (upper[:, 0] <= -29.498) & (upper[:, 2] <= 16.202)
    result[fallback & (steps | entrance)] = 0
    return result
