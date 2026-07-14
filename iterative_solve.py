import sys
from config import N
import helper

def iterative_solve(grid, top_clues, bottom_clues, left_clues, right_clues):
    # Initialize a stack for backtracking
    stack = [(0, 0, grid)]
    
    while stack:
        row, col, current_grid = stack.pop()
        
        if row == N:  # If we have filled all rows, check the clues
            if helper.validate_clues(current_grid, top_clues, bottom_clues, left_clues, right_clues):
                return current_grid
            continue
        
        # Determine the next cell to fill
        if col + 1 < N:
            next_row, next_col = row, col + 1
        else:
            next_row, next_col = row + 1, 0
        
        # Try placing each number from 1 to N in the current cell
        for num in range(1, N + 1):
            if helper.is_valid(current_grid, row, col, num):
                new_grid = [r[:] for r in current_grid]  # Create a copy of the grid
                new_grid[row][col] = num
                stack.append((next_row, next_col, new_grid))
    
    return None  # No solution found