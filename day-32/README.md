# Day 32: Sliding Window Maximum

Find the maximum in each sliding window of size `k` using a monotonic
decreasing deque of indices. Each index enters and leaves the deque once,
so the algorithm runs in O(n) time and O(k) space. The deque front always
holds the index of the current window maximum.

## Run

```bash
python3 day-32/sliding_window_maximum.py
```

Expected output: `All tests passed`
