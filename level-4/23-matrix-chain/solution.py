def solution(matrix_sizes):
    n = len(matrix_sizes)
    rows = [size[0] for size in matrix_sizes]
    cols = [size[1] for size in matrix_sizes]
    cost = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for left in range(n - length + 1):
            right = left + length - 1
            best = float("inf")
            for split in range(left, right):
                candidate = (
                    cost[left][split]
                    + cost[split + 1][right]
                    + rows[left] * cols[split] * cols[right]
                )
                best = min(best, candidate)
            cost[left][right] = best

    return cost[0][n - 1]
