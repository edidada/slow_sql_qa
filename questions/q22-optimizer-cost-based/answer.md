# Answer - q22 How does MySQL's cost-based optimizer choose an execution plan?

- The optimizer enumerates access paths per table and join orders, estimates a **cost** for each, and keeps the cheapest one.
- Cost = IO cost (pages read; `io_block_read_cost` differs for HDD/SSD) + CPU cost (row evaluation, `cpu_tuple_cost`) + temporary-table / sort costs.
- Estimates rely on statistics: table rows, index cardinality, `INFORMATION_SCHEMA.INNODB_INDEX_STATS`; InnoDB samples pages (`innodb_stats_persistent_sample_pages`), so statistics are approximate.
- Index range scans include the random IO of looking up rows in the clustered index, which is why a scan can be chosen over an index when a large fraction of rows qualifies.
- `ANALYZE TABLE` refreshes statistics and is the first thing to check when a good index is ignored.

---

*Study notes summarized around the topic of [【MySQL性能优化】31 基于成本的优化](https://www.bilibili.com/video/BV17V4y1y7P2) by _不剪发的Tony老师_; not a verbatim transcript.*
