# Answer - q05 What is the actual execution plan and how do I get it?

- `EXPLAIN` alone only shows the optimizer's estimate; the **actual execution plan** comes from executing the statement.
- On MySQL 8.0.18+ run `EXPLAIN ANALYZE <query>`: it returns a TREE plan annotated with `actual time=...`, `actual rows=N`, `loops=N`.
- Compare `rows` (estimate) with `actual rows` - large gaps mean stale or sampled statistics, correlation between columns, or a wrong cost assumption.
- `EXPLAIN ANALYZE` really executes the query (DML included), so wrap writes in a transaction that you roll back.
- On older versions use `optimizer_trace` (`SET optimizer_trace='enabled=on'`, `SELECT * FROM information_schema.optimizer_trace`) or `performance_schema` events_statements_history.

---

*Study notes summarized around the topic of [【MySQL性能优化】47 实际执行计划](https://www.bilibili.com/video/BV1N14y167ZM) by _不剪发的Tony老师_; not a verbatim transcript.*
