"""Color the existing Meiho Bangxing Building STL."""

import numpy as np


PALETTE = {
    "wall": ("推定暖淺灰牆面", "#BBB7AB"),
    "red": ("低樓層赤褐牆板", "#9E5D50"),
    "pale_columns": ("淺色立柱與簷帶", "#D4D3C9"),
    "glazing": ("深灰藍窗面與門洞", "#53696D"),
    "roof": ("推定中灰屋頂與雨遮", "#858A84"),
    "base": ("中性灰底座與階步", "#717773"),
}


def classify(triangles):
    x, y, z = triangles.mean(axis=1).T
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    margin = 0.04
    labels = np.full(len(triangles), "wall", dtype=object)

    def in_range(axis, minimum, maximum):
        return (low[:, axis] >= minimum - margin) & (high[:, axis] <= maximum + margin)

    front = y <= -13.48
    labels[front & in_range(2, 3, 42.9)] = "red"
    pillar_faces = np.zeros(len(triangles), dtype=bool)
    for column_x in range(-59, 61, 13):
        pillar_faces |= in_range(0, column_x - 0.9, column_x + 0.9)
    labels[front & pillar_faces & in_range(2, 3, 62)] = "pale_columns"

    # Recess backings are existing solid faces, including the five side openings.
    window_backings = in_range(1, -11.85, -11.8) & in_range(2, 8, 63)
    side_windows = in_range(0, 64.5, 64.5) & in_range(1, -2, 18) & in_range(2, 8, 62)
    entrance = in_range(1, -9.5, -9.5) & in_range(0, -36, -20) & in_range(2, 3, 12)
    labels[window_backings | side_windows | entrance] = "glazing"

    labels[in_range(2, 65, 67)] = "pale_columns"
    labels[low[:, 2] >= 66.5 - margin] = "roof"
    canopy = (y < -14.5) & in_range(0, -44.5, -11.5) & in_range(2, 10.5, 14.5)
    labels[canopy] = "roof"
    labels[high[:, 2] <= 3.001] = "base"
    labels[(y < -29) & (z < 5.1) & (x > -47) & (x < -9)] = "base"
    return labels
