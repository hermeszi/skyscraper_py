import sys
from config import N
import helper


def recursive_solve(grid, top_clues, bottom_clues, left_clues, right_clues, row=0, col=0):
    if row == N:  # If we have filled all rows, and cols check the clues
        return helper.validate_clues(grid, top_clues, bottom_clues, left_clues, right_clues)

    # Determine the next cell to fill
    if col + 1 < N:
        next_row, next_col = row, col + 1
    else:
        next_row, next_col = row + 1, 0

    # Try placing each number from 1 to N in the current cell
    for num in range(1, N + 1):
        if helper.is_valid(grid, row, col, num):
            grid[row][col] = num
            if recursive_solve(grid, top_clues, bottom_clues, left_clues, right_clues, next_row, next_col):
                return True
            grid[row][col] = 0  # Backtrack

    return False