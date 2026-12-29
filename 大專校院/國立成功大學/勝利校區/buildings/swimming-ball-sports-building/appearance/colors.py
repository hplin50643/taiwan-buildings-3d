"""Map the existing G015 mesh to the colors visible on the completed venue."""

import numpy as np


PALETTE = {
    "wall": ("淺暖灰外牆與高框架", "#D7D5CA"),
    "louver": ("深灰水平百葉", "#6A706D"),
    "screen": ("百葉後方深灰底面", "#474D4B"),
    "glass": ("灰藍玻璃與開口凹面", "#475458"),
    "fin": ("淺灰直向遮陽構件", "#BCBFB6"),
    "roof": ("推定中性屋面", "#AAAFA7"),
    "base": ("展示底座", "#868984"),
}

TOLERANCE_MM = 0.015


def within(axis, lower, upper):
    return (axis.min(axis=1) >= lower - TOLERANCE_MM) & (
        axis.max(axis=1) <= upper + TOLERANCE_MM
    )


def on_plane(axis, location):
    return within(axis, location, location)


def in_louver_row(z, final_row):
    row = np.rint((z.min(axis=1) - 8) / 3)
    height = 8 + row * 3
    return (row >= 0) & (height <= final_row) & within(z, height, height + 1.25)


def classify(triangles):
    """Assign color keys to the unchanged exterior triangles."""
    x, y, z = triangles.astype(np.float64).transpose(2, 0, 1)
    colors = np.full(len(triangles), "wall", dtype="<U6")
    colors[within(z, 0, 3)] = "base"

    roof = on_plane(z, 81) & within(x, -66, 66) & within(y, -32, 66)
    roof |= on_plane(z, 65) & within(x, -65.5, 29.5) & within(y, -63.5, -10.5)
    roof |= on_plane(z, 85.9) & within(x, 40, 64) & within(y, -65, -13)
    colors[roof] = "roof"

    # Dark backing behind the continuous corner screen is separate from the slats.
    screen_span = within(z, 8, 81.25)
    screen_front = on_plane(y, -65) & within(x, 40, 64)
    screen_side = on_plane(x, 64) & within(y, -65, -13)
    colors[screen_span & (screen_front | screen_side)] = "screen"
    corner_slat_front = within(y, -66.4, -65) & within(x, 40, 64)
    corner_slat_side = within(x, 64, 65.2) & within(y, -65, -13)
    colors[in_louver_row(z, 80) & (corner_slat_front | corner_slat_side)] = "louver"

    for center in (-54, -30, -6):
        lower_panel = within(x, center - 8.5, center + 8.5)
        colors[lower_panel & on_plane(y, -64) & within(z, 8, 42.25)] = "screen"
        colors[lower_panel & within(y, -65.2, -64) & in_louver_row(z, 41)] = "louver"

    # Match the existing modeled cut planes. Returns between windows stay wall-colored.
    for center in (-53, -31, -9, 13):
        front_glass = on_plane(y, -62.45) & within(x, center - 6.75, center + 6.75)
        colors[front_glass & within(z, 47, 59)] = "glass"
    for center in (-26, -13, 0, 13, 26, 39, 52):
        side_glass = on_plane(x, 65) & within(y, center + 2, center + 9)
        colors[side_glass & within(z, 46, 75)] = "glass"
        fin = within(x, 66, 69) & within(y, center - 0.9, center + 0.9)
        colors[fin & within(z, 41, 81)] = "fin"
    for center in (-20, -2, 16, 34, 52):
        lower_glass = on_plane(x, 65) & within(y, center - 5.5, center + 5.5)
        colors[lower_glass & within(z, 5, 21)] = "glass"
    return colors.tolist()
