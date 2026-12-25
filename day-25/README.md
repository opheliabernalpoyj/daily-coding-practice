# Day 25: LRU Cache

Least-recently-used cache with O(1) `get`/`put`, built on
`collections.OrderedDict`: each access moves the key to the
most-recent end, and inserting beyond capacity evicts the
least-recently-used key.

Run it:

```bash
python3 day-25/lru_cache.py
```
