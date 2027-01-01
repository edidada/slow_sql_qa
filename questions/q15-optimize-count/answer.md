# Answer - q15 How do I optimize COUNT queries?

- InnoDB has no cached row count, so `COUNT(*)` performs a full index scan; pick the **smallest secondary index** for it.
- `COUNT(*)` and `COUNT(1)` behave the same; `COUNT(col)` skips `NULL` values and may require reading that column.
- Add a covering composite index for `WHERE` predicates so the count is answered by an index-only scan.
- Avoid `COUNT(DISTINCT column)` on large tables when possible; a distinct operation needs sorting or hashing.
- For huge tables, approximate counts (`SHOW TABLE STATUS`, `EXPLAIN` rows estimate), a maintained counter table, or `LIMIT`-bounded counts are common substitutes.

---

*Study notes summarized around the topic of [【MySQL性能优化】52 优化COUNT查询](https://www.bilibili.com/video/BV1Xj411r7Ah) by _不剪发的Tony老师_; not a verbatim transcript.*
