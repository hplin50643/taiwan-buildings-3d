"""Map the photographed chapel finish to its original exterior mesh."""

import numpy as np


PALETTE = {
    "wood": ("紅棕木飾曲殼", "#A45234"),
    "white": ("淺灰白外框與承台", "#E0E0D8"),
    "sky": ("灰藍十字天窗", "#58747D"),
    "glass": ("深灰藍窗面", "#354E57"),
    "door": ("暖金褐主入口", "#AC7E3B"),
    "cross": ("淡金白屋頂十字架", "#E1D9C1"),
    "base": ("灰米色展示地形", "#A3A396"),
}

FLOOR_MM = 12.9
LENGTH_MM = 122.5
FRONT_MM = LENGTH_MM / 2
TOLERANCE_MM = 0.02


def within(axis, lower, upper):
    return (axis.min(axis=1) >= lower - TOLERANCE_MM) & (
        axis.max(axis=1) <= upper + TOLERANCE_MM
    )


def on_plane(axis, position):
    return within(axis, position, position)


def classify(triangles):
    """Assign finish keys without splitting any original STL faces."""
    vertices = triangles.astype(np.float64)
    x, y, z = vertices.transpose(2, 0, 1)
    center_x, center_y, center_z = vertices.mean(axis=1).T
    normals = np.cross(vertices[:, 1] - vertices[:, 0], vertices[:, 2] - vertices[:, 0])
    slopes = normals[:, 2] / np.linalg.norm(normals, axis=1)
    keys = np.full(len(triangles), "white", dtype="<U5")
    keys[within(z, 0, FLOOR_MM - 0.7)] = "base"

    # As in the builder's traced plan, the ridge shifts slightly along the long axis.
    sample_rows = (np.array([790, 860, 930, 980, 1040, 1100, 1170, 1240, 1304]) - 1047) * LENGTH_MM / 514
    sample_centers = (np.array([402, 402.5, 399, 399, 401.5, 402.5, 403.5, 403, 402.5]) - 400) * LENGTH_MM / 514
    ridge_x = np.interp(center_y, sample_rows, sample_centers)
    cross_y = (0.365 - 0.5) * LENGTH_MM
    side_portal = (np.abs(center_x) > 37.4) & (center_y > -21.2) & (center_y < -10.65)
    side_portal &= center_z < 24
    curved_shell = (slopes > 0.035) & (center_z > 14.85) & (center_y < FRONT_MM - 1.45)
    curved_shell &= ~side_portal
    keys[curved_shell] = "wood"
    ridge_distance = np.abs(center_x - ridge_x)
    cross_distance = np.abs(center_y - cross_y)
    keys[curved_shell & ((ridge_distance < 2.95) | (cross_distance < 5.45))] = "white"
    keys[curved_shell & ((ridge_distance < 2.25) | (cross_distance < 4.55))] = "sky"

    # The portal is its original recessed plane, surrounded by the existing light frame.
    front_glass = on_plane(y, FRONT_MM - 0.55 * 3.5) & within(x, -18.55, 18.55)
    front_glass &= within(z, FLOOR_MM + 0.35 * 3.5, FLOOR_MM + 5.7 * 3.5)
    keys[front_glass] = "glass"
    door = front_glass & within(x, -3.15, 3.15)
    door &= within(z, FLOOR_MM + 0.35 * 3.5, FLOOR_MM + 3.15 * 3.5)
    keys[door] = "door"

    for side in (-1, 1):
        side_glass = on_plane(side * x, 12.6 * 3.5) & within(y, -18.9, -12.95)
        keys[side_glass & within(z, FLOOR_MM + 0.15 * 3.5, FLOOR_MM + 2.65 * 3.5)] = "glass"
    for lower, upper in ((-10, -8), (-2.7, -1.1), (10, 12)):
        lower_window = on_plane(x, 10.8 * 3.5) & within(y, lower * 3.5, upper * 3.5)
        keys[lower_window & within(z, FLOOR_MM - 2.4 * 3.5, FLOOR_MM - 0.8 * 3.5)] = "glass"

    crown_y = (0.31 - 0.5) * LENGTH_MM
    crown = within(x, -3.85, 3.85) & within(y, crown_y - 0.77, crown_y + 0.77)
    crown &= within(z, FLOOR_MM + 14.6 * 3.5, FLOOR_MM + 17.8 * 3.5)
    on_cross_face = on_plane(y, crown_y - 0.77) | on_plane(y, crown_y + 0.77)
    on_cross_face |= on_plane(x, -0.7) | on_plane(x, 0.7)
    on_cross_face |= within(z, 66.45, FLOOR_MM + 17.8 * 3.5)
    keys[crown & on_cross_face] = "cross"
    return keys.tolist()
