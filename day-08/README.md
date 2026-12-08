# Day 8: Fibonacci with Memoization

用带记忆的递归计算斐波那契数列，避免重复计算。

## 做法

- `fibonacci(0) = 0`，`fibonacci(1) = 1`；
- 其余 `fibonacci(n) = fibonacci(n-1) + fibonacci(n-2)`；
- 用字典缓存已算出的结果，递归时直接查表，时间复杂度降为线性。

## 运行方法

```bash
python3 day-08/fibonacci.py
```

内置 `assert` 自测通过后会打印 `All checks passed.`。
