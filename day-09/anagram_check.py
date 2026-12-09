"""Day 9: anagram check.

判断两个字符串是否为字母异位词：忽略大小写和空格，
字母种类和出现次数完全相同即为异位词。
"""

from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    def letters(text: str):
        return Counter(char for char in text.lower() if char.isalpha())

    return letters(first) == letters(second)


if __name__ == "__main__":
    for pair in [("listen", "silent"), ("hello", "world"), ("Dormitory", "dirty room")]:
        print(f"{pair[0]!r} vs {pair[1]!r} -> {is_anagram(*pair)}")

    assert is_anagram("listen", "silent") is True
    assert is_anagram("Dormitory", "dirty room") is True
    assert is_anagram("Astronomer", "Moon starer") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("apple", "pale") is False
    assert is_anagram("", "") is True
    print("All checks passed.")
