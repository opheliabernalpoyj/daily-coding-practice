# Day 31: Maximum Subarray

Find the contiguous subarray with the largest sum using Kadane's
algorithm: scan once, keeping the best sum ending at the current
position (either extend the previous subarray or start fresh here)
and the best sum seen so far. Time O(n), extra space O(1).

## Run

```bash
python3 day-31/maximum_subarray.py
```
