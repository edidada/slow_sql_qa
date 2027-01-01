# Answer - q02 How do I obtain an execution plan with EXPLAIN?

- Prefix the statement with `EXPLAIN` (`EXPLAIN SELECT ...`, also works for `UPDATE` / `DELETE` / `INSERT ... SELECT`).
- Main columns: `id`, `select_type`, `table`, `partitions`, `type`, `possible_keys`, `key`, `key_len`, `ref`, `rows`, `filtered`, `Extra`.
- `possible_keys` lists candidates, `key` is the one actually chosen, `key_len` tells how many bytes / key parts are used, `rows` x `filtered` estimates the rows produced.
- Plan output formats: traditional table, `EXPLAIN FORMAT=JSON`, `EXPLAIN FORMAT=TREE` (8.0.16+), and `EXPLAIN ANALYZE` for the real run.
- `EXPLAIN FOR CONNECTION <id>` inspects a statement that is already running.
- Without `ANALYZE`, `rows` and `filtered` are estimations derived from statistics, not real counts.

---

*Study notes summarized around the topic of [【MySQL性能优化】37 获取执行计划](https://www.bilibili.com/video/BV1rh4y1E7Fr) by _不剪发的Tony老师_; not a verbatim transcript.*
