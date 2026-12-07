"""
DoorDash: Valid Sudoku / Sudoku Solver

Part 1 (LeetCode 36): decide whether a (partially filled) 9x9 board is valid:
each row, column and 3x3 box contains no repeated digit 1-9. '.' is empty.

    The classic board with 5 at the top-left  -> True
    Same board with 8 at the top-left (two 8s in the first box) -> False

Part 2 (LeetCode 37): fill the empty cells so the board is a valid solution.

Approaches:
1. Validity: boolean tables for rows, columns and boxes, one pass.
   Time: O(81), Space: O(81).
2. Solver: backtracking cell by cell, trying '1'..'9' and checking row,
   column and box conflicts.
   Time: O((9!)^9) worst case (each row has at most 9! fillings), Space: O(81).
"""


def is_valid_sudoku(board):
    row = [[False] * 9 for _ in range(9)]
    col = [[False] * 9 for _ in range(9)]
    cell = [[False] * 9 for _ in range(9)]
    for i in range(9):
        for j in range(9):
            if board[i][j] == ".":
                continue
            c = int(board[i][j]) - 1
            b = 3 * (i // 3) + j // 3
            if row[i][c] or col[j][c] or cell[b][c]:
                return False
            row[i][c] = col[j][c] = cell[b][c] = True
    return True


def _is_valid(board, i, j, val):
    for x in range(9):
        if board[x][j] == val or board[i][x] == val:
            return False
    r, c = i - i % 3, j - j % 3
    for x in range(3):
        for y in range(3):
            if board[r + x][c + y] == val:
                return False
    return True


def _helper(board, i, j):
    if i == 9:
        return True
    if j >= 9:
        return _helper(board, i + 1, 0)
    if board[i][j] != ".":
        return _helper(board, i, j + 1)
    for c in "123456789":
        if not _is_valid(board, i, j, c):
            continue
        board[i][j] = c
        if _helper(board, i, j + 1):
            return True
        board[i][j] = "."
    return False


def solve_sudoku(board):
    """Fill board (list of lists of single characters) in place."""
    _helper(board, 0, 0)


def _to_board(rows):
    return [list(r) for r in rows]


if __name__ == "__main__":
    valid_rows = [
        "53..7....",
        "6..195...",
        ".98....6.",
        "8...6...3",
        "4..8.3..1",
        "7...2...6",
        ".6....28.",
        "...419..5",
        "....8..79",
    ]
    assert is_valid_sudoku(_to_board(valid_rows)) is True

    invalid_rows = ["83..7...."] + valid_rows[1:]
    assert is_valid_sudoku(_to_board(invalid_rows)) is False

    board = _to_board(valid_rows)
    solve_sudoku(board)
    expected = [
        "534678912",
        "672195348",
        "198342567",
        "859761423",
        "426853791",
        "713924856",
        "961537284",
        "287419635",
        "345286179",
    ]
    assert ["".join(r) for r in board] == expected
    assert is_valid_sudoku(board)

    print("All tests passed.")
