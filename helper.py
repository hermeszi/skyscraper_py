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

def validate_clues(grid, top_clues, bottom_clues, left_clues, right_clues):
    for i in range(config.N):
        if count_visible_buildings(grid[i]) != left_clues[i]:
            return False
        if count_visible_buildings(grid[i][::-1]) != right_clues[i]:
            return False
        if count_visible_buildings([grid[j][i] for j in range(config.N)]) != top_clues[i]:
            return False
        if count_visible_buildings([grid[j][i] for j in range(config.N)][::-1]) != bottom_clues[i]:
            return False
    return True