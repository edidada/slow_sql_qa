# Answer - q24 Why does MySQL use B+ tree indexes instead of other data structures?

- InnoDB stores data in 16 KB pages; a B+ tree has a very high fan-out, so a table of millions of rows is only 3-4 levels deep - a lookup costs a handful of page reads.
- All rows live in leaf pages and leaves are linked in order: **range scans and ordered output** come for free.
- Every root-to-leaf path has the same length, so performance is stable; internal nodes only store keys, keeping them small.
- Compared with a B-tree (data in internal nodes, smaller fan-out), hash index (no range or sorting), or binary/AVL tree (too many levels, poor page utilization), B+ tree fits disk-based storage best.

---

*Study notes summarized around the topic of [SQL案例分析：数据库索引为什么是B+树？](https://www.bilibili.com/video/BV1F541197Dr) by _不剪发的Tony老师_; not a verbatim transcript.*
