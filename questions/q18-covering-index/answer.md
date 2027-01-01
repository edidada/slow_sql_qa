# Answer - q18 What is a covering index and why is it useful?

- A query is covered when every column it needs (in `SELECT` / `WHERE` / `ORDER BY`) is available in the chosen index, so no lookup back to the clustered index (回表) is needed - shown as `Using index` in `Extra`.
- A covering index is not a special index type; it is just a normal index (often composite) that happens to contain all needed columns.
- Because secondary index entries store the primary key, a wide or random primary key enlarges every secondary index.
- Trade-off: more or wider indexes speed up reads but slow down writes, so cover only the hottest queries.

---

*Study notes summarized around the topic of [【MySQL性能优化】21 覆盖索引](https://www.bilibili.com/video/BV1vV4y1U7iq) by _不剪发的Tony老师_; not a verbatim transcript.*
