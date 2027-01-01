# Answer - q25 Walk through a SQL optimization case from symptom to fix.

- Step 1: identify the slow statement from the slow log / APM, confirm its frequency and total time.
- Step 2: run `EXPLAIN` and `EXPLAIN ANALYZE`; note `type`, `key`, `rows` vs `actual rows`, and `Extra` (`Using filesort`, `Using temporary`, `Using where`).
- Step 3: classify the bottleneck - missing / unusable index, too many columns (`SELECT *`), deep pagination, bad join order, or too many rows returned.
- Step 4: apply the smallest change that fixes it: rewrite the predicate, add a matching composite / covering index, split the query, or add `LIMIT`.
- Step 5: verify with `EXPLAIN ANALYZE` and compare latency; check for regression on writes and other queries.

---

*Study notes summarized around the topic of [SQL面试题：一个优化案例](https://www.bilibili.com/video/BV19P411r7yb) by _不剪发的Tony老师_; not a verbatim transcript.*
