# Answer - q09 Why should I avoid SELECT *?

- `SELECT *` reads every column: more pages, more network traffic, bigger temporary tables and sort buffers.
- It prevents **covering index** plans: if the query only needs indexed columns, `Using index` is possible; `SELECT *` always forces a lookup to the clustered index.
- Extra columns can also break index-only access for `ORDER BY` / `GROUP BY` and waste memory on large `TEXT` / `BLOB` / `JSON` columns.
- Always list the columns you actually consume, and keep the list in sync with the result mapping.

---

*Study notes summarized around the topic of [【MySQL性能优化】48 避免使用SELECT *](https://www.bilibili.com/video/BV1Cx4y1X7Uh) by _不剪发的Tony老师_; not a verbatim transcript.*
