# Slow SQL Q&A 仓库评审

评审日期为 2027-01-02，基线为 `5edcf25`。评审覆盖 [README](../README.md)、[25 道题的源稿](../crawler/questions_plan.json)、生成文件、视频快照、两个 Python 脚本和 [GitHub Actions 工作流](../.github/workflows/crawl.yml)。

**结论**　题库适合作为慢 SQL 复习索引。作为实操指南使用前，优先修正 q11 可能改变查询结果的改写建议，并防止抓取失败时自动提交残缺数据。下文列出待改项，本次仅新增评审文档。

## 已验证的内容

| 检查 | 结果 |
| --- | --- |
| 来源可追溯性 | [快照](../crawler/data/tony_slow_sql_videos.json)包含 12 个合集、79 条视频详情，BVID 均唯一。题库引用 25 个不同的 BVID，全部命中。其余 54 条未被引用，README 未承诺逐视频建题。 |
| 生成一致性 | 将 README 和 crawler 复制到空临时目录，用 Python 3.13.2 执行 `python crawler/build_question_folders.py`。按相对路径和统一换行后的 UTF-8 文本比较，README 与 25 × 3 个题目文件全部一致。 |
| 内容组织 | 每题有中英文题干、来源链接、英文答案和结构化元数据。README 明确区分学习笔记与视频逐字稿，方便引用和维护。 |

遵守仓库仅在 Actions 抓取的约定，本次未联网抓取 B 站、核听视频或触发工作流。以下 SQL 评审参照 MySQL 8.4 手册，未在数据库实测，也未逐版本验证 8.0 的差异。

## 高优先级

### 1. q11 的改写可能重复返回同一行

[q11](../questions/q11-index-invalidation-slow-query/answer.md) 建议用 `UNION ALL` 替换 `OR`，没有限定两个分支互斥。以下反例可直接验证。

```sql
WITH t AS (SELECT 1 AS id, 1 AS a, 1 AS b)
SELECT id FROM t WHERE a = 1 OR b = 1;

WITH t AS (SELECT 1 AS id, 1 AS a, 1 AS b)
SELECT id FROM t WHERE a = 1
UNION ALL
SELECT id FROM t WHERE b = 1;
```

第一条预期返回一行，第二条预期返回两行。默认保留原谓词。确需拆分时，第二支可写成 `WHERE b = 1 AND (a = 1) IS NOT TRUE`，从而保留 a 为 NULL 且 b 命中的行。直接换成 `UNION` 又可能合并不同记录投影出的相同值。

**验收**　覆盖同时命中、仅命中一支、NULL、重复投影值，对比每种结果的出现次数，再比较执行时间。

### 2. 抓取失败可能清空快照并被自动推送

[抓取脚本](../crawler/crawl_tony_slow_sql.py#L44-L106) 在重试耗尽后返回 None，分页函数直接结束循环。[主流程](../crawler/crawl_tony_slow_sql.py#L137-L172) 仍写出结果，详情失败的记录也会被跳过。如果合集首页失败，脚本可正常退出并写入空列表。[生成器](../crawler/build_question_folders.py#L25-L65) 会用源稿补回标题和链接，题数仍为 25，但描述变空、时长与统计值变为 null。工作流随后可能把退化后的文件推送到 main。

**验收**　用模拟响应分别制造首页失败、中途断页、单条详情失败。候选结果先写临时文件，校验分页完整性及计划引用的 BVID，异常时保留旧快照、报告缺失项并让任务失败。测试应确认后续提交步骤未执行。合法下架要能单独确认，避免永久写死 79 条的阈值。

## 需要校正的 MySQL 知识点

| 题号 | 问题与建议 | 核对依据 |
| --- | --- | --- |
| q01、q02、q11 | 区分估算与实测。传统计划中 `rows=1000`、`filtered=10` 表示预计约 100 行进入下一步，公式为 `rows × filtered / 100`。有候选索引但 key 为空只说明未选用，需结合 q06 的成本分析判断。 | [EXPLAIN 字段](https://dev.mysql.com/doc/refman/8.4/en/explain-output.html) |
| q05、q25 | 明确 ANALYZE 会执行语句。写操作举例应限定为支持的多表 UPDATE、DELETE，练习优先使用隔离测试库。传统格式观察 type、key、Extra，TREE 观察实际时间、行数和 loops。 | [EXPLAIN 语法](https://dev.mysql.com/doc/refman/8.4/en/explain.html) |
| q07、q17、q20 | q07 对范围列之后的过滤限制写得过强。索引 `(a,b,c)` 上，`a=1 AND b>10 AND c=2` 中 c 仍可能参与索引条件下推。排序也要区分 `ORDER BY b,c` 与单独 `ORDER BY c`，前者可以沿索引顺序读取。 | [条件下推](https://dev.mysql.com/doc/refman/8.4/en/index-condition-pushdown-optimization.html)、[排序优化](https://dev.mysql.com/doc/refman/8.4/en/order-by-optimization.html) |
| q09、q18 | q09 断言 SELECT * 必然回表。若 InnoDB 表仅有主键 id 和带二级索引的 a，二级索引已包含两列。建议沿用 q18 的判断方法，逐列核对查询所需数据。 | [InnoDB 索引](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html) |
| q14 | `Using index` 表示覆盖读取，判断额外排序应检查 `Using filesort`。游标分页避免跳过大偏移量，但残余过滤可能让扫描量超过页大小。排序键不唯一时应加入唯一键，并在游标中保存两者。 | [排序优化](https://dev.mysql.com/doc/refman/8.4/en/order-by-optimization.html) |
| q22 | 将 `cpu_tuple_cost` 改为 MySQL 的 `row_evaluate_cost`，将 `INFORMATION_SCHEMA.INNODB_INDEX_STATS` 改为 `mysql.innodb_index_stats`，避免读者照抄后找不到对应配置或表。 | [成本模型](https://dev.mysql.com/doc/refman/8.4/en/cost-model.html)、[持久化统计](https://dev.mysql.com/doc/refman/8.4/en/innodb-persistent-stats.html) |

## 后续改进与验收

- [ ] **补足案例证据。** q11 和 q25 目前给出了排查步骤。建议共用一套建表、索引和造数脚本，记录 MySQL 版本、数据分布、原查询、改写及两份计划。先验证结果等价，再在相同条件下比较扫描行数和多次执行的延迟。
- [ ] **增加离线检查。** 在 pull request 中使用缓存重新生成到空目录，核对完整文件列表和文本。加入重复 ID、slug 改名留下旧目录、README 索引标记缺失等失败用例。现有生成器只写当前计划内的目录，缺少标记时也会打印成功。
- [ ] **减少无关提交。** 当前 main 上的文档推送也会触发抓取，且每次都会写入抓取时间。建议分开内容生成和远程刷新，保留手动刷新入口。验收时确认仅修改 docs 不触发远程抓取，修改题库仍能检查生成差异。

修订答案时应修改 `crawler/questions_plan.json` 的 `answer_md`，再运行生成器并检查差异。直接编辑 `questions/*/answer.md` 会在下次生成时被覆盖。
