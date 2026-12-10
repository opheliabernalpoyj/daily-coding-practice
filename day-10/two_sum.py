"""Day 10: two sum with a hash map.

在数组中找到两个数，使它们的和等于目标值，返回它们的下标。
用哈希表一次遍历完成，时间复杂度 O(n)。
"""


def two_sum(nums, target):
    seen = {}
    for index, value in enumerate(nums):
        complement = target - value
        if complement in seen:
            return [seen[complement], index]
        seen[value] = index
    return None


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))
    print(two_sum([3, 2, 4], 6))

    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4], -6) == [1, 3]
    assert two_sum([1, 2, 3], 10) is None
    print("All checks passed.")
