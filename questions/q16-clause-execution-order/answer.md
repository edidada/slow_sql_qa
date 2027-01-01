# Answer - q16 Why does SQL clause execution order matter for writing efficient queries?

- Logical order: `FROM` / `JOIN` -> `WHERE` -> `GROUP BY` -> `HAVING` -> `SELECT` (aliases, window functions) -> `DISTINCT` -> `ORDER BY` -> `LIMIT`.
- Because `WHERE` runs before `SELECT`, a column alias cannot be referenced in `WHERE`; `HAVING` filters after grouping, so row predicates belong in `WHERE`.
- Window functions run after `WHERE` / `GROUP BY` and before `ORDER BY`, which is why they cannot filter rows directly.
- Writing predicates that can be pushed down to the scan (`WHERE` on indexed columns) helps the engine use an index; filtering late (`HAVING`) forces the engine to read and group more rows.

---

*Study notes summarized around the topic of [【MySQL性能优化】53 SQL子句执行顺序](https://www.bilibili.com/video/BV1o14y1B7Mc) by _不剪发的Tony老师_; not a verbatim transcript.*
