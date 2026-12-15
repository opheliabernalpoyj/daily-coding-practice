"""Day 15: depth-first search on an undirected graph."""


def dfs(graph, start):
    """Return nodes in DFS visit order from start. O(V + E) time."""
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbour in reversed(graph.get(node, [])):
            if neighbour not in visited:
                stack.append(neighbour)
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
    assert dfs(graph, "A") == ["A", "B", "D", "E", "F", "C"]
    assert dfs(graph, "F") == ["F", "C", "A", "B", "D", "E"]
    assert dfs({}, "X") == ["X"]
    assert dfs({1: [2], 2: [1, 3], 3: []}, 1) == [1, 2, 3]
    print("All tests passed.")
