"""Day 6: dictionary word frequency.

统计一段文本中每个单词出现的次数，忽略大小写和标点，
返回按次数从高到低排序的 (单词, 次数) 列表。
"""

import re
from collections import Counter


def word_frequency(text: str):
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts = Counter(words)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


def most_common(text: str, n: int = 3):
    return word_frequency(text)[:n]


if __name__ == "__main__":
    sample = "The cat sat on the mat, the cat sat still."
    print(word_frequency(sample))
    print(most_common(sample, 2))

    assert word_frequency("") == []
    assert word_frequency("a a b") == [("a", 2), ("b", 1)]
    assert word_frequency("Hello, hello! HELLO?") == [("hello", 3)]
    assert word_frequency("one two three two one one") == [
        ("one", 3),
        ("two", 2),
        ("three", 1),
    ]
    assert most_common("dog cat dog bird cat dog", 2) == [
        ("dog", 3),
        ("cat", 2),
    ]
    print("All checks passed.")
