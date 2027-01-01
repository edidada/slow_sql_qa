# Slow SQL Q&A

A curated knowledge base of **slow SQL** questions and answers for backend engineers and DBAs.

Each question lives in its own folder under [`questions/`](questions/), so it is easy to read, cite and extend.

## Sources

| Source | Status | Notes |
| --- | --- | --- |
| Bilibili UP主 **[_不剪发的Tony老师_](https://space.bilibili.com/473901592)** (mid `473901592`) | ✅ Crawled | MySQL performance optimization & SQL programming series |
| ChatGPT | ⏳ Pending | Will be added later |

> All notes are original study summaries written around the topics of the referenced videos.
> Video titles, descriptions and links are used for citation only; no verbatim transcripts are redistributed.
> Copyright of the videos belongs to the original author.

## Repository layout

```text
slow_sql_qa/
├── README.md
├── .github/workflows/crawl.yml      # runs the crawler on GitHub Actions
├── crawler/
│   ├── crawl_tony_slow_sql.py       # crawls collections + slow-SQL videos of the UP主
│   ├── questions_plan.json          # curated list: one entry = one question folder
│   ├── build_question_folders.py    # generates questions/<id>-<slug>/ from crawled data
│   └── data/
│       └── tony_slow_sql_videos.json
└── questions/
    └── q01-slow-query-analysis/
        ├── question.md              # the question + source video
        ├── answer.md                # key points and explanation
        └── meta.json                # machine-readable metadata
```

## How it works

1. **Crawling runs on GitHub Actions only** — never on a local Windows or WSL machine.
2. The workflow `Crawl Bilibili slow SQL videos` runs on every push to `main` and can also be
   started manually (`workflow_dispatch`).
3. It calls public Bilibili web APIs (no login required):
   - `x/polymer/web-space/seasons_series_list` — collections of the uploader
   - `x/polymer/web-space/seasons_archives_list` — all videos in each collection
   - `x/web-interface/view` — metadata of each selected video (description, stats, cid)
4. `crawl_tony_slow_sql.py` filters slow-SQL related videos by keywords and writes
   `crawler/data/tony_slow_sql_videos.json`.
5. `build_question_folders.py` merges the crawled metadata with `questions_plan.json` and
   regenerates one folder per question under `questions/`.
6. The workflow commits the refreshed data and question folders back to `main`.

### Run locally against a cached snapshot (optional, no network)

```bash
python crawler/build_question_folders.py
```

### Trigger the crawler on GitHub Actions

```bash
gh workflow run crawl.yml --repo edidada/slow_sql_qa
gh run watch --repo edidada/slow_sql_qa
```

## Question index

<!-- QUESTIONS:START -->
| Folder | Question | Source video |
| --- | --- | --- |
| [q01](questions/q01-slow-query-analysis/) | How do I analyze slow queries in MySQL? | [BV1rP411e773](https://www.bilibili.com/video/BV1rP411e773) |
| [q02](questions/q02-get-execution-plan/) | How do I obtain an execution plan with EXPLAIN? | [BV1rh4y1E7Fr](https://www.bilibili.com/video/BV1rh4y1E7Fr) |
| [q03](questions/q03-explain-output-format/) | What EXPLAIN output formats exist and how do I read them? | [BV19V4y147ee](https://www.bilibili.com/video/BV19V4y147ee) |
| [q04](questions/q04-explain-extra-field/) | What do the values in the EXPLAIN Extra column mean? | [BV1Z8411U7kM](https://www.bilibili.com/video/BV1Z8411U7kM) |
| [q05](questions/q05-actual-execution-plan/) | What is the actual execution plan and how do I get it? | [BV1N14y167ZM](https://www.bilibili.com/video/BV1N14y167ZM) |
| [q06](questions/q06-full-table-scan/) | Why does my query do a full table scan? | [BV1cx4y1Z7qB](https://www.bilibili.com/video/BV1cx4y1Z7qB) |
| [q07](questions/q07-index-range-lookup/) | How does MySQL use an index for range lookups? | [BV1wk4y1N7Fo](https://www.bilibili.com/video/BV1wk4y1N7Fo) |
| [q08](questions/q08-index-merge/) | What is index merge and when does it hurt performance? | [BV1gz4y177jz](https://www.bilibili.com/video/BV1gz4y177jz) |
| [q09](questions/q09-avoid-select-star/) | Why should I avoid SELECT *? | [BV1Cx4y1X7Uh](https://www.bilibili.com/video/BV1Cx4y1X7Uh) |
| [q10](questions/q10-avoid-index-invalidation/) | What makes an index unusable (index invalidation) and how do I avoid it? | [BV18V411G7vQ](https://www.bilibili.com/video/BV18V411G7vQ) |
| [q11](questions/q11-index-invalidation-slow-query/) | Case study: how do I optimize a slow query caused by index invalidation? | [BV1kgnFzMEe2](https://www.bilibili.com/video/BV1kgnFzMEe2) |
| [q12](questions/q12-charset-mismatch-index-invalidation/) | Why does a character set mismatch make an index unusable? | [BV1wW4y1S74g](https://www.bilibili.com/video/BV1wW4y1S74g) |
| [q13](questions/q13-string-column-index/) | How should I create an index on a string (character type) column? | [BV1US4y1n7dg](https://www.bilibili.com/video/BV1US4y1n7dg) |
| [q14](questions/q14-optimize-pagination/) | How do I optimize deep pagination queries with LIMIT? | [BV1Zx4y1X7HN](https://www.bilibili.com/video/BV1Zx4y1X7HN) |
| [q15](questions/q15-optimize-count/) | How do I optimize COUNT queries? | [BV1Xj411r7Ah](https://www.bilibili.com/video/BV1Xj411r7Ah) |
| [q16](questions/q16-clause-execution-order/) | Why does SQL clause execution order matter for writing efficient queries? | [BV1o14y1B7Mc](https://www.bilibili.com/video/BV1o14y1B7Mc) |
| [q17](questions/q17-composite-index-leftmost-prefix/) | What is the leftmost prefix rule of a composite index? | [BV18g411Q7vy](https://www.bilibili.com/video/BV18g411Q7vy) |
| [q18](questions/q18-covering-index/) | What is a covering index and why is it useful? | [BV1vV4y1U7iq](https://www.bilibili.com/video/BV1vV4y1U7iq) |
| [q19](questions/q19-prefix-index/) | When and how should I use a prefix index? | [BV1sh411F7F2](https://www.bilibili.com/video/BV1sh411F7F2) |
| [q20](questions/q20-index-and-sort/) | How does an index affect ORDER BY and filesort? | [BV1A14y1Q7YQ](https://www.bilibili.com/video/BV1A14y1Q7YQ) |
| [q21](questions/q21-index-design-principles/) | What are the principles of good index design? | [BV1iu411a7sJ](https://www.bilibili.com/video/BV1iu411a7sJ) |
| [q22](questions/q22-optimizer-cost-based/) | How does MySQL's cost-based optimizer choose an execution plan? | [BV17V4y1y7P2](https://www.bilibili.com/video/BV17V4y1y7P2) |
| [q23](questions/q23-optimizer-limitations/) | What are the limitations of the MySQL optimizer and how do I work around them? | [BV1ih4y177mb](https://www.bilibili.com/video/BV1ih4y177mb) |
| [q24](questions/q24-why-bplus-tree-index/) | Why does MySQL use B+ tree indexes instead of other data structures? | [BV1F541197Dr](https://www.bilibili.com/video/BV1F541197Dr) |
| [q25](questions/q25-optimization-case/) | Walk through a SQL optimization case from symptom to fix. | [BV19P411r7yb](https://www.bilibili.com/video/BV19P411r7yb) |
<!-- QUESTIONS:END -->
