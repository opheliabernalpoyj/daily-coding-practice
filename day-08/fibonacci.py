"""Day 8: Fibonacci with memoization.

用带记忆的递归计算斐波那契数列，避免重复计算。
"""


def fibonacci(n: int, memo=None) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if memo is None:
        memo = {0: 0, 1: 1}
    if n not in memo:
        memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


def fibonacci_sequence(count: int):
    return [fibonacci(i) for i in range(count)]


if __name__ == "__main__":
    print(fibonacci_sequence(10))

    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(2) == 1
    assert fibonacci(10) == 55
    assert fibonacci(20) == 6765
    assert fibonacci_sequence(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    try:
        fibonacci(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative n should raise ValueError")
    print("All checks passed.")
