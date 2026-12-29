"""Color the existing arched workshop from documented exterior materials."""

import numpy as np


PALETTE = {
    "shell": ("銀灰鍍鋅浪板弧殼", "#BDC5C3"),
    "steel": ("灰色外肋與鋼構", "#777F7E"),
    "deck": ("示意暖褐木平台與踏步", "#9A7657"),
    "base": ("灰米色展示底座", "#928D7F"),
}

TOLERANCE_MM = 0.025


def within(axis, lower, upper):
    return (axis.min(axis=1) >= lower - TOLERANCE_MM) & (
        axis.max(axis=1) <= upper + TOLERANCE_MM
    )


def classify(triangles):
    """Preserve all faces and separate the model's curved skin, frame and deck."""
    x, y, z = triangles.transpose(2, 0, 1)
    radius = np.hypot(y, z - 2.8)
    colors = np.full(len(triangles), "shell", dtype="<U5")
    colors[radius.max(axis=1) < 41.17] = "steel"
    for center in (-62, -42, -21, 0, 21, 42, 62):
        rib = within(x, center - 0.8, center + 0.8)
        colors[rib & (radius.max(axis=1) > 44.15)] = "steel"

    colors[within(z, 0, 3)] = "base"
    deck = within(x, -38, 38) & within(y, -54, -40.5) & within(z, 3, 4.8)
    deck &= z.max(axis=1) > 3 + TOLERANCE_MM
    colors[deck] = "deck"
    return colors.tolist()
