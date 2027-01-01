# Answer - q23 What are the limitations of the MySQL optimizer and how do I work around them?

- Cardinality estimates come from sampled statistics and assume independence between columns, so correlated predicates can be badly misestimated.
- Range estimation, `LIMIT` (cost does not account for early stop), subquery materialization and derived-table merging are known weak spots.
- When the estimate is wrong the optimizer may pick a full scan or the wrong join order.
- Workarounds: refresh statistics / build histograms (8.0), rewrite the query, split it, add an index that matches the access path, use `optimizer` hints (`/*+ INDEX(...) */`), or set `optimizer_switch` options.
- Always verify with `EXPLAIN ANALYZE` instead of trusting the estimates.

---

*Study notes summarized around the topic of [【MySQL性能优化】35 优化器的局限性](https://www.bilibili.com/video/BV1ih4y177mb) by _不剪发的Tony老师_; not a verbatim transcript.*
