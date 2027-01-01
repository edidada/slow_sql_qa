# Answer - q03 What EXPLAIN output formats exist and how do I read them?

- **Traditional table**: compact, good for a quick scan of `type` / `key` / `rows` / `Extra`.
- **JSON** (`FORMAT=JSON`): exposes `query_block`, `cost_info` (`query_cost`, `read_cost`, `eval_cost`), `used_columns`, `attached_condition`, `key_length`, `rows_examined_per_scan` - useful for cost investigation.
- **TREE** (`FORMAT=TREE`, 8.0.16+): shows the actual plan tree including index condition pushdown, join order and sort nodes in reading order.
- `EXPLAIN ANALYZE` (8.0.18+) uses TREE plus real `actual time`, `actual rows`, `loops`.
- Pick the format by task: table for daily triage, JSON for cost details, TREE / ANALYZE for understanding complex joins and misestimates.

---

*Study notes summarized around the topic of [【MySQL性能优化】45 EXPLAIN输出格式](https://www.bilibili.com/video/BV19V4y147ee) by _不剪发的Tony老师_; not a verbatim transcript.*
