# Day 33: Number of Islands

Count connected groups of `1` cells in a binary grid, where connection
means sharing a horizontal or vertical edge (diagonals do not count).

Approach: scan every cell; when an unvisited land cell is found, start a
breadth-first search from it, marking every reachable land cell as seen.
Each such search corresponds to exactly one island.

Time complexity is O(rows * cols); extra space is O(rows * cols) for the
visited grid in the worst case.

## Run

```bash
python3 day-33/number_of_islands.py
```
