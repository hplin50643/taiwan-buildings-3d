"""Apply a documented, inferred palette to the existing fifth-dormitory mesh."""

import numpy as np


PALETTE = {
    "wall": ("示意暖陶土外牆", "#AB7A60"),
    "slab": ("示意淺灰混凝土樓板與簷口", "#C8C5B9"),
    "glass": ("示意中性深灰開口", "#56605D"),
    "roof": ("示意中性灰屋面", "#A0A299"),
    "base": ("灰米色展示底座", "#979588"),
}

TOLERANCE_MM = 0.02


def within(axis, lower, upper):
    return (axis.min(axis=1) >= lower - TOLERANCE_MM) & (
        axis.max(axis=1) <= upper + TOLERANCE_MM
    )


def on_plane(axis, location):
    return within(axis, location, location)


def classify(triangles):
    """Use original building levels and recess planes as material boundaries."""
    x, y, z = triangles.astype(np.float64).transpose(2, 0, 1)
    colors = np.full(len(triangles), "wall", dtype="<U5")
    colors[within(z, 0, 3)] = "base"
    for side in (-1, 1):
        angle = np.deg2rad(-side * 10)
        local_x = x * np.cos(angle) + y * np.sin(angle)
        local_y = y * np.cos(angle) - x * np.sin(angle)
        wing_x = side * local_x
        wing = within(wing_x, 22, 61)

        # Use the builder's walkways and individual flared roof slabs.
        walkway = within(wing_x, 24.5, 57.5) & within(local_y, -55, 57)
        for height in (13, 24, 35):
            colors[walkway & within(z, height, height + 1.5)] = "slab"
            balcony = on_plane(wing_x, 32) & within(local_y, -52.5, 54.5)
            colors[balcony & within(z, height + 2, height + 8)] = "glass"
        loggia = on_plane(wing_x, 37) & within(local_y, -52.5, 54.5)
        colors[loggia & within(z, 3.2, 13.2)] = "glass"

        heights = (39, 42, 40) if side < 0 else (57, 49, 40)
        for center, height in zip((-38, 0, 37), heights):
            roof_slab = wing & within(local_y, center - 21.5, center + 21.5)
            colors[roof_slab & within(z, height + 2.2, height + 4.2)] = "slab"
            colors[roof_slab & on_plane(z, height + 4.2)] = "roof"
        enclosure = within(wing_x, 34.5, 51.5) & within(local_y, -47, -25)
        colors[enclosure & on_plane(z, 50.3 if side < 0 else 67.3)] = "roof"

        for center in (-45, -18, 10, 40):
            recess = on_plane(wing_x, 54) & within(local_y, center - 2.5, center + 2.5)
            for height in (18, 29, 40):
                if height < 40 or center < 20:
                    colors[recess & within(z, height, height + 4)] = "glass"
        stair_recess = on_plane(wing_x, 54.5) & within(local_y, -51, -33)
        for height in (15, 26, 37, 48):
            if side > 0 or height < 40:
                colors[stair_recess & within(z, height, height + 7)] = "glass"
    return colors.tolist()
