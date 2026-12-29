"""Extend the Qing A/B wings using their modeled facade components."""

import numpy as np

SOURCE_3MF = "appearance/nthuqing-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (
    ("estimated_concrete_bands_and_ledges", "#A6AAA3"),
    ("estimated_roof_surface", "#8B918F"),
)
FRONT_DIRECTION = (0.95, -1.8, 0.85)


def classify(triangles, materials):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    building = (materials == 0) & (upper[:, 2] > 3.001)
    extended = materials.copy()
    extended[building] = 1

    def level(z0, z1):
        return (lower[:, 2] >= z0 - 0.005) & (upper[:, 2] <= z1 + 0.005)

    for side in (-1, 1):
        angle = np.deg2rad(-side * 12)
        x = triangles[:, :, 0] - side * 34
        y = triangles[:, :, 1] - 3
        u = x * np.cos(angle) + y * np.sin(angle)
        v = -x * np.sin(angle) + y * np.cos(angle)
        band = np.all((abs(u) <= 28.505) & (v >= -18.205) & (v <= -15.395), axis=1)
        for floor in range(5, 117, 10):
            extended[building & band & level(floor, floor + 1.2)] = 5

        # Rounded concrete ledges are built as solid ellipses, without rail meshes.
        for center in (-18, 0, 18):
            ledge = np.all(((u - center) / 3.2) ** 2 + ((v + 17.8) / 2.8) ** 2 <= 1.005, axis=1)
            for floor in range(8, 109, 10):
                extended[building & ledge & level(floor - 1, floor + 0.3)] = 5
        landing = np.all(((u - side * 28) / 4) ** 2 + ((v - 2) / 13) ** 2 <= 1.005, axis=1)
        for floor in range(9, 110, 10):
            extended[building & landing & level(floor, floor + 1.4)] = 5

    normal = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = normal[:, 2] > 0
    canopy_top = level(16, 16) & (lower[:, 1] >= -31.005) & (upper[:, 1] <= -18.995)
    extended[building & upward & canopy_top] = 5
    roof = level(121, 121) | (lower[:, 2] >= 122.995)
    extended[building & upward & roof] = 6
    return extended
