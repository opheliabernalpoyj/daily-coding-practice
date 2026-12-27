"""Day 27: Kth largest element - min-heap of size k, O(n log k)."""

import heapq


def kth_largest(nums, k):
    if not 1 <= k <= len(nums):
        raise ValueError("k out of range")
    heap = []
    for n in nums:
        heapq.heappush(heap, n)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


if __name__ == "__main__":
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([1], 1) == 1
    assert kth_largest([-1, -5, 0], 1) == 0
    assert kth_largest([-1, -5, 0], 3) == -5
    try:
        kth_largest([1, 2], 3)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
    print("All tests passed")
