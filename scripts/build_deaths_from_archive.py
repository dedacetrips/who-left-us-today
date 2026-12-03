#!/usr/bin/env python3
"""从档案库 archive-data/2026.js 生成首页精选表 data/deaths.js。

目的：首页与档案页共用同一份 2026 人物主数据，消除双写与数据脱节。

字段映射（档案记录 → 列式 deaths.js 的 cols）：
- 同名字段直接取：id, date, name, nameOrig, country, age, fields, bio, facts,
  obit, portrait, source, region, verified, causeOfDeath, causeCategory, wikipedia
- identity（首页卡片/详情身份行）：优先 identityCN（中文），否则 identity
- summary（首页卡片简介行）：取 summaryCN。旧首页把身份短语（=identityCN）塞在简介行，
  新规则已将其归位到身份行，避免身份/简介重复；真正的一句话简介（summaryCN）全部保留。
- identityEn / summaryEn（英文模式）：从档案库同名英文/原文摘要字段透传，
  供首页中英切换复用；缺失时前端按国别与领域回退。

验证：旧首页 5416 条中文简介 = 5036 条身份短语（已归位身份行）+ 380 条 summaryCN（保留），
内容零丢失。

生成后需手工跑 split_deaths.py 切分（会自动刷新 SRI）。

用法：python3 scripts/build_deaths_from_archive.py
"""
import json
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "archive-data" / "2026.js"
DST = ROOT / "data" / "deaths.js"

COLS = [
    "id", "date", "name", "nameOrig", "country", "age", "fields",
    "identity", "summary", "bio", "facts", "obit", "portrait", "source",
    "region", "verified", "causeOfDeath", "causeCategory", "wikipedia",
    "identityEn", "summaryEn", "bioEn", "factsEn",
]


def load_archive():
    s = SRC.read_text(encoding="utf-8")
    arr = json.loads(s[s.find("["):s.rfind("]") + 1])
    return arr


def main():
    arr = load_archive()
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    shutil.copy2(DST, DST.parent / f"deaths.before-from-archive-{stamp}.js")

    rows = []
    for x in arr:
        # 身份行：中文优先
        identity = x.get("identityCN") or x.get("identity") or ""
        # 简介行：仅取真正的一句话简介 summaryCN（身份短语已归位身份行，不重复展示）
        summary = x.get("summaryCN") or ""

        # 其余字段直接透传档案原值（含 None），保证数据保真、逐字段严格一致
        row = [
            x.get("id"), x.get("date"), x.get("name"), x.get("nameOrig"),
            x.get("country"), x.get("age"), x.get("fields"),
            identity, summary, x.get("bio"), x.get("facts"),
            x.get("obit"), x.get("portrait"), x.get("source"),
            x.get("region"), x.get("verified"),
            x.get("causeOfDeath"), x.get("causeCategory"), x.get("wikipedia"),
            x.get("identityEn"), x.get("summary"),
            x.get("bioEn"), x.get("factsEn"),
        ]
        assert len(row) == len(COLS)
        rows.append(row)

    header = ("// 人物数据：由档案库 archive-data/2026.js 生成（与档案页同源，保证一致）。\n"
              "// 生成脚本：scripts/build_deaths_from_archive.py；修改请改档案库后重新生成。\n"
              "// 列式压缩（cols 键名 + rows 行数组）。\n")
    DST.write_text(
        header + "window.DEATHS_DATA = " +
        json.dumps({"cols": COLS, "rows": rows}, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )

    # 自检
    d, _ = json.JSONDecoder().raw_decode(DST.read_text(encoding="utf-8").split("window.DEATHS_DATA = ", 1)[1])
    assert d["cols"] == COLS and len(d["rows"]) == len(arr), "生成结果不一致"
    zh_identity = sum(1 for r in rows if any("\u4e00" <= c <= "\u9fff" for c in (r[7] or "")))
    zh_summary = sum(1 for r in rows if any("\u4e00" <= c <= "\u9fff" for c in (r[8] or "")))
    nonempty_bio = sum(1 for r in rows if r[9])
    print(f"生成 {len(rows)} 条，来自 archive-data/2026.js")
    print(f"中文身份行 {zh_identity}，中文简介行 {zh_summary}，有生平 {nonempty_bio}")
    print(f"备份 deaths.before-from-archive-{stamp}.js")
    print("下一步：python3 scripts/split_deaths.py（会自动刷新 SRI）")


if __name__ == "__main__":
    main()
