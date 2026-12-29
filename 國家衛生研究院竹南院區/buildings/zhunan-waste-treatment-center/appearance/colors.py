"""Color the existing waste-center exterior with a partly inferred palette."""

import numpy as np


PALETTE = {
    "wall": ("近似暖白方格外牆", "#DADAD0"),
    "door": ("推定中性灰捲門", "#868A86"),
    "glass": ("推定灰綠入口窗面", "#5E6863"),
    "roof": ("推定淺灰屋面", "#C4C7C1"),
    "base": ("灰米色展示底座", "#918F84"),
}

TOLERANCE_MM = 0.015


def within(axis, lower, upper):
    return (axis.min(axis=1) >= lower - TOLERANCE_MM) & (
        axis.max(axis=1) <= upper + TOLERANCE_MM
    )


def on_plane(axis, location):
    return within(axis, location, location)


def classify(triangles):
    """Use the existing shallow recesses for the doors and entrance glazing."""
    x, y, z = triangles.transpose(2, 0, 1)
    colors = np.full(len(triangles), "wall", dtype="<U5")
    colors[within(z, 0, 3)] = "base"
    colors[on_plane(z, 50.8) | on_plane(z, 34.8) | on_plane(z, 39.4)] = "roof"

    shutter_depth = within(y, -22.6, -22.525) & within(z, 3, 25.5)
    for center, width in ((-10, 35), (34, 42)):
        panel = within(x, center - width / 2, center + width / 2)
        colors[panel & shutter_depth] = "door"

    window_depth = on_plane(y, -13.7) & within(z, 4.5, 16)
    for center in (-64, -57, -50):
        panel = within(x, center - 2.75, center + 2.75)
        colors[panel & window_depth] = "glass"
    return colors.tolist()
