"""Assign colors to the published Schutte Memorial Building STL faces."""

import numpy as np


PALETTE = {
    "rear_wall": ("推定灰色外牆", "#92938D"),
    "light_concrete": ("淺灰混凝土與梯間面板", "#D5D5C9"),
    "aggregate": ("深灰石粒立面與立柱", "#656862"),
    "glass": ("藍灰玻璃", "#71868D"),
    "frames": ("銀灰窗框", "#B6BEBD"),
    "spandrel": ("灰綠窗下不透明板", "#9CA7A3"),
    "theatre_glass": ("劇場入口灰藍玻璃", "#526B70"),
    "theatre_yellow": ("入口左側暖黃色飾面", "#CCA137"),
    "roof": ("推定灰色屋面", "#898B84"),
    "base": ("模型底座與石階", "#666F72"),
}


def classify(triangles):
    """Label the original STL triangles in model coordinates and winding order."""
    x, y, z = triangles.mean(axis=1).T
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    margin = 0.04
    labels = np.full(len(triangles), "rear_wall", dtype=object)

    def in_range(axis, minimum, maximum):
        return (low[:, axis] >= minimum - margin) & (high[:, axis] <= maximum + margin)

    def in_bands(axis, bands):
        mask = np.zeros(len(triangles), dtype=bool)
        for start, end in bands:
            mask |= in_range(axis, start, end)
        return mask

    # Principal elevation. Window backings, mullions and spandrels already exist
    # as separate planar surfaces in the STL.
    south = (y < -20.45) & (x < 43) & (z > 3)
    labels[south] = "light_concrete"
    south_windows = (
        south
        & in_bands(0, [(-57, -29), (-23, 5), (11, 39)])
        & in_range(2, 6, 114)
    )
    labels[south_windows] = "glass"
    window_levels = [8, 27, 46, 65, 84, 103]
    opaque_strips = in_bands(2, [(h + 12, h + 17.5) for h in window_levels])
    labels[south_windows & opaque_strips & (y < -23.0)] = "spandrel"
    south_mullions = in_bands(
        0,
        [
            (bay + offset - 0.55, bay + offset + 0.55)
            for bay in (-43, -9, 25)
            for offset in (-11, -7, -3, 1, 5, 9)
        ],
    )
    south_transoms = in_bands(2, [(h + 10, h + 11.2) for h in window_levels])
    labels[south_windows & (south_mullions | south_transoms) & (y < -23.0)] = "frames"
    pier_half_width = np.clip(2 + (z - 103) / 3, 2, 6)
    distance_to_pier = np.minimum(np.abs(x + 26), np.abs(x - 8))
    south_piers = south & (y < -22.9) & (z >= 4) & (z <= 115.02)
    labels[south_piers & (distance_to_pier <= pier_half_width + margin)] = "aggregate"

    # Side stair bay. Opaque projections and the flanking concrete piers stay
    # pale, distinct from the window recess and the exposed aggregate.
    east = (x > 39.48) & (z >= 20) & (z < 118.3)
    labels[east] = "aggregate"
    stair_windows = east & in_range(1, -7.5, 21.5) & in_range(2, 23, 112)
    labels[stair_windows] = "glass"
    stair_mullions = in_bands(1, [(k - 0.5, k + 0.5) for k in (-6, 0, 6, 12, 18)])
    stair_transoms = in_bands(2, [(k, k + 1) for k in range(25, 110, 10)])
    labels[stair_windows & (stair_mullions | stair_transoms) & (x > 41.5)] = "frames"
    stair_piers = in_bands(1, [(-12.5, -7.5), (21.5, 26.5)])
    stair_panels = (x > 42) & in_range(1, 1, 13) & in_bands(2, [(36, 46), (64, 74), (92, 102)])
    labels[(east & stair_piers) | stair_panels] = "light_concrete"

    low_wing = (x > 35) & in_range(2, 18, 21)
    labels[low_wing] = "light_concrete"
    entrance_windows = (x > 55.25) & in_range(1, -29, 39) & in_range(2, 5, 16)
    labels[entrance_windows] = "theatre_glass"
    wing_mullions = in_bands(1, [(k - 0.6, k + 0.6) for k in range(-26, 39, 8)])
    new_door_mullions = (x > 60.45) & in_bands(
        1, [(k - 0.6, k + 0.6) for k in (-29, -21, -13)]
    )
    labels[entrance_windows & (wing_mullions | new_door_mullions)] = "frames"

    # The official detail shows yellow at the left entry jamb, pale tile at the
    # canopy, and dark stone steps. The original mesh has no separate signage.
    entry_jamb = (x >= 60.4) & in_range(1, -32.5, -30.5) & (z > 4) & (z < 16.3)
    labels[entry_jamb] = "theatre_yellow"
    labels[high[:, 2] <= 3.001] = "base"
    labels[(x > 62.8) & (z < 6.5) & (y > -34) & (y < -7)] = "base"

    cross = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    upward = cross[:, 2] > 0.5 * np.linalg.norm(cross, axis=1)
    labels[upward & (z > 118.25)] = "roof"
    labels[(z > 118.25) & ~upward & (x > -38) & (x < -8) & (y > 3) & (y < 27)] = "light_concrete"
    return labels
