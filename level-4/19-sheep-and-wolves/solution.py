def solution(info, edges):
    seen = set()
    best = 0

    def explore(visited, sheep, wolves):
        nonlocal best
        if visited in seen:
            return
        seen.add(visited)
        best = max(best, sheep)

        for parent, child in edges:
            if visited & (1 << parent) and not visited & (1 << child):
                next_sheep = sheep
                next_wolves = wolves
                if info[child] == 0:
                    next_sheep += 1
                else:
                    next_wolves += 1
                if next_wolves < next_sheep:
                    explore(visited | (1 << child), next_sheep, next_wolves)

    explore(1, 1, 0)
    return best
