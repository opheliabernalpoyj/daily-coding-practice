# Day 16: Merge Intervals

Merge all overlapping (or touching) `[start, end]` intervals.

## Approach

1. Sort the intervals by their start value.
2. Walk through them once, keeping a list of merged intervals.
3. If the current interval starts at or before the end of the last
   merged interval, extend that interval's end; otherwise start a
   new merged interval.

This runs in O(n log n) time because of the sort, and O(n) extra space.

## Run

```bash
python3 day-16/merge_intervals.py
```
