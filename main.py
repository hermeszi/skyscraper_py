'''
We have Lego blocks of heights 1, 2, 3, and 4.
We must place them in a N x N grid following two key rules:
The No-Repeat Rule: Every Row and Column must contain exactly one of each height: 1, 2, 3, and 4 (just like Sudoku!).
The Visibility Rule: Clues outside the grid show how many buildings can be seen looking into that row or column. Tall buildings hide shorter ones!

N = 4
4 3 2 1 1 2 2 2 4 3 2 1 1 2 2 2

N = 5
5 4 3 2 1 1 2 2 2 2 5 4 3 2 1 1 2 2 2 2

N = 6
6 5 4 3 2 1 1 2 2 2 2 2 6 5 4 3 2 1 1 2 2 2 2 2

N = 7
7 6 5 4 3 2 1 1 2 2 2 2 2 2 7 6 5 4 3 2 1 1 2 2 2 2 2 2

N = 8
8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2 8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2

N = 9
9 8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2 2 9 8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2 2

'''


import sys
from config import N
import helper
from recursive_solve import recursive_solve
from iterative_solve import iterative_solve

def main():
    print("Welcome to the Skyscraper Puzzle Solver!")
    
    if N < 1 or N > 9:
        print("Error: N must be between 1 and 9.")
        sys.exit(1)

    if len(sys.argv) != 2:
        print("Usage: python main.py <clues>")
        sys.exit(1)
    clues_input = sys.argv[1]

    grid = [[0 for _ in range(N)] for _ in range(N)]
    
    # 1. Split the string into a list of integers.
    clues = [int(x) for x in clues_input.split()]
    
    # 2. Check if the number of clues is correct (4*N).
    if len(clues) != 4 * N:
        print(f"Error: Expected {4 * N} clues, but got {len(clues)}.")
        sys.exit(1)

    # 3. Slice the list into 4 distinct lists of size N.
    top_clues = clues[0:N]
    bottom_clues = clues[N:2*N]
    left_clues = clues[2*N:3*N]
    right_clues = clues[3*N:4*N]


    # Which loop? Iterative vs Recursive
    #A. Recursive approach
    print ("Attempting to solve the puzzle using the recursive approach...")
    if recursive_solve(grid, top_clues, bottom_clues, left_clues, right_clues):
        helper.print_grid(grid)
    else:
        print("No solution found.")

    #B. Iterative approach
    # print ("Attempting to solve the puzzle using the iterative approach...")
    # solution = iterative_solve(grid, top_clues, bottom_clues, left_clues, right_clues)
    # if solution:
    #     helper.print_grid(solution)
    # else:
    #     print("No solution found.")

if __name__ == "__main__":
    main()


