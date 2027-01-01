# Answer - q04 What do the values in the EXPLAIN Extra column mean?

- `Using index`: a **covering index** is used, no lookup back to the table.
- `Using where`: rows are filtered after being read (row-by-row check).
- `Using index condition`: **index condition pushdown** - part of the `WHERE` predicate is evaluated in the storage engine.
- `Using filesort`: results are sorted outside the index - usually worth an index that matches `ORDER BY`.
- `Using temporary`: a temporary table is built (often `GROUP BY` / `DISTINCT` / `UNION`), a common performance red flag.
- `Using index for group-by`, `Using index for skip scan`, `Backward index scan`, `Using MRR`, `Using join buffer (hash join / Block Nested Loop)`.
- `Select tables optimized away`, `Impossible WHERE`, `Zero limit`, `Distinct`: plan shortcuts.
- `Using union` / `Using sort_union` / `Using intersect`: **index merge** plans.

---

*Study notes summarized around the topic of [【MySQL性能优化】43 执行计划Extra字段](https://www.bilibili.com/video/BV1Z8411U7kM) by _不剪发的Tony老师_; not a verbatim transcript.*
