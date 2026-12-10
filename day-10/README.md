# Day 10: Two Sum

在数组中找到两个数，使它们的和等于目标值，返回它们的下标。

## 做法

- 遍历数组，用哈希表记录每个数出现过的下标；
- 对当前数 `x`，检查 `target - x` 是否已在表中，在则返回两下标；
- 否则把当前数存入表，继续遍历；无解返回 `None`。

## 运行方法

```bash
python3 day-10/two_sum.py
```

内置 `assert` 自测通过后会打印 `All checks passed.`。
