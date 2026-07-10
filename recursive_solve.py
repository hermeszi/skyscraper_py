import sys
from config import N
import config
import helper

def validate_clues(grid, top_clues, bottom_clues, left_clues, right_clues):
    for i in range(N):
        if helper.count_visible_buildings(grid[i]) != left_clues[i]:
            return False
        if helper.count_visible_buildings(grid[i][::-1]) != right_clues[i]:
            return False
        if helper.count_visible_buildings([grid[j][i] for j in range(N)]) != top_clues[i]:
            return False
        if helper.count_visible_buildings([grid[j][i] for j in range(N)][::-1]) != bottom_clues[i]:
            return False
    return True

def recursive_solve(grid, top_clues, bottom_clues, left_clues, right_clues, row=0, col=0):
    if row == N:  # If we have filled all rows, and cols check the clues
        return validate_clues(grid, top_clues, bottom_clues, left_clues, right_clues)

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