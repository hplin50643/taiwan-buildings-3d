"""Color the original TNUA Research Building downhill section."""

import numpy as np


PALETTE = {
    "gray_wall": ("灰色混凝土牆面", "#A09E95"),
    "brick": ("低層赤褐磚牆", "#93584A"),
    "glass": ("深灰綠窗面", "#46585A"),
    "red_tiles": ("前段斜簷赤褐瓦", "#8A5546"),
    "roof_gray": ("平頂與頂部壓邊灰", "#70746F"),
    "stair": ("側階灰石色", "#9C9B91"),
    "base": ("底座灰石色", "#6A706D"),
}


def classify(triangles):
    """Assign colors in the STL coordinate system without splitting faces."""
    x, y, z = triangles.mean(axis=1).T
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    margin = 0.035
    labels = np.full(len(triangles), "gray_wall", dtype=object)

    def in_range(axis, lower, upper):
        return (low[:, axis] >= lower - margin) & (high[:, axis] <= upper + margin)

    def in_bands(axis, bands):
        mask = np.zeros(len(triangles), dtype=bool)
        for start, end in bands:
            mask |= in_range(axis, start, end)
        return mask

    # The construction notes place two brick levels below the four gray rows.
    # Extend that color to the lower return, while keeping cropped planes gray.
    downhill_face = y < -44.9
    visible_return = (x < -42.8) & (y < 49.8)
    lower = in_range(2, 3, 42)
    labels[(downhill_face | visible_return) & lower] = "brick"

    front_openings = [(7.2, 19.5), (25.2, 37.5), (47.5, 58.7), (64.5, 75.7), (81.5, 92.7), (98.2, 109.4)]
    front_glass = in_range(1, -45, -45) & in_bands(2, front_openings)
    side_openings = [(11, 23), (30, 42), (49, 61), (70, 82.8), (88, 96.7), (109, 119)]
    side_glass = in_range(0, -41, -41) & in_bands(2, side_openings + [(72, 80.7)])
    low_bay_glass = in_range(0, -46.5, -46.5) & in_bands(2, [(18, 28), (38, 48)])
    labels[front_glass | side_glass | low_bay_glass] = "glass"

    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = normals[:, 2] > 0.5 * np.linalg.norm(normals, axis=1)
    flat_roofs = upward & (z >= 86.46) & (y >= -26.95)
    labels[flat_roofs] = "roof_gray"
    tile_slope = in_range(0, -30.5, 30.5) & in_range(1, -53, -27) & in_range(2, 111.1, 123.72)
    tile_roll = in_range(0, -31.75, 31.75) & in_range(1, -54.7, -51.3) & in_range(2, 110.8, 114.2)
    labels[(tile_slope & upward) | tile_roll] = "red_tiles"

    labels[(x < -47.8) & (z > 3) & (z <= 52.65)] = "stair"
    labels[high[:, 2] <= 3.001] = "base"
    return labels
