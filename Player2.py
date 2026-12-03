# Player2.py
#
# author: Stephen Adams
# date  : 2024-10-19
#
# This file contains the code for Player 2 in a Tic-Tac-Toe game. It is intentionally not simplified or generalized to
# attempt to avoid merge conflicts between the partners
import random


def getValue(board, position):
    """
    Returns the value at the given position on the board, from the simple 1-9 index.
    """
    return board[(position - 1) // 3][(position - 1) % 3]


def getMove(board):
    """
    Determines the next move for Player 2. Player 2 will always be 'O'.

    Uses positions 1-9 to represent the board:

        1 | 2 | 3
        ---------
        4 | 5 | 6
        ---------
        7 | 8 | 9

    Parameters:
    board (list of list of str): The current state of the Tic-Tac-Toe board.

    Returns:
    integer: The index of the next move between 1 and 9.
    """
    winning_lines = [
        [(0, 0), (0, 1), (0, 2)],
        [(1, 0), (1, 1), (1, 2)],
        [(2, 0), (2, 1), (2, 2)],
        [(0, 0), (1, 0), (2, 0)],
        [(0, 1), (1, 1), (2, 1)],
        [(0, 2), (1, 2), (2, 2)],
        [(0, 0), (1, 1), (2, 2)],
        [(0, 2), (1, 1), (2, 0)],
    ]

    open_positions = [
        row * 3 + col + 1
        for row in range(3)
        for col in range(3)
        if board[row][col] == " "
    ]

    if not open_positions:
        raise ValueError("No legal moves are available on a full board.")

    # First, win if O can complete a line.
    for line in winning_lines:
        marks = [board[row][col] for row, col in line]
        if marks.count("O") == 2 and marks.count(" ") == 1:
            empty_row, empty_col = line[marks.index(" ")]
            return empty_row * 3 + empty_col + 1

    # Otherwise, block X if X can win on the next move.
    for line in winning_lines:
        marks = [board[row][col] for row, col in line]
        if marks.count("X") == 2 and marks.count(" ") == 1:
            empty_row, empty_col = line[marks.index(" ")]
            return empty_row * 3 + empty_col + 1

    # Prefer the center, then corners, then an available edge square.
    preferred_positions = [5, 1, 3, 7, 9, 2, 4, 6, 8]
    for position in preferred_positions:
        if position in open_positions:
            return position

    return random.choice(open_positions)
