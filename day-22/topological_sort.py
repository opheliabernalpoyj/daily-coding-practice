"""Day 22: Topological sort (Kahn's algorithm)."""

from collections import deque


def topological_sort(graph):
    """Return a topological ordering of a DAG, or None if it has a cycle.

    graph maps each node to an iterable of nodes it points to
    (an edge u -> v means u must come before v).
    """
    indegree = {node: 0 for node in graph}
    for node, neighbours in graph.items():
        for neighbour in neighbours:
            indegree.setdefault(neighbour, 0)
            indegree[neighbour] += 1

    queue = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    return order if len(order) == len(indegree) else None


if __name__ == "__main__":
    courses = {
        "math": ["physics", "cs"],
        "physics": ["cs"],
        "cs": ["ai"],
        "ai": [],
        "english": [],
    }
    result = topological_sort(courses)
    assert result is not None
    pos = {node: i for i, node in enumerate(result)}
    for node, neighbours in courses.items():
        for neighbour in neighbours:
            assert pos[node] < pos[neighbour]

    assert topological_sort({"a": ["b"], "b": ["a"]}) is None
    assert topological_sort({}) == []
    assert topological_sort({"a": []}) == ["a"]
    print("topological order:", result)
    print("all tests passed")
