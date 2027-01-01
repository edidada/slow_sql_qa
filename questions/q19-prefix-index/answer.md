# Answer - q19 When and how should I use a prefix index?

- Use a prefix index (`INDEX(col(10))`) for long strings (`VARCHAR(255+)`, `TEXT`) to shrink the index while keeping decent selectivity.
- Improve the length empirically: `SELECT COUNT(DISTINCT LEFT(col, n)) / COUNT(*)` for several `n` values until selectivity stops improving.
- A prefix index cannot be used as a covering index and cannot satisfy `ORDER BY` / `GROUP BY` over the whole column.
- It still helps for `=` and prefix `LIKE` lookups, then the engine rechecks the full value after the lookup.

---

*Study notes summarized around the topic of [【MySQL性能优化】17 前缀索引](https://www.bilibili.com/video/BV1sh411F7F2) by _不剪发的Tony老师_; not a verbatim transcript.*
