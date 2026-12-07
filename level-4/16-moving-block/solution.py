from collections import deque


def solution(board):
    n = len(board)
    padded = [[1] * (n + 2)]
    for row in board:
        padded.append([1] + row + [1])
    padded.append([1] * (n + 2))

    def next_positions(first, second):
        (r1, c1), (r2, c2) = first, second
        result = []
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            new_first = (r1 + d_row, c1 + d_col)
            new_second = (r2 + d_row, c2 + d_col)
            if padded[new_first[0]][new_first[1]] == 0 and padded[new_second[0]][new_second[1]] == 0:
                result.append((new_first, new_second))

        if r1 == r2:
            for d_row in (1, -1):
                if padded[r1 + d_row][c1] == 0 and padded[r2 + d_row][c2] == 0:
                    result.append(((r1, c1), (r1 + d_row, c1)))
                    result.append(((r2, c2), (r2 + d_row, c2)))
        else:
            for d_col in (1, -1):
                if padded[r1][c1 + d_col] == 0 and padded[r2][c2 + d_col] == 0:
                    result.append(((r1, c1), (r1, c1 + d_col)))
                    result.append(((r2, c2), (r2, c2 + d_col)))
        return result

    start = ((1, 1), (1, 2))
    seen = {frozenset(start)}
    queue = deque([(start[0], start[1], 0)])
    while queue:
        first, second, time = queue.popleft()
        if first == (n, n) or second == (n, n):
            return time
        for new_first, new_second in next_positions(first, second):
            key = frozenset((new_first, new_second))
            if key not in seen:
                seen.add(key)
                queue.append((new_first, new_second, time + 1))
