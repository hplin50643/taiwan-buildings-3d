"""Apply photographed facade materials to the published entrance wing mesh."""

import numpy as np


PALETTE = {
    "brick": ("暖紅褐色磚面", "#AE8474"),
    "frame": ("淺灰白立面框與柱", "#CCCBC3"),
    "fin": ("棕褐色立面豎片", "#946C5D"),
    "glazing": ("深藍灰玻璃", "#476672"),
    "roof": ("推定暖灰屋面", "#83807A"),
    "base": ("灰色展示底座", "#8C8980"),
}


def classify(triangles):
    """Color modeled surfaces using the extents of their original components."""
    x, y, z = triangles.transpose(2, 0, 1)
    materials = np.full(len(triangles), "brick", dtype="<U16")
    tolerance = 0.015

    def between(axis, lower, upper):
        return np.all((axis >= lower - tolerance) & (axis <= upper + tolerance), axis=1)

    def plane(axis, value):
        return between(axis, value, value)

    # Color the projecting pale name panel and the horizontal frame above the arcade.
    materials[between(x, -67, -53) & between(y, -18.2, -13) & between(z, 33, 80.8)] = "frame"
    materials[between(x, -67.5, 61.5) & between(y, -21.3, -12.7) & between(z, 31.4, 33.8)] = "frame"

    for center in (-39, -13, 13, 39):
        shell = between(x, center - 12.4, center + 12.4) & between(y, -18.2, -13)
        materials[shell & between(z, 33, 80.8)] = "frame"
        for bottom, height in ((35.2, 13.2), (50, 13.2), (64.8, 13.7)):
            bay = between(x, center - 11, center + 11) & between(z, bottom, bottom + height)
            materials[bay & plane(y, -16.25)] = "glazing"
            for offset, width in ((-9.6, 1.2), (-5.2, 2), (1.4, 1.65), (7.2, 1.7)):
                fin = between(x, center + offset - width / 2, center + offset + width / 2)
                materials[bay & fin & between(y, -19.3, -16.1)] = "fin"

    materials[plane(y, -11.85) & between(x, -61, 11.5) & between(z, 22, 29)] = "glazing"
    materials[plane(y, -5.2) & between(x, 19, 41) & between(z, 4.2, 16.2)] = "glazing"

    # The glazed tower wraps onto its modeled right return.
    tower_front = between(x, 54.7, 67.3) & between(z, 5.4, 82.2)
    materials[tower_front & plane(y, -13.75)] = "glazing"
    materials[plane(x, 67.65) & between(y, -12.5, 14.5) & between(z, 6, 80.7)] = "glazing"
    mullions = between(x, 56.75, 57.85) | between(x, 64.15, 65.25)
    rails = np.logical_or.reduce(
        [between(z, height, height + 1.2) for height in (17, 29.7, 42.4, 55.1, 67.8)]
    )
    materials[tower_front & between(y, -15.2, -13.6) & (mullions | rails)] = "frame"

    # Match the actual cylindrical columns and the pale two-column canopy.
    canopy = between(x, 12.5, 47.5) & between(y, -35, -13) & between(z, 17.1, 19.6)
    materials[canopy] = "frame"
    columns = [(-17, position, 2.15, 34.5) for position in (-64, -38, -12, 14, 40, 64)]
    columns.extend([(-32, 15, 1.9, 18.6), (-32, 45, 1.9, 18.6)])
    for center_y, center_x, radius, top in columns:
        column = np.all(
            (x - center_x) ** 2 + (y - center_y) ** 2 <= (radius + tolerance) ** 2,
            axis=1,
        )
        materials[column & between(z, 2.8, top)] = "frame"

    materials[plane(z, 81.8) | plane(z, 86)] = "roof"
    roof_screen = between(y, 0.75, 17.25) & between(z, 81.2, 86.5)
    materials[roof_screen] = "roof"
    materials[np.max(z, axis=1) <= 3 + tolerance] = "base"
    return materials
