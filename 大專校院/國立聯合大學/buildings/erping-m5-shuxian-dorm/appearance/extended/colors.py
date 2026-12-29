"""Continue warm tile onto the uncolored side and back of Dormitory 5."""

SOURCE_3MF = "appearance/nuum5-appearance.3mf"
SOURCE_BLEND = "appearance/scene.blend"
FALLBACK_MATERIALS = (0,)
FRONT_DIRECTION = (0.75, -1.5, 0.75)


def classify(triangles, materials):
    upper = triangles.max(axis=1)
    fallback = materials == 0
    building = fallback & (upper[:, 2] > 2.401)

    extended = materials.copy()
    extended[building] = 1
    return extended
