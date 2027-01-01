# Answer - q20 How does an index affect ORDER BY and filesort?

- If the `ORDER BY` list matches an index order (same leftmost prefix, no mixed directions before 8.0 descending indexes), MySQL reads rows in index order and avoids `Using filesort`.
- `WHERE a = ? ORDER BY b` can be satisfied by a composite index `(a, b)`; a range on `a` breaks the ordering for `b`.
- A mismatch of sort direction, mixing columns from different tables, or sorting by a non-indexed / computed expression forces a filesort.
- With `ORDER BY ... LIMIT n`, an index can stop reading after `n` rows - a big win for top-N queries.

---

*Study notes summarized around the topic of [【MySQL性能优化】22 索引和排序](https://www.bilibili.com/video/BV1A14y1Q7YQ) by _不剪发的Tony老师_; not a verbatim transcript.*
