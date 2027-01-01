# Answer - q17 What is the leftmost prefix rule of a composite index?

- For a composite index `(a, b, c)`, MySQL can use the index for `a`, `(a, b)` or `(a, b, c)`, but not for `b` alone or `(b, c)` - that is the leftmost prefix rule.
- The index is ordered by `a` first, then `b` inside equal `a`, then `c`; skipping `a` breaks the ordered search.
- Once a **range condition** is applied to a key part, later key parts can no longer be used for sorting (and only conditionally for filtering, via index condition pushdown).
- Design order: equality columns first, then range / sort / grouping columns; 8.0's skip scan can help in some cases where the leading column has very few values, but it is not a replacement for correct ordering.

---

*Study notes summarized around the topic of [SQL面试题：什么是索引的最左匹配原则](https://www.bilibili.com/video/BV18g411Q7vy) by _不剪发的Tony老师_; not a verbatim transcript.*
