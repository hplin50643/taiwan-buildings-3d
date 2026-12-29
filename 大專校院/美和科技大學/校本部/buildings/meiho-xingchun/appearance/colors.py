"""Color the existing Xingchun Building mesh using photographed materials."""

import numpy as np


PALETTE = {
    "cream": ("米黃淺色主牆", "#D4C7AA"),
    "green_glass": ("灰綠玻璃", "#507B77"),
    "window_frames": ("淺灰鋁窗框", "#B9BDB1"),
    "gallery": ("陽台內側暖灰", "#A69D86"),
    "stone": ("入口石色墩柱近似", "#A99B83"),
    "roof": ("屋冠與平台淺灰近似", "#A8ADA4"),
    "base": ("底座與階步灰", "#777B71"),
}


def classify(triangles):
    x, y, z = triangles.mean(axis=1).T
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    margin = 0.04
    labels = np.full(len(triangles), "cream", dtype=object)

    def in_range(axis, lower, upper):
        return (low[:, axis] >= lower - margin) & (high[:, axis] <= upper + margin)

    gallery_recesses = np.zeros(len(triangles), dtype=bool)
    for level in range(19, 110, 10):
        gallery_recesses |= in_range(2, level, level + 6.3)
    labels[gallery_recesses & in_range(1, -10, -10)] = "gallery"

    for center, top in [(-23, 104), (23, 119)]:
        curtain_wall = in_range(0, center - 7, center + 7) & in_range(2, 11, top - 5)
        backing = in_range(1, -23.25, -23.25)
        labels[curtain_wall & backing] = "green_glass"
        mullions = (
            in_range(0, center - 5.55, center - 4.45)
            | in_range(0, center + 4.45, center + 5.55)
        )
        transoms = np.zeros(len(triangles), dtype=bool)
        for level in range(16, top - 4, 7):
            transoms |= in_range(2, level, level + 1.1)
        labels[curtain_wall & (y < -24.0) & (mullions | transoms)] = "window_frames"

    side_openings = np.zeros(len(triangles), dtype=bool)
    for level in range(20, 111, 11):
        side_openings |= in_range(2, level, level + 6)
    labels[in_range(0, 53.5, 53.5) & side_openings] = "green_glass"

    center_pylons = in_range(0, -57.5, -36.5) | in_range(0, 36.5, 57.5)
    labels[center_pylons & (y < -14) & in_range(2, 3, 30.6)] = "stone"
    entry_columns = ((np.abs(x - 10) <= 1.25) | (np.abs(x + 10) <= 1.25)) & (y < -31.6)
    labels[entry_columns & in_range(2, 3, 15.3)] = "stone"

    cross = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = cross[:, 2] > 0.5 * np.linalg.norm(cross, axis=1)
    labels[upward & (z >= 110.75)] = "roof"
    labels[high[:, 2] <= 3.001] = "base"
    labels[(y < -34) & (np.abs(x) < 24.05) & (z < 6.35)] = "base"
    return labels
