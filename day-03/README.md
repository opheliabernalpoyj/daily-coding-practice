# Day 3: Prime Check（素数判断）

## 做法

- `is_prime(n)`：小于 2 的数不是素数；2 是素数；除 2 以外的偶数不是素数；
  其余情况只需试除到 `sqrt(n)` 的奇数因子，有整除即不是素数。
- `primes_up_to(limit)`：用 `is_prime` 筛出 2 到 `limit` 之间的全部素数。

## 运行方法

```bash
python3 day-03/prime_check.py
```

## 自测

文件末尾有 `assert` 自测，覆盖素数、合数、0、1、负数和边界情况；
运行通过会打印 50 以内的素数并输出 `All asserts passed.`。
