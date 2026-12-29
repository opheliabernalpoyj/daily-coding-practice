"""Day 29: Edit Distance (Levenshtein, dynamic programming O(m*n))."""


def edit_distance(a: str, b: str) -> int:
    """Return the min insertions/deletions/substitutions turning a into b."""
    # dp[j] = distance between a[:i] and b[:j]; keep one row, O(n) space.
    dp = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        prev, dp[0] = dp[0], i
        for j, cb in enumerate(b, 1):
            cur = dp[j]
            dp[j] = min(
                dp[j] + 1,               # delete ca
                dp[j - 1] + 1,           # insert cb
                prev + (ca != cb),       # substitute (or keep if equal)
            )
            prev = cur
    return dp[-1]


if __name__ == "__main__":
    assert edit_distance("horse", "ros") == 3      # horse->rorse->rose->ros
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "") == 0
    assert edit_distance("", "abc") == 3
    assert edit_distance("abc", "") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("same", "same") == 0
    assert edit_distance("flaw", "lawn") == 2
    print("All tests passed")
