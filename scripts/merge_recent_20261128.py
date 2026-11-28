#!/usr/bin/env python3
"""增量抓取 dead-people.com 近几日新增逝世人物，并入 archive-data/2026.js。

用法：
    python3 scripts/merge_recent_20261128.py           # 只抓取+去重，输出待审清单
    python3 scripts/merge_recent_20261128.py --apply   # 备份后并入 2026.js

数据源：https://www.dead-people.com/wp-json/wp/v2/posts（after 2026-11-23，
覆盖 11-23~11-27 死亡人物的迟到发布文章）。
解析逻辑复用 fetch_recent_deaths.parse（19 字段与归档记录一致）。
去重：id + 姓名/日期 双重；同人同日多 slug 取 id 最小者，其余列入 suspect。
"""
import argparse, json, shutil, sys, time, urllib.request, urllib.parse
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from fetch_recent_deaths import parse  # noqa: E402

ARC = ROOT / "archive-data"
YEAR_FILE = ARC / "2026.js"
OUT = ARC / "recent-deaths-20261128.json"
SINCE = "2026-11-23"

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/122 Safari/537.36",
      "Accept": "application/json"}
KEYS = ["id", "date", "name", "nameOrig", "country", "age", "fields", "identity",
        "summary", "bio", "facts", "obit", "portrait", "source", "region",
        "verified", "causeOfDeath", "causeCategory", "wikipedia"]

# 本轮国别缺失条目的正文人工核验修正（来源：dead-people.com 原文首段）
COUNTRY_FIX = {
    "20261127-jackie-plenderleith": "英国",     # Scottish footballer
    "20261127-lee-klein": "美国",               # Nebraska state legislator
    "20261127-p-j-gallagher-comedian": "爱尔兰",  # Irish comedian
    "20261126-matia-banu-shuku": "孟加拉国",     # Bangladeshi screenwriter
    "20261125-donie-nealon": "爱尔兰",          # Irish hurler (Tipperary)
    "20261125-riad-seif": "叙利亚",             # Syrian dissident
    "20261125-ingvar-jonsson": "冰岛",          # Icelandic footballer
    "20261125-abraami-garmelia": "格鲁吉亚",     # Georgian Orthodox hierarch
}


def fetch_posts(since):
    q = {"after": f"{since}T00:00:00", "per_page": 100, "page": 1,
         "_fields": "id,date,slug,link,title,excerpt,content",
         "orderby": "date", "order": "asc"}
    posts, page = [], 1
    while True:
        url = "https://www.dead-people.com/wp-json/wp/v2/posts?" + urllib.parse.urlencode(q)
        for i in range(4):
            try:
                req = urllib.request.Request(url, headers=UA)
                with urllib.request.urlopen(req, timeout=40) as r:
                    data = json.load(r)
                    pages = int(r.headers.get("X-WP-TotalPages", "1"))
                break
            except Exception as e:
                if i == 3:
                    raise
                sys.stderr.write(f"retry {i+1} page={page}: {type(e).__name__} {e}\n")
                time.sleep(2 * (i + 1))
        posts.extend(data)
        print(f"  page {page}/{pages}: +{len(data)}")
        if page >= pages:
            break
        page += 1
        q["page"] = page
    return posts


def load_year():
    t = YEAR_FILE.read_text(encoding="utf-8")
    return json.loads(t[t.find("["):t.rfind("]") + 1])


def save_year(rows):
    header = "// 2026 年逝世人物（已合并线上精选表完整字段，2026-11-28 增量更新）\n"
    YEAR_FILE.write_text(
        header + "window.ARCHIVE_2026 = " +
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n ;\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    print(f"抓取 {SINCE} 之后的文章...")
    posts = fetch_posts(SINCE)
    print(f"共 {len(posts)} 篇")

    items = [parse(p) for p in posts]
    rows = load_year()
    existing_ids = {r.get("id") for r in rows}
    existing_pair = {(str(r.get("name", "")).lower(), r.get("date")) for r in rows}

    fresh, dup, suspect = [], [], []
    for x in items:
        if x["id"] in existing_ids or (x["name"].lower(), x["date"]) in existing_pair:
            dup.append(x); continue
        same = [y for y in items if y is not x
                and y["name"].lower() == x["name"].lower() and y["date"] == x["date"]]
        if same and x is min([x] + same, key=lambda z: z["id"]):
            suspect.append(x); continue
        fresh.append(x)

    fresh.sort(key=lambda x: x["date"], reverse=True)
    json.dump({"since": SINCE, "fetched": len(items), "fresh": fresh,
               "duplicate": dup, "suspect": suspect},
              open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    print(f"抓取 {len(items)} | 已存在 {len(dup)} | 同人重复 {len(suspect)} | 新增 {len(fresh)}")
    for x in fresh:
        print(f"  {x['date']} {x['name'][:30]:30} {str(x['age']):>3} {x['country'] or '(国别缺)':8} {','.join(x['fields'])}")
    print(f"待审清单: {OUT.relative_to(ROOT)}")

    if not args.apply:
        print("[DRY-RUN] 未写入")
        return
    if not fresh:
        print("没有需要新增的记录")
        return

    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    shutil.copy2(YEAR_FILE, ARC / f"2026.before-recent-{stamp}.js")
    for x in fresh:
        x["country"] = COUNTRY_FIX.get(x["id"], x["country"])
        row = {k: x.get(k) for k in KEYS}
        rows.append(row)
    rows.sort(key=lambda r: r.get("date", ""), reverse=True)
    save_year(rows)
    print(f"已并入 {len(fresh)} 条，备份: 2026.before-recent-{stamp}.js")


if __name__ == "__main__":
    main()
