# Answer - q06 Why does my query do a full table scan?

- In `EXPLAIN`, a full table scan shows `type = ALL`, `key = NULL`.
- Causes on the SQL side: a function or arithmetic on the column, implicit type conversion (string column compared to a number), leading wildcard `LIKE '%x'`, `OR` across different columns, `<>` / `NOT IN`, or violating the leftmost prefix of a composite index.
- Causes on the data side: the predicate matches a large share of rows, the table is tiny, or the column has very low selectivity - then the optimizer may correctly prefer a sequential scan.
- If many rows are genuinely needed, a scan can be the right plan; reduce the columns read (covering index) instead of forcing an index.
- Verify with `EXPLAIN ANALYZE` whether the scan actually reads that many rows.

---

*Study notes summarized around the topic of [【MySQL性能优化】42 全表扫描](https://www.bilibili.com/video/BV1cx4y1Z7qB) by _不剪发的Tony老师_; not a verbatim transcript.*
