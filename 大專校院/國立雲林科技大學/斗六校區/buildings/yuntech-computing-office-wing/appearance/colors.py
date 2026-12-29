"""Illustrative campus palette for the existing Computing Center wing."""

import numpy as np

PALETTE = {
    "stone": ("淺灰石面示意", "#BCBDB5"),
    "glass": ("灰藍門窗示意", "#526670"),
    "block": ("淡灰藍玻璃磚示意", "#809599"),
    "canopy": ("入口雨棚中灰", "#9D9F99"),
    "roof": ("平屋面中性灰", "#797C77"),
    "base": ("展示底座", "#5E6764"),
}


def classify(triangles):
    x0, y0, z0 = triangles.min(axis=1).T
    x1, y1, z1 = triangles.max(axis=1).T
    result = np.full(len(triangles), "stone", dtype="<U6")

    def plane(minimum, maximum, coordinate):
        return np.isclose(minimum, coordinate, atol=0.016) & np.isclose(maximum, coordinate, atol=0.016)

    for depth in (-16.5, 16.6, 30.2, 30.25):
        result[plane(y0, y1, depth)] = "glass"
    result[plane(x0, x1, -65.35) | plane(x0, x1, 65.9)] = "glass"

    block = plane(x0, x1, -67.2) & (y0 >= -14.36) & (y1 <= 14.36) & (z0 >= 4.69) & (z1 <= 30.41)
    result[block] = "block"
    canopy = (x0 >= -65.31) & (x1 <= -34.29) & (y0 >= 30.29) & (y1 <= 47.71)
    result[canopy & (z0 >= 15.69) & (z1 <= 20.11)] = "canopy"
    for height in (33.2, 34.4, 36.2):
        result[plane(z0, z1, height)] = "roof"
    result[z1 <= 2.801] = "base"
    return result
