"""Day 23: coin change (minimum coins, dynamic programming)."""


def coin_change(coins, amount):
    """Return the fewest coins needed to make amount, or -1 if impossible."""
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                dp[total] = min(dp[total], dp[total - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0
    assert coin_change([1, 3, 4], 6) == 2
    print("coin_change([1, 2, 5], 11) =", coin_change([1, 2, 5], 11))
    print("All tests passed.")
