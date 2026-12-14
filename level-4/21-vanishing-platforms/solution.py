def solution(board, aloc, bloc):
    rows = len(board)
    cols = len(board[0])

    def play(mover, other):
        row, col = mover
        if board[row][col] == 0:
            return False, 0

        winning_moves = []
        losing_moves = []
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            next_row = row + d_row
            next_col = col + d_col
            if not (0 <= next_row < rows and 0 <= next_col < cols):
                continue
            if board[next_row][next_col] == 0:
                continue
            board[row][col] = 0
            other_wins, moves = play(other, (next_row, next_col))
            board[row][col] = 1
            if other_wins:
                losing_moves.append(moves + 1)
            else:
                winning_moves.append(moves + 1)

        if winning_moves:
            return True, min(winning_moves)
        if losing_moves:
            return False, max(losing_moves)
        return False, 0

    return play(tuple(aloc), tuple(bloc))[1]
