#!/usr/bin/env python3
"""Generate one folder per slow-SQL question under questions/.

Inputs:
  - crawler/questions_plan.json        curated questions (source of truth)
  - crawler/data/tony_slow_sql_videos.json   crawled video metadata (optional)

For each question it (re)writes:
  questions/<id>-<slug>/question.md
  questions/<id>-<slug>/answer.md
  questions/<id>-<slug>/meta.json
and refreshes the question index table in README.md.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "crawler" / "questions_plan.json"
DATA = ROOT / "crawler" / "data" / "tony_slow_sql_videos.json"
QDIR = ROOT / "questions"
README = ROOT / "README.md"


def load_video_meta() -> dict:
    if not DATA.exists():
        return {}
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    return {v["bvid"]: v for v in payload.get("videos", [])}


def main() -> None:
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    meta_by_bvid = load_video_meta()
    QDIR.mkdir(parents=True, exist_ok=True)

    rows = []
    for item in plan:
        folder_name = f"{item['id']}-{item['slug']}"
        folder = QDIR / folder_name
        folder.mkdir(parents=True, exist_ok=True)
        crawled = meta_by_bvid.get(item["bvid"], {})
        url = crawled.get("url") or f"https://www.bilibili.com/video/{item['bvid']}"
        video_title = crawled.get("title") or item["video_title"]
        meta = {
            "id": item["id"],
            "slug": item["slug"],
            "question": item["question"],
            "question_zh": item["question_zh"],
            "source": {
                "platform": "bilibili",
                "uploader": "_不剪发的Tony老师_",
                "uploader_mid": 473901592,
                "bvid": item["bvid"],
                "title": video_title,
                "collection": item.get("collection"),
                "url": url,
                "desc": crawled.get("desc", ""),
                "duration_seconds": crawled.get("duration"),
                "pubdate": crawled.get("pubdate"),
                "views": crawled.get("view"),
                "likes": crawled.get("like"),
            },
        }
        (folder / "meta.json").write_text(
            json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )

        question_md = f"""# {item['id']} - {item['question']}

> 中文：{item['question_zh']}

## Source video

| Field | Value |
| --- | --- |
| Uploader | [_不剪发的Tony老师_](https://space.bilibili.com/473901592) |
| Collection | {item.get('collection', '')} |
| Video | [{video_title}]({url}) |
| BVID | `{item['bvid']}` |

## Question

{item['question']}
"""
        (folder / "question.md").write_text(question_md, encoding="utf-8")

        answer_md = f"""# Answer - {item['id']} {item['question']}

{item['answer_md']}

---

*Study notes summarized around the topic of [{video_title}]({url}) by _不剪发的Tony老师_; not a verbatim transcript.*
"""
        (folder / "answer.md").write_text(answer_md, encoding="utf-8")

        rows.append(
            f"| [{item['id']}](questions/{folder_name}/) | {item['question']} | "
            f"[{item['bvid']}]({url}) |"
        )

    table = "\n".join(
        ["| Folder | Question | Source video |", "| --- | --- | --- |"] + rows
    )
    if README.exists():
        text = README.read_text(encoding="utf-8")
        start, end = "<!-- QUESTIONS:START -->", "<!-- QUESTIONS:END -->"
        if start in text and end in text:
            pre = text.split(start)[0]
            post = text.split(end)[1]
            README.write_text(f"{pre}{start}\n{table}\n{end}{post}", encoding="utf-8")

    print(f"built {len(plan)} question folders under {QDIR}")


if __name__ == "__main__":
    main()
