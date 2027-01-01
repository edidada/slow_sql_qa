# Answer - q08 What is index merge and when does it hurt performance?

- **Index merge** means the optimizer uses several indexes of one table in a single query and merges their row ids: `Using union`, `Using sort_union`, `Using intersect` in `Extra`.
- `union` / `sort_union` typically appear for `OR` predicates on different indexed columns; `intersect` for `AND` predicates on separately indexed columns.
- Each extra index scan plus the merge (and often a sort of row ids for `sort_union`) costs CPU and memory, so it can be slower than one well-chosen composite index.
- It is often a hint that index design should change: build a composite index matching the predicates instead.
- For diagnosis you can compare plans with `optimizer_switch='index_merge=off'` to see the alternative cost.

---

*Study notes summarized around the topic of [【MySQL性能优化】40 索引合并](https://www.bilibili.com/video/BV1gz4y177jz) by _不剪发的Tony老师_; not a verbatim transcript.*
