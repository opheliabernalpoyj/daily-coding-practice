"""Day 26: 0/1 knapsack.

Given items with weights and values and a capacity, find the maximum
total value that fits. Each item can be taken at most once.

Approach: dynamic programming over capacity. dp[c] is the best value
achievable with capacity c using the items seen so far. For each item
we update dp from high to low capacity so the same item is not reused
within one round.
"""


def knapsack(weights, values, capacity):
    """Return the maximum value fitting in `capacity`."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0:
        raise ValueError("capacity must be non-negative")

    dp = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        if weight < 0:
            raise ValueError("weights must be non-negative")
        for c in range(capacity, weight - 1, -1):
            dp[c] = max(dp[c], dp[c - weight] + value)
    return dp[capacity]


if __name__ == "__main__":
    assert knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack([2, 3, 4], [3, 4, 5], 5) == 7
    assert knapsack([], [], 10) == 0
    assert knapsack([5], [10], 4) == 0
    assert knapsack([5], [10], 5) == 10
    assert knapsack([1, 1, 1], [10, 20, 30], 2) == 50
    print("knapsack: all tests passed")
