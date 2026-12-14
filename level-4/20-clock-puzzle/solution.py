from itertools import product


def solution(clockHands):
    n = len(clockHands)
    best = float("inf")

    def press(board, row, col, times):
        for d_row, d_col in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            r = row + d_row
            c = col + d_col
            if 0 <= r < n and 0 <= c < n:
                board[r][c] = (board[r][c] + times) % 4

    for first_row in product(range(4), repeat=n):
        board = [row[:] for row in clockHands]
        total = 0
        for col, times in enumerate(first_row):
            if times:
                press(board, 0, col, times)
                total += times

        for row in range(1, n):
            for col in range(n):
                times = (4 - board[row - 1][col]) % 4
                if times:
                    press(board, row, col, times)
                    total += times

        if all(value == 0 for value in board[n - 1]):
            best = min(best, total)

    return best
