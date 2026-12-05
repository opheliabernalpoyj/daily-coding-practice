"""Day 5: merge sort.

Sort a list of numbers with merge sort (divide and conquer):
split the list in half, sort each half recursively, then merge
the two sorted halves back together in order.
"""


def merge_sort(items):
    """Return a new list with the elements of *items* in ascending order."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main():
    numbers = [38, 27, 43, 3, 9, 82, 10]
    print("before:", numbers)
    print("after: ", merge_sort(numbers))


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([5]) == [5]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    assert merge_sort([4, 2, 4, 1, 2]) == [1, 2, 2, 4, 4]
    assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]
    assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
    print("All asserts passed.")
    main()
