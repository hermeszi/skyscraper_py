import config

def print_grid(grid):
    for row in grid:
        for cell in row:
            print(cell, end=' ')
        print()

def is_valid(grid, row, col, num):
    # Check if num is not in the current row and column
    for i in range(config.N):
        if grid[row][i] == num or grid[i][col] == num:
            return False
    return True

def count_visible_buildings(line):
    max_height = 0
    visible_count = 0
    for height in line:
        if height > max_height:
            visible_count += 1
            max_height = height
    return visible_count