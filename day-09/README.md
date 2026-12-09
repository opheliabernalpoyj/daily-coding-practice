# Day 9: Anagram Check

判断两个字符串是否为字母异位词：忽略大小写和空格，字母种类和出现次数完全相同即为异位词。

## 做法

- 把两个字符串转小写，只保留字母；
- 用 `collections.Counter` 统计各自的字母出现次数；
- 两个计数器相等即为异位词。

## 运行方法

```bash
python3 day-09/anagram_check.py
```

内置 `assert` 自测通过后会打印 `All checks passed.`。
