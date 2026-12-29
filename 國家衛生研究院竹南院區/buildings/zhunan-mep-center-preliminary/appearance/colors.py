"""Assign interpreted facade and roof colors to the original low-rise mass."""

import numpy as np


PALETTE = {
    "wall": ("推定淡米灰立面與屋緣", "#DBD8CC"),
    "roof": ("淺灰平屋面", "#C6C9C1"),
    "base": ("灰米色展示底座", "#918F84"),
}


def classify(triangles):
    """Keep the original mesh and differentiate the two modeled roof planes."""
    z = triangles[:, :, 2]
    colors = np.full(len(triangles), "wall", dtype="<U5")
    colors[z.max(axis=1) <= 3.015] = "base"
    low_roof = (np.abs(z - 21.5) <= 0.015).all(axis=1)
    raised_roof = (np.abs(z - 23.5) <= 0.015).all(axis=1)
    colors[low_roof | raised_roof] = "roof"
    return colors.tolist()
