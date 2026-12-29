"""Apply the public exterior color family to Jinwen's D dormitory mesh."""

import numpy as np


PALETTE = {
    "warm_facade": ("淺褐色宿舍牆面", "#BEA58E"),
    "window": ("推定深灰色窗凹面", "#575E61"),
    "roof": ("推定暖灰色屋面", "#A29990"),
    "base": ("中性灰色展示底座", "#8C8983"),
}


def classify(triangles):
    """Use the original curved facade and the backs of its modeled recesses."""
    x, y, z = triangles.transpose(2, 0, 1)
    materials = np.full(len(triangles), "warm_facade", dtype="<U16")
    tolerance = 0.02

    def between(axis, lower, upper):
        return np.all((axis >= lower - tolerance) & (axis <= upper + tolerance), axis=1)

    for centers, width, rows, height in (
        (np.arange(-61, 63, 8), 4.8, (5, 13, 21, 29, 37, 45), 4.2),
        (np.arange(-62, 64, 5.2), 4.2, (54, 61, 68), 3.5),
    ):
        for center in centers:
            angle = np.arctan(-0.0068 * center)
            dx = x - center
            dy = y - (10.4 - 0.0034 * center ** 2)
            offset = np.cos(angle) * dx + np.sin(angle) * dy
            depth = -np.sin(angle) * dx + np.cos(angle) * dy
            window_back = between(depth, 1.9, 1.9) & between(offset, -width / 2, width / 2)
            for bottom in rows:
                materials[window_back & between(z, bottom, bottom + height)] = "window"

    entrance = between(x, -8.5, 8.5) & between(y, 13.2, 13.2) & between(z, 3, 11)
    materials[entrance] = "window"

    # The public photo describes the facade. Flat roof color is an estimate.
    upper_horizontal = (np.min(z, axis=1) >= 72.5 - tolerance) & (np.ptp(z, axis=1) <= tolerance)
    materials[upper_horizontal] = "roof"

    steps = between(x, -13, 13) & between(y, -3.85, 2.05) & between(z, 2.8, 5.7)
    materials[steps | (np.max(z, axis=1) <= 3 + tolerance)] = "base"
    return materials
