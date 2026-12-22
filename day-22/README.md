# Day 22: Topological Sort

Kahn's algorithm: repeatedly emit a node with indegree zero and
remove its outgoing edges. If some nodes are never emitted, the
graph contains a cycle and the function returns `None`.

Run it with:

```bash
python3 day-22/topological_sort.py
```
