import heapq


def solution(land, height):
    n = len(land)
    visited = [[False] * n for _ in range(n)]
    heap = [(0, 0, 0)]
    total = 0
    visited_count = 0

    while visited_count < n * n:
        cost, row, col = heapq.heappop(heap)
        if visited[row][col]:
            continue
        visited[row][col] = True
        visited_count += 1
        total += cost

        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            next_row = row + d_row
            next_col = col + d_col
            if 0 <= next_row < n and 0 <= next_col < n and not visited[next_row][next_col]:
                gap = abs(land[row][col] - land[next_row][next_col])
                ladder = gap if gap > height else 0
                heapq.heappush(heap, (ladder, next_row, next_col))

    return total
