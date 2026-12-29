"""Assign the library's brick, trim, glazing and roof colors to its STL."""

import numpy as np


PALETTE = {
    "brick": ("低彩度磚紅外牆", "#9C574A"),
    "concrete": ("灰色樓板帶與屋簷", "#8E9691"),
    "glazing": ("灰藍窗面", "#4E6567"),
    "portal": ("門廊淺石色", "#BDB5A4"),
    "vehicle_opening": ("低坡端深灰車道凹面", "#454847"),
    "solar": ("光電板深藍灰", "#344652"),
    "solar_frame": ("光電棚架灰", "#737E80"),
    "skylight": ("採光曲帶灰藍近似", "#93A4A6"),
    "base": ("模型底座與入口坪面", "#767972"),
}


def classify(triangles):
    """Use the construction script's local facade and canopy coordinates."""
    local = (triangles - np.array([0, 0, 1.6], dtype=np.float32)) / 1.15
    x, y, z = local.mean(axis=1).T
    low = local.min(axis=1)
    high = local.max(axis=1)
    margin = 0.035
    labels = np.full(len(triangles), "brick", dtype=object)

    def in_range(axis, minimum, maximum):
        return (low[:, axis] >= minimum - margin) & (high[:, axis] <= maximum + margin)

    def in_heights(intervals):
        mask = np.zeros(len(triangles), dtype=bool)
        for bottom, top in intervals:
            mask |= in_range(2, bottom, top)
        return mask

    frontage = y < -48.75
    front_belts = [(k, k + 0.24) for k in (8.1, 12.7, 17.3, 21.9, 26.4)]
    labels[frontage & in_heights(front_belts)] = "concrete"
    window_heights = [(2.6, 4.0), (5.4, 7.5), (9.4, 12.9), (13.7, 17.2), (18, 21.5), (22.3, 25.8)]
    window_backings = in_range(1, -48.88, -48.88) & in_heights(window_heights)
    labels[window_backings] = "glazing"

    opening = in_range(0, 57.4, 57.4) & in_range(1, -46.5, -36) & in_range(2, 0.15, 2.25)
    labels[opening] = "vehicle_opening"

    entrance = (y < -49.12) & in_range(0, 4.15, 19.45) & in_range(2, 4.0, 14.25)
    labels[entrance] = "portal"
    forecourt = (high[:, 1] < -49.07) & in_range(2, -0.04, 4.31)
    labels[forecourt | (triangles[:, :, 2].max(axis=1) <= 1.601)] = "base"

    labels[in_range(2, 26.7, 27.6)] = "concrete"
    canopy_crossbar = in_range(0, -59, 59) & in_range(1, -49.5, -32.5)
    canopy_stem = in_range(0, -19.5, 19.5) & in_range(1, -32.8, 48.5)
    canopy = (canopy_crossbar | canopy_stem) & in_range(2, 27.5, 29.5)
    labels[canopy] = "solar_frame"
    labels[canopy & in_range(2, 29.5, 29.5)] = "solar"

    upper_service = (z > 29.2) & (y > 35)
    labels[upper_service & ~canopy] = "concrete"
    skylight = in_range(0, -6, 6) & in_range(1, -31, 42) & in_range(2, 29.3, 31.12)
    labels[skylight] = "skylight"
    return labels
