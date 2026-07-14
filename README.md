# Skyscraper Puzzle Solver

This project is a small Python coding exercise built around the classic Skyscraper puzzle. It is designed to be used as a practical interview prompt for evaluating candidates on problem solving, constraint-based reasoning, backtracking, and clean Python implementation.

## What the puzzle is

A skyscraper puzzle is played on an $N \times N$ grid.

Rules:
- Each row and each column must contain each value from 1 to $N$ exactly once.
- The clues outside the grid describe how many buildings can be seen from that side.
- Taller buildings hide shorter ones.

This is similar to a Latin square with additional visibility constraints.

## Project goal

The goal of this repository is to let an interviewer:
- present a puzzle instance,
- ask the candidate to implement a solver,
- discuss tradeoffs between brute force, backtracking, and pruning,
- compare a recursive solution against an iterative one.

## How the solver works

The solver reads a single argument containing $4N$ clue values:
- top clues,
- bottom clues,
- left clues,
- right clues.

The program builds a grid, applies constraint checks, and searches for a valid arrangement.

## Files

- [main.py](main.py): entry point that parses clues and runs the solver.
- [helper.py](helper.py): utility functions for validation and puzzle rules.
- [recursive_solve.py](recursive_solve.py): depth-first search with recursive backtracking.
- [iterative_solve.py](iterative_solve.py): an iterative stack-based version of the same idea.
- [config.py](config.py): puzzle size configuration.

## Running the solver

Set the board size in [config.py](config.py), then run:

```bash
python3 main.py "<clues>"
```

Example for $N = 4$:

```bash
python3 main.py "4 3 2 1 1 2 2 2 4 3 2 1 1 2 2 2"
```

## Sample clue sets

These are useful starting points for testing.

### $N = 4$
```text
4 3 2 1 1 2 2 2 4 3 2 1 1 2 2 2
```

### $N = 5$
```text
5 4 3 2 1 1 2 2 2 2 5 4 3 2 1 1 2 2 2 2
```

### $N = 6$
```text
6 5 4 3 2 1 1 2 2 2 2 2 6 5 4 3 2 1 1 2 2 2 2 2
```

### $N = 7$
```text
7 6 5 4 3 2 1 1 2 2 2 2 2 2 7 6 5 4 3 2 1 1 2 2 2 2 2 2
```

### $N = 8$
```text
8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2 8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2
```

### $N = 9$
```text
9 8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2 2 9 8 7 6 5 4 3 2 1 1 2 2 2 2 2 2 2 2
```

## What to discuss in an interview

This project is especially good for asking candidates to explain their approach to:

1. Constraint satisfaction
   - How do you ensure each row and column contains each number once?

2. Backtracking
   - Why does the solver try values one by one and undo them when a branch fails?

3. Pruning
   - What checks can be added early to avoid exploring invalid states?

4. Recursion versus iteration
   - What are the tradeoffs between recursive DFS and an explicit stack?

5. Performance and complexity
   - How does the search space grow as $N$ increases?
   - What improvements would make the solver faster for larger boards?

## Candidate evaluation points

A strong candidate should be able to:
- explain the puzzle constraints clearly,
- implement a valid search strategy,
- reason about correctness,
- discuss time and space complexity,
- improve the solver with pruning or better heuristics.

## Notes

The current implementation uses a recursive backtracking solver by default. The iterative version is included as an alternative implementation and can be used to compare coding style and problem-solving approach.
