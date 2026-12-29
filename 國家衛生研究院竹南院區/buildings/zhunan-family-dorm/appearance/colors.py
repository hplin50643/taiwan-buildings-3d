"""Color the existing Zhunan family dormitory faces from public exterior views."""

import numpy as np


PALETTE = {
    "wall": ("暖米灰外牆", "#C4B9A5"),
    "glass": ("深灰綠玻璃與入口凹面", "#53605E"),
    "frame": ("淡米灰窗框", "#D7CFC1"),
    "canopy": ("深灰褐入口棚架", "#666350"),
    "roof": ("推定中性屋面", "#AAA496"),
    "base": ("展示底座", "#88877D"),
}

TOLERANCE_MM = 0.015


def within(coordinates, lower, upper):
    return (coordinates.min(axis=1) >= lower - TOLERANCE_MM) & (
        coordinates.max(axis=1) <= upper + TOLERANCE_MM
    )


def on_plane(coordinates, location):
    return within(coordinates, location, location)


def window_height(z, first_floor, height, floors=13):
    floor = np.floor((z.mean(axis=1) - first_floor + TOLERANCE_MM) / 10.55)
    lower = first_floor + floor * 10.55
    return (floor >= 0) & (floor < floors) & within(z, lower, lower + height)


def classify(triangles):
    """Assign one named color to each original STL triangle."""
    x, y, z = triangles.astype(np.float64).transpose(2, 0, 1)
    labels = np.full(len(triangles), "wall", dtype="<U6")

    # The printable slab and the short entry terrace are model-only surfaces.
    labels[within(z, 0, 3.55)] = "base"
    labels[on_plane(z, 140) | on_plane(z, 147)] = "roof"

    # Existing recess backing faces only. Their side returns keep the wall color.
    central_window = on_plane(y, -22.7) & within(x, -7.4, 7.4)
    central_window &= window_height(z, 6.8, 6.7, floors=12)
    door = on_plane(y, -22.6) & within(x, -4.6, 4.6) & within(z, 3.3, 11.5)
    labels[central_window | door] = "glass"
    central_trim = on_plane(y, -23.9) & window_height(z, 6.8, 6.7, floors=12)
    for mullion_x in (-4.8, 0, 4.8):
        labels[central_trim & within(x, mullion_x - 0.5, mullion_x + 0.5)] = "frame"

    for angle, front, side in (
        (45, False, 1), (135, True, -1), (225, True, 1), (315, False, -1),
    ):
        radians = np.deg2rad(angle)
        sine, cosine = np.sin(radians), np.cos(radians)
        local_x = x * cosine + y * sine
        local_y = y * cosine - x * sine
        width = 14.2 if front else 4.3
        end_window = on_plane(local_y, 36.2) & within(local_x, -width / 2, width / 2)
        end_window &= window_height(z, 6.8, 6.5 if front else 6.2)
        side_half_width = 5.7 if front else 5.25
        side_window = on_plane(side * local_x, 9.4 if front else 9.7)
        side_window &= within(local_y, 29.8 - side_half_width, 29.8 + side_half_width)
        side_window &= window_height(z, 6.7 if front else 6.8, 6.7 if front else 6.2)
        labels[end_window | side_window] = "glass"
        if front:
            balcony_trim = on_plane(side * local_x, 10.85) & window_height(z, 6.7, 6.7)
            for mullion_y in (26, 30, 34):
                labels[balcony_trim & within(local_y, mullion_y - 0.5, mullion_y + 0.5)] = "frame"

    # The existing curved canopy sits in front of the wall. Exclude its beige supports.
    rise = 3.3 * (1 - (x / 18) ** 2)
    canopy = within(x, -18, 18) & within(y, -36.5, -23.5)
    canopy &= ((z >= 13.1 + rise - 0.03) & (z <= 14.5 + rise + 0.03)).all(axis=1)
    labels[canopy] = "canopy"
    return labels.tolist()
