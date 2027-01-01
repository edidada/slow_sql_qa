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
<!-- QUESTIONS:END -->
