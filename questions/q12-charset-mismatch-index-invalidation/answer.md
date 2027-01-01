# Answer - q12 Why does a character set mismatch make an index unusable?

- When two columns (or a column and a literal) use different character sets or collations, MySQL has to convert one side - usually the indexed column - before comparing, so the index order no longer matches the predicate.
- Typical symptoms: join between a `utf8` table and a `utf8mb4` table, or a connection / literal collation different from the column collation; `EXPLAIN` shows `type = ALL` while `possible_keys` is populated.
- Fix: unify `CHARACTER SET` and `COLLATE` for the related tables and columns (`ALTER TABLE ... CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci`), and keep the client connection charset consistent.
- After the conversion, verify with `EXPLAIN` that the index is used again.

---

*Study notes summarized around the topic of [SQL案例分析：字符集不一致导致索引失效](https://www.bilibili.com/video/BV1wW4y1S74g) by _不剪发的Tony老师_; not a verbatim transcript.*
