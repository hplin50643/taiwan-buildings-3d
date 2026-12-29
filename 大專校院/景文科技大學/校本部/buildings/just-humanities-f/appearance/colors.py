"""Illustrative face colors for the original Humanities Building mesh."""

import numpy as np

PALETTE = {
    "wall": ("同校區淺褐牆面示意", "#BDA88D"),
    "trim": ("柱列與陽台淺暖灰", "#CAC2B3"),
    "recess": ("門窗與陽台凹處中性灰", "#595D5C"),
    "roof": ("坡屋面中性灰褐", "#716B63"),
    "base": ("展示底座", "#696D65"),
}


def classify(triangles):
    x0, y0, z0 = triangles.min(axis=1).T
    x1, y1, z1 = triangles.max(axis=1).T
    result = np.full(len(triangles), "wall", dtype="<U6")

    def plane(minimum, maximum, coordinate):
        return np.isclose(minimum, coordinate, atol=0.016) & np.isclose(maximum, coordinate, atol=0.016)

    recess = plane(y0, y1, -19.3) | plane(y0, y1, -20.3) | plane(y0, y1, 38.8)
    recess |= plane(x0, x1, -60.75) | plane(x0, x1, 60.85) | plane(x0, x1, 72.5)
    result[recess] = "recess"
    for center in (-28, 28):
        front_column = (x0 >= center - 2.11) & (x1 <= center + 2.11)
        result[front_column & (y0 >= -27.11) & (y1 <= -22.89) & (z1 <= 41.01)] = "trim"
    balcony_edge = (y0 >= 39.99) | (x1 <= -61.49)
    for height in (20.7, 31.7, 42.7, 53.7, 22.1, 33.1, 44.1, 55.1):
        result[balcony_edge & (z0 >= height - 0.01) & (z1 <= height + 1.41) & ~recess] = "trim"

    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    slope = (z1 - z0 > 0.6) & (normals[:, 2] > 0.2 * np.linalg.norm(normals, axis=1))
    main_roof = (z0 >= 61.49) & (z1 <= 70.51) & (x0 >= -66.01) & (x1 <= 66.01)
    tower_roof = (z0 >= 71.59) & (z1 <= 77.61)
    entry_roof = (x0 >= 54.99) & (x1 <= 75.01) & (z0 >= 15.49) & (z1 <= 19.51)
    result[(main_roof | tower_roof | entry_roof) & slope] = "roof"
    for height in (70.5, 77.6, 19.5):
        result[plane(z0, z1, height)] = "roof"
    result[z1 <= 3.001] = "base"
    return result
