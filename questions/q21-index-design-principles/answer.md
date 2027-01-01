# Answer - q21 What are the principles of good index design?

- Design indexes for the actual workload (top queries from the slow log / `performance_schema`), not for every column.
- Put high-selectivity equality columns first, then range / sort / group columns; prefer one composite index over several single-column ones.
- Avoid redundant and duplicate indexes (e.g. `(a)` when `(a, b)` exists); each index costs write time and buffer pool space.
- Don't index low-cardinality columns alone; keep indexes narrow; use a small, monotonic primary key (auto-increment) to keep secondary indexes compact.
- Avoid indexing very long strings in full - use prefix or generated columns; review index usage stats (`sys.schema_unused_indexes`) periodically.

---

*Study notes summarized around the topic of [【MySQL性能优化】25 索引设计原则](https://www.bilibili.com/video/BV1iu411a7sJ) by _不剪发的Tony老师_; not a verbatim transcript.*
