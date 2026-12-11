"""Day 11: quick sort.

快速排序：选中间元素为基准，把小于基准的放左边、
大于基准的放右边，再对两边递归排序。
"""


def quick_sort(items):
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    left = [x for x in items if x < pivot]
    middle = [x for x in items if x == pivot]
    right = [x for x in items if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    sample = [38, 27, 43, 3, 9, 82, 10]
    print(f"before: {sample}")
    print(f"after:  {quick_sort(sample)}")

    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, 5, 5, 1]) == [1, 5, 5, 5]
    assert quick_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
    assert quick_sort([9, -3, 0, 4, -1]) == [-3, -1, 0, 4, 9]
    print("All checks passed.")
