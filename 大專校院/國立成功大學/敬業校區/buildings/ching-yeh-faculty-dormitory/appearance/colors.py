"""Face colors for the existing F004 faculty dormitory STL."""

import numpy as np

PALETTE = {
    "brick": ("陶磚暖紅褐", "#9D604B"),
    "band": ("樓帶與入口混凝土", "#A9A7A0"),
    "screen": ("穿孔深處", "#544039"),
    "window": ("窗凹處深灰", "#3D4547"),
    "roof": ("屋面中性灰", "#797975"),
    "base": ("展示底座", "#626764"),
}


def classify(triangles):
    lower = triangles.min(axis=1)
    upper = triangles.max(axis=1)
    x0, y0, z0 = lower.T
    x1, y1, z1 = upper.T
    result = np.full(len(triangles), "brick", dtype="<U6")

    def plane(low, high, coordinate):
        return np.isclose(low, coordinate, atol=0.007) & np.isclose(high, coordinate, atol=0.007)

    # The original front perforations and window recesses have different back planes.
    result[plane(y0, y1, -47.8)] = "screen"
    window = plane(y0, y1, 5.3) | plane(y0, y1, 31.85)
    for setback in (29.4, 64.6, 67.1):
        window |= plane(x0, x1, setback) | plane(x0, x1, -setback)
    result[window] = "window"

    front_band = (y0 >= -49.76) & (y1 <= -48.24)
    side_band = (((x0 >= 65.24) & (x1 <= 66.76)) | ((x0 >= -66.76) & (x1 <= -65.24)))
    for height in (14, 24, 34, 44, 54, 64):
        result[(front_band | side_band) & (z0 >= height - 0.01) & (z1 <= height + 1.11)] = "band"

    entry = (x0 >= -23.51) & (x1 <= 23.51) & (y0 >= -16.01) & (y1 <= 4.01)
    steps = entry & (z0 >= 2.99) & (z1 <= 5.81)
    porch = entry & (y1 <= -5.49) & (z0 >= 2.99) & (z1 <= 25.81)
    result[steps | (porch & ~window)] = "band"
    result[plane(z0, z1, 65.9)] = "roof"
    result[z1 <= 3.001] = "base"
    return result
