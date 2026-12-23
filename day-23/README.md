# Day 23: Coin Change

Dynamic programming: `dp[x]` is the fewest coins needed to make amount `x`.
For each amount, try every coin that fits and keep the best result.
Unreachable amounts stay at a sentinel value and return `-1`.

Run:

```bash
python3 day-23/coin_change.py
```
