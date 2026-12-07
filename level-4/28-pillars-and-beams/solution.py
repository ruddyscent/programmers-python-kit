PILLAR = 0
BEAM = 1


def solution(n, build_frame):
    structures = set()

    def is_valid(x, y, kind):
        if kind == PILLAR:
            return (
                y == 0
                or (x, y - 1, PILLAR) in structures
                or (x - 1, y, BEAM) in structures
                or (x, y, BEAM) in structures
            )
        return (
            (x, y - 1, PILLAR) in structures
            or (x + 1, y - 1, PILLAR) in structures
            or ((x - 1, y, BEAM) in structures and (x + 1, y, BEAM) in structures)
        )

    def all_valid():
        for x, y, kind in structures:
            if not is_valid(x, y, kind):
                return False
        return True

    for x, y, kind, action in build_frame:
        item = (x, y, kind)
        if action == 1:
            structures.add(item)
            if not is_valid(x, y, kind):
                structures.remove(item)
        else:
            structures.remove(item)
            if not all_valid():
                structures.add(item)

    return sorted([list(item) for item in structures])
