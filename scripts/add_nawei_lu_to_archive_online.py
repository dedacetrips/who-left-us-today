#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""以线上（远程）archive-data/2026.js 为基底，补录那威、卢荣景两位，重建索引与 SRI。

线上 2026.js 为 24 字段完整版（含 bioEn/factsEn），本脚本从 data/deaths.js 提取
那威/卢荣景，补齐 summaryCN/identityCN/wikipedia 后按 24 字段写入，避免倒退线上字段。
"""
import re, json, hashlib, base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
DEATHS = ROOT / "data" / "deaths.js"
OBITS = ROOT / "data" / "obits.js"
INDEX = ROOT / "archive-data" / "archive-index.js"
SRI_JS = ROOT / "data" / "sri-manifest.js"
SRI_JSON = ROOT / "data" / "sri-manifest.json"

TARGETS = ["20261203-na-wei", "20261204-lu-rong-jing"]
SPECIAL = {
    "20261203-na-wei": dict(
        identityCN="主持人、演员、五子棋棋手",
        summaryCN="1968 年生于吉林长春，毕业于哈尔滨工业大学；主持《说吧》《那小嘴》《阳光大道》等节目，是中国连珠运动开拓者、五子棋荣誉九段。12-03 媒体公布其因心血管疾病去世，终年 58 岁。",
        wikipedia=None),
    "20261204-lu-rong-jing": dict(
        identityCN="中共安徽省委原书记、省政协原主席",
        summaryCN="从基层木工成长为省委书记，主政安徽期间推动农村改革与工业化；2026 年 12 月 4 日在合肥逝世，享年 94 岁。",
        wikipedia=None),
}
FIELDS = ["id", "date", "name", "nameOrig", "country", "age", "fields", "identity",
          "summary", "summaryCN", "bio", "facts", "obit", "portrait", "source", "region",
          "verified", "causeOfDeath", "causeCategory", "wikipedia", "identityCN", "identityEn", "bioEn", "factsEn"]


def sri(path):
    return "sha384-" + base64.b64encode(hashlib.sha384(path.read_bytes()).digest()).decode("ascii")


def main():
    # deaths.js -> 取两人
    s = DEATHS.read_text(encoding="utf-8")
    dd = json.loads(re.search(r"DEATHS_DATA\s*=\s*(\{.*\})", s, re.S).group(1))
    cols = dd["cols"]
    src = {dict(zip(cols, r))["id"]: dict(zip(cols, r)) for r in dd["rows"]}

    # 2026.js（远程版，24 字段）
    s = YEAR.read_text(encoding="utf-8")
    m = re.search(r"(window\.ARCHIVE_2026\s*=\s*)(\[.*\])(\s*;?\s*$)", s, re.S)
    rows = json.loads(m.group(2))
    have = {r["id"] for r in rows}

    added = []
    for pid in TARGETS:
        if pid in have:
            print("已存在，跳过:", pid); continue
        x = src[pid]
        sp = SPECIAL[pid]
        rec = {k: x.get(k) for k in FIELDS}
        rec["summaryCN"] = sp["summaryCN"]
        rec["identityCN"] = sp["identityCN"]
        rec["wikipedia"] = sp["wikipedia"]
        rows.append(rec); added.append(rec)
        print("新增:", rec["date"], rec["name"], "| 字段数:", len(rec))

    if not added:
        print("无需补录"); return

    rows.sort(key=lambda r: r.get("date", ""), reverse=True)
    comment = "// 2026 年逝世人物（已合并线上精选表完整字段，2026-12-05 增量更新；summary 英文化 + summaryCN 中文简介）"
    YEAR.write_text(comment + "\n" + m.group(1) + json.dumps(rows, ensure_ascii=False, indent=2) + "\n;\n", encoding="utf-8")
    print("2026.js 写入完成，记录数:", len(rows))

    # archive-index：以 2026.js 真实数据重建
    idx_s = INDEX.read_text(encoding="utf-8")
    idx = json.loads(re.search(r"ARCHIVE_INDEX\s*=\s*(\{.*\})", idx_s, re.S).group(1))
    y26 = next(e for e in idx["years"] if e["year"] == "2026")
    y26["count"] = len(rows)
    dates = [r.get("date", "") for r in rows if r.get("date")]
    y26["dateMin"] = min(dates); y26["dateMax"] = max(dates)
    if dates:
        y26["avgAge"] = round(sum(r.get("age", 0) or 0 for r in rows) / len(dates))
    fc = {}
    for r in rows:
        for f in r.get("fields", []) or []:
            fc[f] = fc.get(f, 0) + 1
    y26["fields"] = fc
    idx["total"] = sum(e["count"] for e in idx["years"])
    INDEX.write_text("window.ARCHIVE_INDEX = " + json.dumps(idx, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"索引: count={y26['count']}, dateMax={y26['dateMax']}, total={idx['total']}")

    # SRI
    h = sri(YEAR)
    rel = "archive-data/2026.js"
    js = SRI_JS.read_text(encoding="utf-8")
    SRI_JS.write_text(re.sub(r'("archive-data/2026\.js":\s*)"[^"]+"', lambda mm: mm.group(1) + json.dumps(h), js), encoding="utf-8")
    jd = json.loads(SRI_JSON.read_text(encoding="utf-8"))
    jd[rel] = h
    SRI_JSON.write_text(json.dumps(jd, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("SRI:", h)


if __name__ == "__main__":
    main()
