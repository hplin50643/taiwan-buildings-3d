"""Extend the main Pine Garden building's concrete and roof finishes."""

import numpy as np

SOURCE_3MF = "latest/model.3mf"
SOURCE_BLEND = "latest/scene.blend"
FALLBACK_MATERIALS = (0,)
FRONT_DIRECTION = (0.56, -1.0, 0.63)


def classify(triangles, materials):
    colors = materials.copy()
    pending = materials == FALLBACK_MATERIALS[0]
    lo = triangles.min(axis=1)
    hi = triangles.max(axis=1)
    x, y, _ = triangles.transpose(2, 0, 1)
    normal = np.cross(
        triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0]
    )
    eps = 0.001

    def close(values, level):
        return (np.abs(values - level) < eps).all(axis=1)

    rear_wall = close(y, 23) & (lo[:, 2] >= 5.4 - eps) & (hi[:, 2] <= 43.8 + eps)
    rear_banding = (
        (lo[:, 1] >= 22.999)
        & (hi[:, 1] <= 23.851)
        & (
            ((lo[:, 2] >= 4.399) & (hi[:, 2] <= 5.401))
            | ((lo[:, 2] >= 23.299) & (hi[:, 2] <= 24.701))
        )
    )
    eaves_fascia = (lo[:, 2] >= 43.8 - eps) & (hi[:, 2] <= 45 + eps)
    eaves_fascia &= (np.abs(normal[:, 2]) < 0.001)
    gable_wall = (close(x, 69) | close(x, -69)) & (lo[:, 2] >= 43.8 - eps)
    colors[pending & (rear_wall | rear_banding | eaves_fascia | gable_wall)] = 2

    # The roof ridgeline is at y=1. Continue the color across the raised
    # roof strips, leaving the separately modeled gable openings alone.
    at_gable_end = (lo[:, 0] >= 68.2) | (hi[:, 0] <= -68.2)
    gable_openings = at_gable_end & (lo[:, 1] >= -1.051) & (hi[:, 1] <= 3.051)
    gable_openings &= (lo[:, 2] >= 47.249) & (hi[:, 2] <= 50.751)
    roof_surface = ~(close(x, 69) | close(x, -69))
    rear_roof = (lo[:, 1] >= 1 - eps) & (lo[:, 2] >= 45 - eps)
    rear_roof &= roof_surface & ~gable_openings
    colors[pending & rear_roof] = 1
    return colors
