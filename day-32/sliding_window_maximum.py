"""Day 32: Sliding window maximum.

Monotonic decreasing deque of indices: each index enters and leaves once,
so O(n) time and O(k) space. The deque front is always the window maximum.
"""

from collections import deque


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if not nums or k <= 0:
        return []
    k = min(k, len(nums))
    window: deque[int] = deque()
    result = []
    for i, value in enumerate(nums):
        # Drop indices that have slid out of the window.
        if window and window[0] <= i - k:
            window.popleft()
        # Keep the deque decreasing: smaller tail values can never
        # become the maximum while this larger, newer value is present.
        while window and nums[window[-1]] <= value:
            window.pop()
        window.append(i)
        if i >= k - 1:
            result.append(nums[window[0]])
    return result


if __name__ == "__main__":
    assert sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sliding_window_maximum([1], 1) == [1]
    assert sliding_window_maximum([9, 11], 2) == [11]
    assert sliding_window_maximum([4, 3, 2, 1], 2) == [4, 3, 2]
    assert sliding_window_maximum([1, 2, 3, 4], 2) == [2, 3, 4]
    assert sliding_window_maximum([7, 7, 7], 2) == [7, 7]
    assert sliding_window_maximum([], 3) == []
    assert sliding_window_maximum([5, 4], 10) == [5]
    print("All tests passed")
