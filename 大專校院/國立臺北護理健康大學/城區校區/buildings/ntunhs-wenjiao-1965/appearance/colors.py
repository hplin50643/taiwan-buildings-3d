"""Material interpretation of the original 1965 Wenchiao Building model."""

import numpy as np

PALETTE = {
    "tile": ("外牆磁磚示意", "#C9C1AC"),
    "shade": ("遮陽板與樓板暖灰", "#B1AEA2"),
    "window": ("窗凹與鑄鐵窗灰藍", "#59666A"),
    "roof": ("屋面中性灰", "#797B78"),
    "base": ("展示底座", "#646967"),
}


def classify(triangles):
    x0, y0, z0 = triangles.min(axis=1).T
    x1, y1, z1 = triangles.max(axis=1).T
    materials = np.full(len(triangles), "tile", dtype="<U6")

    def plane(minimum, maximum, coordinate):
        return np.isclose(minimum, coordinate, atol=0.01) & np.isclose(maximum, coordinate, atol=0.01)

    # Keep the modeled glazing recess distinct from the external brise-soleil.
    windows = plane(y0, y1, -19.1) | plane(y0, y1, 13.75)
    windows |= plane(x0, x1, -69.925) | plane(x0, x1, 69.925)
    material_screen = (x0 >= -46.3) & (x1 <= 46.3) & (y1 < -19.6) & (z0 >= 10.59) & (z1 <= 36.11)
    end_screen = ((x0 >= 70.49) | (x1 <= -70.49)) & (z0 >= 10.19) & (z1 <= 37.7)
    materials[material_screen | end_screen] = "shade"
    for floor in (9.9, 18.6, 27.3, 36.0):
        materials[(z0 >= floor - 0.01) & (z1 <= floor + 1.26)] = "shade"
    materials[(z0 >= 2.39) & (z1 <= 10.81)] = "shade"
    materials[windows] = "window"
    materials[plane(z0, z1, 37.7) | plane(z0, z1, 42.3)] = "roof"
    materials[z1 <= 2.401] = "base"
    return materials
