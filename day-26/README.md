# Day 26: 0/1 knapsack

Given items with weights and values and a knapsack capacity, find the
maximum total value that fits, taking each item at most once.

## Approach

Dynamic programming over capacity: `dp[c]` holds the best value
achievable with capacity `c` using the items seen so far. For each
item, capacities are updated from high to low so the same item cannot
be taken twice in one round. Time is O(n * capacity) and extra space
is O(capacity).

## Run

```bash
python3 day-26/knapsack.py
```
