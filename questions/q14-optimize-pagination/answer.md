# Answer - q14 How do I optimize deep pagination queries with LIMIT?

- `LIMIT 1000000, 10` makes MySQL read and discard one million rows before returning ten - the cost grows with the offset.
- **Deferred join**: first select only the primary key with the `LIMIT` on a narrow covering index, then join back for the columns.
- **Keyset / cursor pagination**: `WHERE id > :last_id ORDER BY id LIMIT 10` - constant cost per page and no discarded rows.
- Make sure `ORDER BY` is satisfied by an index (`Using index` instead of `Using filesort`).
- Avoid computing `SQL_CALC_FOUND_ROWS` / `COUNT(*)` for every deep page; cache counts or show a cursor-based 'next page only' UI.

---

*Study notes summarized around the topic of [【MySQL性能优化】51 优化分页查询](https://www.bilibili.com/video/BV1Zx4y1X7HN) by _不剪发的Tony老师_; not a verbatim transcript.*
