"""Color the East Campus Business Building without changing its STL mesh."""

import numpy as np


PALETTE = {
    "walls": ("灰白外牆", "#D6D6CD"),
    "glass": ("中央低彩度灰藍玻璃", "#647C84"),
    "mullions": ("中央銀灰窗框", "#B2B8B5"),
    "balcony": ("凹陽台近似灰", "#A2A39A"),
    "roof": ("弧頂與平台近似灰", "#909592"),
    "base": ("模型基座與入口階步", "#797D75"),
}


def classify(triangles):
    x, y, z = triangles.mean(axis=1).T
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    margin = 0.04
    labels = np.full(len(triangles), "walls", dtype=object)

    def in_range(axis, lower, upper):
        return (low[:, axis] >= lower - margin) & (high[:, axis] <= upper + margin)

    glazed_core = in_range(0, -5.5, 5.5) & in_range(2, 8, 117)
    glass_backing = glazed_core & in_range(1, -20.3, -20.3)
    labels[glass_backing] = "glass"
    frame_front = glazed_core & (y < -20.65)
    vertical_frames = in_range(0, -4, -3) | in_range(0, 3, 4)
    horizontal_frames = np.zeros(len(triangles), dtype=bool)
    for level in range(12, 117, 9):
        horizontal_frames |= in_range(2, level, level + 1)
    labels[frame_front & (vertical_frames | horizontal_frames)] = "mullions"

    balcony_bays = in_range(0, -32, -12) | in_range(0, 12, 32)
    balcony_openings = np.zeros(len(triangles), dtype=bool)
    for level in range(10, 114, 13):
        balcony_openings |= in_range(2, level, level + 9)
    labels[balcony_bays & balcony_openings & in_range(1, -7, -7)] = "balcony"

    cross = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = cross[:, 2] > 0.45 * np.linalg.norm(cross, axis=1)
    roof_curve = in_range(0, -11, 11) & in_range(1, 7, 25) & (z > 128.0)
    labels[(upward & (z >= 122.99)) | roof_curve] = "roof"

    labels[high[:, 2] <= 3.001] = "base"
    labels[(y < -28.9) & (z < 5.65) & (np.abs(x) <= 17.6)] = "base"
    return labels
