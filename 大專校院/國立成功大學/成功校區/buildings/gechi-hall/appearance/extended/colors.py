"""Extend the nave and corridor colors to the matching west and rear surfaces."""

import numpy as np

SOURCE_3MF = "appearance/gechi-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
EXTRA_MATERIALS = (("inferred_graybrown_main_roof", "#71685D"), ("inferred_warmgray_low_roofs", "#938879"))
FRONT_DIRECTION = (-1.7, -2.7, 1.65)


def classify(triangles, materials):
    colors = materials.copy()
    low = triangles.min(axis=1)
    high = triangles.max(axis=1)
    x, y, z = triangles.transpose(2, 0, 1)
    eps = 0.0003
    unknown = materials == 0
    rear_nave = np.all(np.abs(y - 67.5) < eps, axis=1)
    rear_gable = np.all(np.abs(y - 69) < eps, axis=1) & (low[:, 2] >= 45.7 - eps)
    west_side = np.all(np.abs(x + 30.5) < eps, axis=1)
    colors[unknown & (rear_nave | rear_gable | west_side) & (low[:, 2] >= 3 - eps)] = 1

    west_corridor = (high[:, 0] <= -30.5 + eps) & (low[:, 1] >= -62 - eps)
    east_corridor = (low[:, 0] >= 30.5 - eps) & (low[:, 1] >= -62 - eps)
    low_walls = (low[:, 2] >= 3 - eps) & (high[:, 2] <= 23.9 + eps)
    colors[unknown & (west_corridor | east_corridor) & low_walls] = 3

    for center in (-42, -20, 2, 24, 46):
        opening = (low[:, 1] >= center - 3 - eps) & (high[:, 1] <= center + 3 + eps)
        opening &= (low[:, 0] >= -30.5 - eps) & (high[:, 0] <= -29.85 + eps)
        opening &= (low[:, 2] >= 30 - eps) & (high[:, 2] <= 40 + eps)
        colors[unknown & opening] = 4
        colors[unknown & opening & np.all(np.abs(x + 29.85) < eps, axis=1)] = 5

    normal_z = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])[:, 2]
    main_roof = (low[:, 2] >= 45.7 - eps) & (normal_z > 0)
    corridor_roof = (low[:, 2] >= 23.6 - eps) & (high[:, 2] <= 25 + eps)
    corridor_roof &= (west_corridor | east_corridor)
    colors[unknown & corridor_roof] = 2
    low_deck = corridor_roof & np.all(np.abs(z - 25) < eps, axis=1)
    portico_deck = np.all(np.abs(z - 24.2) < eps, axis=1) & (high[:, 1] <= -55.5 + eps)
    colors[unknown & (low_deck | portico_deck)] = 9
    colors[unknown & main_roof] = 8
    return colors
