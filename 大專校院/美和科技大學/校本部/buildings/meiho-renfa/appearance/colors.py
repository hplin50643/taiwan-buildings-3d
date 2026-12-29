"""Apply a documented North Campus display palette to Renfa's original mesh."""

import math

import numpy as np


PALETTE = {
    "wall": ("同時段北校區示意灰白牆面", "#CFCDC0"),
    "glazing": ("低彩度綠灰窗帶示意", "#5D7D79"),
    "frames": ("銀灰窗框示意", "#ADBAAE"),
    "trim": ("暖淺灰簷與門廊示意", "#B6B2A5"),
    "roof": ("灰色平台頂面示意", "#90958E"),
    "base": ("底座與階步灰", "#777C73"),
}


def classify(triangles):
    """Use the existing circular glazing and three dark left-wing bands."""
    x, y, z = triangles.mean(axis=1).T
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    margin = 0.04
    labels = np.full(len(triangles), "wall", dtype=object)

    def in_range(axis, lower, upper):
        return (low[:, axis] >= lower - margin) & (high[:, axis] <= upper + margin)

    left_levels = np.zeros(len(triangles), dtype=bool)
    for level in (9, 24, 39):
        left_levels |= in_range(2, level, level + 6)
    left_band = in_range(0, -63.5, 17.5) & left_levels
    labels[left_band & in_range(1, -11, -11)] = "glazing"
    left_frames = np.zeros(len(triangles), dtype=bool)
    for center in range(-58, 14, 12):
        left_frames |= in_range(0, center - 0.65, center + 0.65)
    labels[left_band & left_frames & (y < -12.49)] = "frames"

    # The circular band is a shallow annular recess on the existing drum.
    radial_vertices = np.linalg.norm(triangles[:, :, :2] - [37, -5], axis=2)
    inner_ring = (radial_vertices.min(axis=1) >= 23.31) & (radial_vertices.max(axis=1) <= 23.46)
    front_drum = high[:, 1] <= -5 + margin
    drum_levels = np.zeros(len(triangles), dtype=bool)
    for level in (27, 40, 53):
        drum_levels |= in_range(2, level, level + 5.5)
    labels[inner_ring & front_drum & drum_levels] = "glazing"
    drum_frames = np.zeros(len(triangles), dtype=bool)
    for degree in range(195, 351, 19):
        angle = math.radians(degree)
        center_x = 37 + 24.1 * math.cos(angle)
        center_y = -5 + 24.1 * math.sin(angle)
        drum_frames |= in_range(0, center_x - 0.55, center_x + 0.55) & in_range(
            1, center_y - 0.55, center_y + 0.55
        )
    labels[drum_frames & drum_levels] = "frames"

    entry_canopy = in_range(0, 12.5, 57.5) & (y < -12.5) & in_range(2, 19, 21)
    entry_piers = (in_range(0, 14.25, 17.75) | in_range(0, 56.25, 59.75)) & (y < -18.05)
    labels[entry_canopy | (entry_piers & in_range(2, 3, 21))] = "trim"
    drum_eave = (x >= 11) & (x <= 63) & (y < 0) & in_range(2, 60.4, 62.1)
    labels[drum_eave] = "trim"

    cross = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = cross[:, 2] > 0.55 * np.linalg.norm(cross, axis=1)
    labels[upward & (z > 52.18)] = "roof"
    labels[(high[:, 2] <= 3.001) | ((y < -31.6) & (z < 5.1))] = "base"
    return labels
