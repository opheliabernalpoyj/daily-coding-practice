# Day 6: Dictionary Word Frequency

统计一段文本中每个单词出现的次数，忽略大小写和标点，按次数从高到低排序。

## 做法

- 用正则提取小写字母数字单词，统一转小写；
- 用 `collections.Counter` 统计每个单词的出现次数；
- 按次数降序、单词升序排序，取前 N 个即为最常见单词。

## 运行方法

```bash
python3 day-06/word_frequency.py
```

内置 `assert` 自测通过后会打印 `All checks passed.`。
