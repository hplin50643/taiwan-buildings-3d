"""Color the original entrance-section STL using visible facade materials."""

import numpy as np


PALETTE = {
    "brick": ("紅棕色外牆", "#965B4D"),
    "stone": ("門廊淺灰米色石面", "#ADA69A"),
    "tower_glazing": ("塔樓藍灰色玻璃", "#587E9B"),
    "window_glazing": ("翼段窗與入口深藍灰色", "#41576B"),
    "frame": ("深灰色窗框", "#3E454B"),
    "roof": ("推定灰褐色平屋面", "#77716A"),
    "base": ("灰色展示底座", "#8D8A81"),
}


def classify(triangles):
    """Assign materials by the boundaries in the original construction script."""
    x, y, z = triangles.transpose(2, 0, 1)
    materials = np.full(len(triangles), "brick", dtype="<U16")
    tolerance = 0.015

    def between(axis, lower, upper):
        return np.all((axis >= lower - tolerance) & (axis <= upper + tolerance), axis=1)

    def plane(axis, value):
        return between(axis, value, value)

    # The published mesh only models a section. Continue its brick color across
    # the blank rear and end cuts, without inventing windows or other features.
    materials[plane(z, 81.8) | plane(z, 95.8)] = "roof"

    # The central portal projects in front of the brick face.
    canopy = between(x, -22, 22) & between(y, -25, -8) & between(z, 34, 41)
    materials[canopy] = "stone"
    for center in (-18, 18):
        cylinder = np.all((x - center) ** 2 + (y + 18) ** 2 <= (4.4 + tolerance) ** 2, axis=1)
        materials[cylinder & between(z, 2.8, 35.3)] = "stone"

    # Recessed backs act as opaque glass for the miniature.
    materials[plane(y, 1) & between(x, -12, 12) & between(z, 3, 36)] = "window_glazing"
    materials[plane(y, -0.5) & between(z, 11, 77)] = "window_glazing"
    materials[plane(y, -6) & between(x, -9, 9) & between(z, 43, 80)] = "tower_glazing"

    # Existing crossbars occupy distinct surfaces in front of the glazing.
    front_of_glass = between(y, -9.1, -6) & between(x, -9.5, 9.5)
    vertical_frame = between(x, -0.7, 0.7) & between(z, 43, 80)
    horizontal_frame = np.logical_or.reduce(
        [between(z, height, height + 1.3) for height in (52, 65, 77)]
    )
    materials[front_of_glass & (vertical_frame | horizontal_frame)] = "frame"

    materials[np.max(z, axis=1) <= 3 + tolerance] = "base"
    return materials
