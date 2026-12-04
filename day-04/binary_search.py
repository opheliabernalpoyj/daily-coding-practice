"""Day 4: binary search.

在已排序的列表中用二分查找定位目标值，返回其下标，未找到返回 -1。
"""


def binary_search(sorted_list, target):
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


if __name__ == "__main__":
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in [23, 2, 91, 7]:
        print(f"{target} -> {binary_search(numbers, target)}")

    assert binary_search(numbers, 23) == 5
    assert binary_search(numbers, 2) == 0
    assert binary_search(numbers, 91) == 9
    assert binary_search(numbers, 7) == -1
    assert binary_search([], 1) == -1
    assert binary_search([42], 42) == 0
    print("All checks passed.")
