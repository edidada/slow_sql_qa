# Answer - q07 How does MySQL use an index for range lookups?

- Range access (`type = range`) covers `=`, `<>`, `>`, `>=`, `<`, `<=`, `IS NULL`, `BETWEEN`, `LIKE 'prefix%'` and `IN (...)` on indexed columns.
- For a composite index, `key_len` shows how many key parts are actually used; once a range condition is hit, later key parts can no longer be used for filtering or sorting.
- On a secondary index the engine first scans the index range, then does a **bookmark lookup** (回表) by primary key for every matching row - many matches turn into random IO.
- `rows` is only an estimate; `filtered` shows how much of it survives the remaining predicates.
- If the range is wide, a covering index or a full scan can be cheaper than the random lookups.

---

*Study notes summarized around the topic of [【MySQL性能优化】39 索引范围查找](https://www.bilibili.com/video/BV1wk4y1N7Fo) by _不剪发的Tony老师_; not a verbatim transcript.*
