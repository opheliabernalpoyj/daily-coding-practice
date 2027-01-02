"""Count islands in a binary grid.

An island is a group of '1' cells connected horizontally or vertically.
Water is '0'. Each visited land cell is marked so it is counted once.
"""

from collections import deque


def num_islands(grid: list[list[str]]) -> int:
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or seen[r][c]:
                continue
            islands += 1
            queue = deque([(r, c)])
            seen[r][c] = True
            while queue:
                x, y = queue.popleft()
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < rows
                        and 0 <= ny < cols
                        and not seen[nx][ny]
                        and grid[nx][ny] == "1"
                    ):
                        seen[nx][ny] = True
                        queue.append((nx, ny))
    return islands


if __name__ == "__main__":
    assert num_islands([]) == 0
    assert num_islands([["0", "0"], ["0", "0"]]) == 0
    assert num_islands([["1", "1", "0"], ["1", "0", "0"], ["0", "0", "1"]]) == 2
    assert num_islands(
        [
            ["1", "1", "0", "0", "0"],
            ["1", "1", "0", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "0", "1", "1"],
        ]
    ) == 3
    # Diagonal contact does not connect islands.
    assert num_islands([["1", "0"], ["0", "1"]]) == 2
    print("All tests passed.")
