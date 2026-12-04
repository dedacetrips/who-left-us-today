#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 deaths.js / obits.js 里已有的近日人物，同步到档案页数据源 archive-data/2026.js。

背景：每日 merge 脚本（merge_daily_*.py）已把新逝者写入 data/deaths.js 与 data/obits.js，
但 archive-data/2026.js（档案页数据源）漏同步，导致档案页看不到最近几天的人。
本脚本从 deaths.js 提取记录、从各 merge 脚本补齐 2026.js 专属字段（identityCN/
summaryCN/wikipedia/verified），按日期倒序插入，并重建 archive-index 统计与 SRI hash。

用法：python3 scripts/sync_recent_to_archive.py
"""
import re, json, hashlib, base64, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
DEATHS = ROOT / "data" / "deaths.js"
OBITS = ROOT / "data" / "obits.js"
INDEX = ROOT / "archive-data" / "archive-index.js"
SRI_JS = ROOT / "data" / "sri-manifest.js"
SRI_JSON = ROOT / "data" / "sri-manifest.json"

# 需要从 deaths.js 同步到 2026.js 的人物 id（档案页缺失的）
TARGETS = [
    "20261203-ruan-ding-dong",
    "20261203-na-wei",
    "20261202-zhu-wei-jiu",
    "20261202-jiro-tsunoda",
    "20261202-indrajit-sharma",
    "20261202-dong-abay",
    "20261201-liu-zhen-yuan",
]

# 2026.js 完整字段（含专属字段）
FIELDS = ["id", "date", "name", "nameOrig", "country", "age", "fields", "identity",
          "summary", "summaryCN", "bio", "facts", "obit", "portrait", "source", "region",
          "verified", "causeOfDeath", "causeCategory", "wikipedia", "identityCN", "identityEn"]

# merge 脚本里定义的专属字段（identityCN/summaryCN/wikipedia/verified）
SPECIAL = {
    "20261203-ruan-ding-dong": dict(identityCN="南京大屠杀幸存者、军医", summaryCN="祖父阮家田 2013 年被确认为南京大屠杀遇难者、名字镌刻于纪念馆名单墙；他长大后成为军医并立三等功，生前说“有幸存者在，侵略历史想赖是赖不掉的”。", wikipedia=None),
    "20261203-na-wei": dict(identityCN="主持人、演员、五子棋棋手", summaryCN="1968 年生于吉林长春，毕业于哈尔滨工业大学；主持《说吧》《那小嘴》《阳光大道》等节目，是中国连珠运动开拓者、五子棋荣誉九段。12-03 媒体公布其因心血管疾病去世，终年 58 岁。", wikipedia=None),
    "20261202-zhu-wei-jiu": dict(identityCN="中国法学家、中国政法大学教授", summaryCN="中国政法大学行政法学科奠基者之一，曾任比较法研究所所长、《比较法研究》主编，2026 年 12 月 2 日在北京逝世。", wikipedia=None),
    "20261202-jiro-tsunoda": dict(identityCN="日本漫画家、《恐怖新闻》作者", summaryCN="1955 年出道，曾与手冢治虫、赤冢不二夫同为常盘庄年轻漫画家群体成员；1982 年出版超自然现象专著。", wikipedia=None),
    "20261202-indrajit-sharma": dict(identityCN="印度电影配乐作曲家、音乐制作人", summaryCN="兼具作曲、键盘演奏、编曲与指挥身份，曾凭《Bhaag Milkha Bhaag》获全球印度音乐学院奖最佳配乐。", wikipedia=None),
    "20261202-dong-abay": dict(identityCN="菲律宾创作歌手、Yano 乐队主唱", summaryCN="原名 Westdon Martin Abay，1971 年生于马尼拉；乐队之外投身环保与社会运动，2026 年 12 月 2 日家属确认去世。", wikipedia=None),
    "20261201-liu-zhen-yuan": dict(identityCN="上海市原副市长、冶金材料专家", summaryCN="从特种冶金研究走上地方领导岗位，长期在上海科技与政府系统任职，《解放日报》12 月 3 日发布其逝世消息。", wikipedia=None),
}


def sri_b64(path):
    algo, digest = "sha384", hashlib.sha384(path.read_bytes()).digest()
    return f"{algo}-{base64.b64encode(digest).decode('ascii')}"


def main():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")

    # 读 deaths.js（列式）
    s = DEATHS.read_text(encoding="utf-8")
    dd = json.loads(re.search(r"window\.DEATHS_DATA\s*=\s*(\{.*\})", s, re.S).group(1))
    cols = dd["cols"]
    by_id = {dict(zip(cols, row))["id"]: dict(zip(cols, row)) for row in dd["rows"]}

    # 读 2026.js
    s = YEAR.read_text(encoding="utf-8")
    m = re.search(r"(window\.ARCHIVE_2026\s*=\s*)(\[.*\])(\s*;?\s*$)", s, re.S)
    head, rows = m.group(1), json.loads(m.group(2))
    existing = {r["id"] for r in rows}

    added = []
    for pid in TARGETS:
        if pid in existing:
            print("已存在，跳过:", pid); continue
        src = by_id.get(pid)
        if not src:
            print("!! deaths.js 未找到:", pid); continue
        sp = SPECIAL.get(pid, {})
        rec = {k: src.get(k) for k in FIELDS}
        rec["summaryCN"] = sp.get("summaryCN") or src.get("summary")
        rec["identityCN"] = sp.get("identityCN") or src.get("identity")
        rec["wikipedia"] = sp.get("wikipedia")
        rec["verified"] = "manual"
        # deaths.js 的 identityEn 可复用
        rec["identityEn"] = src.get("identityEn") or rec["identityCN"]
        rows.append(rec); added.append(rec)
        print("新增:", rec["date"], rec["name"], f"({pid})")

    if added:
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-sync-{stamp}.js")
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        # 保持原文件头注释
        comment = s[:s.find("window.ARCHIVE_2026")].strip()
        YEAR.write_text(comment + "\n" + head + json.dumps(rows, ensure_ascii=False, indent=2) + "\n;\n", encoding="utf-8")

    # 更新 archive-index.js 里 2026 的 count / dateMax / 各字段统计
    idx_s = INDEX.read_text(encoding="utf-8")
    idx = json.loads(re.search(r"window\.ARCHIVE_INDEX\s*=\s*(\{.*\})", idx_s, re.S).group(1))
    y26 = next((e for e in idx["years"] if e["year"] == "2026"), None)
    if y26:
        y26["count"] = len(rows)
        dates = [r.get("date", "") for r in rows if r.get("date")]
        y26["dateMax"] = max(dates)
        # 重算字段计数
        fc = {}
        for r in rows:
            for f in r.get("fields", []) or []:
                fc[f] = fc.get(f, 0) + 1
        y26["fields"] = fc
        idx["total"] = sum(e["count"] for e in idx["years"])
        shutil.copy2(INDEX, INDEX.parent / f"archive-index.before-sync-{stamp}.js")
        INDEX.write_text("window.ARCHIVE_INDEX = " + json.dumps(idx, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
        print(f"索引更新: 2026 count={y26['count']}, dateMax={y26['dateMax']}, total={idx['total']}")

    # 重算 2026.js 的 SRI（两个 manifest）
    h = sri_b64(YEAR)
    rel = "archive-data/2026.js"
    js = SRI_JS.read_text(encoding="utf-8")
    js2 = re.sub(r'("archive-data/2026\.js":\s*)"[^"]+"', lambda mm: mm.group(1) + json.dumps(h), js)
    if js2 != js:
        SRI_JS.write_text(js2, encoding="utf-8")
    jd = json.loads(SRI_JSON.read_text(encoding="utf-8"))
    jd[rel] = h
    SRI_JSON.write_text(json.dumps(jd, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("SRI 更新:", h)

    print(f"\n完成：档案页新增 {len(added)} 人；备份戳 {stamp}")


if __name__ == "__main__":
    main()
