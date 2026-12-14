"""Day 14: breadth-first search on an undirected graph."""

from collections import deque


def bfs(graph, start):
    """Return nodes in BFS visit order from start. O(V + E) time."""
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs(graph, "F") == ["F", "C", "E", "A", "B", "D"]
    assert bfs({}, "X") == ["X"]
    assert bfs({1: [2], 2: [1, 3], 3: []}, 1) == [1, 2, 3]
    print("All tests passed.")
