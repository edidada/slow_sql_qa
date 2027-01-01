# Answer - q10 What makes an index unusable (index invalidation) and how do I avoid it?

- Wrapping the indexed column in a function or expression: `WHERE DATE(created_at) = ...`, `WHERE amount + 1 = ...`.
- **Implicit type conversion**: a `VARCHAR` column compared with a number (or different charset / collation) converts the column and disables the index.
- Leading wildcard `LIKE '%abc'`, `OR` across columns without a composite index, `<>` / `NOT IN` on large result sets.
- Violating the leftmost prefix of a composite index, or using a range on an earlier column before equality columns.
- Low selectivity, stale statistics, or a large offset `LIMIT` can make the optimizer skip the index on purpose.
- Fix by rewriting predicates to be sargable, aligning data types and charsets, adding proper composite indexes, and refreshing statistics.

---

*Study notes summarized around the topic of [【MySQL性能优化】50 避免索引失效](https://www.bilibili.com/video/BV18V411G7vQ) by _不剪发的Tony老师_; not a verbatim transcript.*
