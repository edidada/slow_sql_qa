# Answer - q13 How should I create an index on a string (character type) column?

- Match the column type with how it is queried: numeric identifiers stored as `VARCHAR` must be compared with string literals, otherwise implicit conversion kills the index.
- Pick `VARCHAR` over `CHAR` for variable-length values, choose the smallest sufficient length under `utf8mb4`, and keep collation consistent across tables.
- For long strings (URL, email, remark) use a **prefix index** (`INDEX(col(16))`) or a generated / hash column instead of indexing the whole value.
- Check cardinality before indexing: a low-selectivity column (status, gender) rarely benefits from a single-column index.
- For `LIKE 'abc%'` the index works; leading wildcard `'%abc'` does not.

---

*Study notes summarized around the topic of [SQL面试题：字符类型字段怎么创建索引？](https://www.bilibili.com/video/BV1US4y1n7dg) by _不剪发的Tony老师_; not a verbatim transcript.*
