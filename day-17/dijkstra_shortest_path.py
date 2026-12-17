"""Day 17: Dijkstra's shortest path on a weighted graph."""

import heapq


def dijkstra(graph, start):
    """Return {node: shortest distance from start} for a weighted graph.

    graph maps a node to a list of (neighbour, weight) pairs.
    Weights must be non-negative.
    """
    distances = {start: 0}
    heap = [(0, start)]
    while heap:
        dist, node = heapq.heappop(heap)
        if dist > distances.get(node, float("inf")):
            continue
        for neighbour, weight in graph.get(node, []):
            new_dist = dist + weight
            if new_dist < distances.get(neighbour, float("inf")):
                distances[neighbour] = new_dist
                heapq.heappush(heap, (new_dist, neighbour))
    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("C", 2), ("D", 5)],
        "C": [("D", 1)],
        "D": [],
    }
    result = dijkstra(graph, "A")
    assert result == {"A": 0, "B": 1, "C": 3, "D": 4}, result
    assert dijkstra({"X": []}, "X") == {"X": 0}
    assert dijkstra(graph, "D") == {"D": 0}
    print("All tests passed:", result)
