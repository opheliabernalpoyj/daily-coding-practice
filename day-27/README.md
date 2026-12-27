# Day 27: Kth largest element

Given a list of numbers and an integer `k`, find the kth largest
element (duplicates count as separate elements).

## Approach

Keep a min-heap of size `k`: push each number, and whenever the heap
grows past `k`, pop the smallest. At the end the heap holds the `k`
largest values, so its root is the kth largest. Time is O(n log k)
and extra space is O(k).

## Run

```bash
python3 day-27/kth_largest.py
```
