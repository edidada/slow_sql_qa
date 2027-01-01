# Answer - q01 How do I analyze slow queries in MySQL?

- The most common reason for a slow query is **accessing too much data**: too many rows, or too many columns.
- Turn on the slow query log (`slow_query_log = ON`, tune `long_query_time`, consider `log_queries_not_using_indexes`) and rank statements by **total time = calls x average latency** (`mysqldumpslow`, `pt-query-digest`).
- For each candidate run `EXPLAIN` (or `EXPLAIN ANALYZE`): compare `rows` examined with rows actually returned, check `type` (`ALL`, `index`, `range`, `ref`), `key`, `key_len`, `Extra`.
- Typical fixes: add or fix a composite index, make the query **covering** to avoid going back to the clustered index, select only the columns needed, add `LIMIT`, and rewrite predicates so they are sargable.
- Also check data types, statistics freshness (`ANALYZE TABLE`) and whether an implicit conversion or function on an indexed column blocks index usage.

---

*Study notes summarized around the topic of [【MySQL性能优化】36 慢查询分析](https://www.bilibili.com/video/BV1rP411e773) by _不剪发的Tony老师_; not a verbatim transcript.*
