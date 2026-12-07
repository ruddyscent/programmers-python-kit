LEFT, RIGHT, UP, DOWN = 0, 1, 2, 3


def solution(n, m, x, y, queries):
    top, bottom = x, x
    left, right = y, y

    for command, dx in reversed(queries):
        if command == LEFT:
            if left > 0:
                left += dx
            right = min(right + dx, m - 1)
        elif command == RIGHT:
            if right < m - 1:
                right -= dx
            left = max(left - dx, 0)
        elif command == UP:
            if top > 0:
                top += dx
            bottom = min(bottom + dx, n - 1)
        else:
            if bottom < n - 1:
                bottom -= dx
            top = max(top - dx, 0)

        if left > right or top > bottom:
            return 0

    return (bottom - top + 1) * (right - left + 1)
