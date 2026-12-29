"""Indicative materials for the existing HKU L facade based on neighboring HKU N."""

import numpy as np


PALETTE = {
    "wall": ("暖磚褐牆面（示意）", "#A47666"),
    "concrete": ("淺暖灰格柵與樓板（示意）", "#D7D0C3"),
    "glazing": ("灰藍玻璃（示意）", "#576B72"),
    "roof": ("灰褐屋面（推定）", "#898078"),
    "base": ("灰色底座（模型用）", "#A29E95"),
}

EPS = 0.025


def classify(triangles):
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)

    def inside(axis, start, end):
        return (low[:, axis] >= start - EPS) & (high[:, axis] <= end + EPS)

    def bands(axis, starts, width):
        starts = np.asarray(starts)
        return np.any(
            (low[:, axis, None] >= starts - EPS)
            & (high[:, axis, None] <= starts + width + EPS),
            axis=1,
        )

    colors = np.full(len(triangles), "wall", dtype="U8")
    colors[inside(2, 0, 3)] = "base"

    # Roof slab and cylinder crown are independent surfaces in the original mesh.
    roof = inside(2, 93, 94.7) & inside(0, -67, 55) & inside(1, -11.5, 57.5)
    colors[roof] = "roof"
    crown = inside(2, 90, 97) & inside(0, 29.2, 64.8) & inside(1, -11.8, 23.8)
    colors[crown & ~roof] = "concrete"

    # Use bounds of the features from build_model.py, in model millimeters.
    grid_depth = inside(1, -13.75, -10.5)
    grid_rails = inside(0, -44, 44) & bands(2, range(18, 91, 12), 1.8)
    grid_posts = bands(0, [-36.4, -21.4, -6.4, 8.6, 23.6, 38.6], 1.8) & inside(2, 3, 91)
    window_mullions = (
        inside(1, -13.65, -8.15)
        & bands(0, [-28.525, -13.525, 1.475, 16.475, 31.475], 1.05)
        & bands(2, range(9, 82, 12), 7.1)
    )
    left_ledge = (
        inside(0, -67.5, -38.5)
        & inside(1, -26, -22)
        & bands(2, range(12, 85, 12), 1.8)
    )
    side_ledge = (
        inside(0, 57.4, 58.6)
        & inside(1, 35.4, 52.6)
        & bands(2, [12.8, 24.8, 36.8, 48.8, 60.8, 72.8], 1.6)
    )
    entrance = inside(0, -11, 19) & inside(1, -24.5, -9.5) & inside(2, 9, 11)
    stairs = inside(0, -14.5, 22.5) & inside(1, -27.85, -20.55) & inside(2, 3, 6.3)
    concrete = (grid_depth & (grid_rails | grid_posts)) | window_mullions
    colors[concrete | left_ledge | side_ledge | entrance | stairs] = "concrete"

    # Paint existing inset surfaces, leaving open balcony reveals and soffits solid.
    main_windows = (
        inside(1, -8, -8)
        & bands(0, [-33.35, -18.35, -3.35, 11.65, 26.65], 10.7)
        & bands(2, range(9, 82, 12), 7)
    )
    entrance_glass = inside(1, -8.05, -8.05) & inside(0, -7.5, 15.5) & inside(2, 9, 30)
    side_windows = (
        ((inside(0, 55, 55) & inside(1, 25, 33))
         | (inside(0, 59, 59) & inside(1, 4.5, 13.5)))
        & bands(2, range(14, 75, 12), 3.4)
    )
    radial_distance = np.linalg.norm(triangles[:, :, :2] - [47, 6], axis=2)
    curved_windows = (
        np.all(np.abs(radial_distance - 15.2) <= EPS, axis=1)
        & inside(1, -16, 8)
        & bands(2, range(13, 74, 12), 6)
    )
    vertical = high[:, 2] - low[:, 2] > EPS
    windows = main_windows | entrance_glass | side_windows | curved_windows
    colors[windows & vertical] = "glazing"
    return colors
