#!/usr/bin/env python3
"""Crawl slow-SQL related videos from Bilibili UP主 _不剪发的Tony老师_ (mid=473901592).

It collects:
  1. every collection (合集) of the uploader and its full archive list;
  2. slow-SQL / query-optimization related videos filtered by keywords;
  3. detailed metadata (description, stats, pubdate, cid) for selected videos.

Output: crawler/data/tony_slow_sql_videos.json
No login is required; only public endpoints are used, with polite delays.
"""

import json
import sys
import time
from pathlib import Path

import requests

UPLOADER_MID = 473901592
UPLOADER_NAME = "_不剪发的Tony老师_"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
KEYWORDS = [
    "慢查询", "慢SQL", "索引", "执行计划", "优化", "EXPLAIN", "性能",
    "分页", "COUNT", "SELECT *", "B+树", "统计信息", "优化器", "全表扫描",
    "执行顺序", "最左", "覆盖索引", "前缀索引", "字符集",
]
SKIP_KEYWORDS = ["安装", "福利", "认证", "建模工具", "入门教程", "学习路线图", "OCP"]
OUT = Path(__file__).parent / "data" / "tony_slow_sql_videos.json"


def make_session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Referer": "https://www.bilibili.com/"})
    spi = s.get("https://api.bilibili.com/x/frontend/finger/spi", timeout=20).json()["data"]
    s.cookies.set("buvid3", spi["b_3"], domain=".bilibili.com")
    s.cookies.set("b_nut", str(int(time.time())), domain=".bilibili.com")
    return s


def get_json(s: requests.Session, url: str, params: dict, retries: int = 5):
    for attempt in range(retries):
        try:
            r = s.get(url, params=params, timeout=20)
            if r.status_code == 200:
                j = r.json()
                if j.get("code") == 0:
                    return j
                print(f"  api code={j.get('code')} msg={j.get('message')} (retry {attempt + 1})")
            else:
                print(f"  http {r.status_code} (retry {attempt + 1})")
        except Exception as e:  # noqa: BLE001
            print(f"  error {e} (retry {attempt + 1})")
        time.sleep(5 + attempt * 5)
    return None


def fetch_collections(s: requests.Session) -> list:
    items = []
    for page in range(1, 5):
        j = get_json(
            s,
            "https://api.bilibili.com/x/polymer/web-space/seasons_series_list",
            {"mid": UPLOADER_MID, "page_num": page, "page_size": 20},
        )
        if not j:
            break
        data = j["data"]["items_lists"]
        for it in data.get("seasons_list", []) + data.get("series_list", []):
            meta = it["meta"]
            items.append({
                "title": meta.get("name") or meta.get("title"),
                "season_id": meta.get("season_id") or meta.get("series_id"),
                "total": meta.get("total", len(it["archives"])),
            })
        if page * 20 >= data["page"]["total"]:
            break
        time.sleep(1.5)
    return items


def fetch_archives(s: requests.Session, season_id: int, total: int) -> list:
    videos = []
    for page in range(1, 10):
        j = get_json(
            s,
            "https://api.bilibili.com/x/polymer/web-space/seasons_archives_list",
            {"mid": UPLOADER_MID, "season_id": season_id, "page_num": page,
             "page_size": 30, "sort_reverse": "false"},
        )
        if not j:
            break
        videos += [{
            "bvid": a["bvid"],
            "title": a["title"],
            "duration": a["duration"],
            "pubdate": a["pubdate"],
            "view": a.get("stat", {}).get("view", 0),
        } for a in j["data"]["archives"]]
        if len(videos) >= j["data"]["page"]["total"] or len(videos) >= total:
            break
        time.sleep(1.2)
    return videos


def is_slow_sql_related(title: str, collection: str) -> bool:
    if any(k in title for k in SKIP_KEYWORDS):
        return False
    if collection not in ("合集·MySQL性能优化", "合集·SQL编程思想"):
        return False
    return any(k in title for k in KEYWORDS)


def fetch_detail(s: requests.Session, bvid: str) -> dict:
    j = get_json(s, "https://api.bilibili.com/x/web-interface/view", {"bvid": bvid})
    if not j:
        return {}
    d = j["data"]
    return {
        "bvid": bvid,
        "title": d["title"],
        "desc": (d.get("desc") or "").strip(),
        "cid": d["cid"],
        "aid": d["aid"],
        "pubdate": d["pubdate"],
        "duration": d["duration"],
        "owner": d["owner"]["name"],
        "view": d["stat"]["view"],
        "like": d["stat"]["like"],
        "url": f"https://www.bilibili.com/video/{bvid}",
    }


def main() -> None:
    s = make_session()
    print("== fetch collections ==")
    collections = fetch_collections(s)
    result = {"uploader": {"name": UPLOADER_NAME, "mid": UPLOADER_MID,
                           "space": f"https://space.bilibili.com/{UPLOADER_MID}"},
              "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S"),
              "collections": []}
    for c in collections:
        print(f"  {c['title']} (total {c['total']})")
        vids = fetch_archives(s, c["season_id"], c["total"])
        selected = [v for v in vids if is_slow_sql_related(v["title"], c["title"])]
        for v in selected:
            v["collection"] = c["title"]
            v["season_id"] = c["season_id"]
        print(f"    -> {len(vids)} videos, {len(selected)} slow-SQL related")
        result["collections"].append({
            "title": c["title"], "season_id": c["season_id"],
            "url": f"https://space.bilibili.com/{UPLOADER_MID}/lists/{c['season_id']}",
            "video_count": len(vids), "slow_sql_videos": selected,
        })
        time.sleep(1.5)

    print("== fetch details ==")
    details = []
    for c in result["collections"]:
        for v in c["slow_sql_videos"]:
            d = fetch_detail(s, v["bvid"])
            if d:
                d["collection"] = c["title"]
                details.append(d)
                time.sleep(1.2)
    result["videos"] = details
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"SAVED {len(details)} videos -> {OUT}")


if __name__ == "__main__":
    if "--json" in sys.argv:
        print(json.dumps(json.loads(OUT.read_text(encoding="utf-8")), ensure_ascii=False)[:500])
    else:
        main()
