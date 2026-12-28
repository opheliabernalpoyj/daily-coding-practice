"""Day 28: Longest Increasing Subsequence (patience sorting, O(n log n))."""
from bisect import bisect_left


def length_of_lis(nums: list[int]) -> int:
    """Return the length of the longest strictly increasing subsequence."""
    tails: list[int] = []  # tails[i] = smallest possible tail of an inc. subseq. of length i+1
    for x in nums:
        i = bisect_left(tails, x)  # replace first tail >= x keeps it strictly increasing
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # 2,3,7,101
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4              # 0,1,2,3
    assert length_of_lis([7, 7, 7, 7]) == 1                   # strictly increasing
    assert length_of_lis([]) == 0
    assert length_of_lis([-5, -1, -3, 0]) == 3                 # -5,-3,0 or -5,-1,0
    assert length_of_lis([5, 4, 3, 2, 1]) == 1
    print("All tests passed")
