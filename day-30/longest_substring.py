"""Day 30: Longest substring without repeating characters.

Sliding window with a dict of last-seen indices: O(n) time, O(min(n, alphabet)) space.
"""


def longest_substring_without_repeating(s: str) -> int:
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert longest_substring_without_repeating("abcabcbb") == 3
    assert longest_substring_without_repeating("bbbbb") == 1
    assert longest_substring_without_repeating("pwwkew") == 3
    assert longest_substring_without_repeating("") == 0
    assert longest_substring_without_repeating("a") == 1
    assert longest_substring_without_repeating("abba") == 2
    assert longest_substring_without_repeating("dvdf") == 3
    assert longest_substring_without_repeating("abcdef") == 6
    print("All tests passed")
