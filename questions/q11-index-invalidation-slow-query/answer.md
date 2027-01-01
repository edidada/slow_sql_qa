# Answer - q11 Case study: how do I optimize a slow query caused by index invalidation?

- Start from the slow query log entry and reproduce with `EXPLAIN`: if `possible_keys` is not NULL but `key` is NULL or `type = ALL`, the index exists but cannot be used.
- Inspect the predicates one by one for invalidation patterns: function on the column, implicit cast, leading wildcard, `OR`, wrong prefix order, charset mismatch.
- Rewrite the predicate (move the function to the constant side, compare with the right literal type, replace `OR` with `UNION ALL` or a composite index).
- If the index does not fit the predicate order, create a composite index with equality columns first, then range / sort columns.
- Confirm with `EXPLAIN ANALYZE`: `type` drops to `ref` / `range`, `rows` and `actual rows` shrink, execution time improves.

---

*Study notes summarized around the topic of [SQL面试题：索引失效导致的慢查询优化](https://www.bilibili.com/video/BV1kgnFzMEe2) by _不剪发的Tony老师_; not a verbatim transcript.*
