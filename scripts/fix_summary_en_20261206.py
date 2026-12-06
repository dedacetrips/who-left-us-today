#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修复首页数据中 summary / summaryEn 的语言错配与英文摘要缺失。

首页约定：summary = 中文摘要，summaryEn = 英文摘要（见 index.html trSummary）。
档案 archive-data/2026.js 约定：summaryCN = 中文摘要，summary = 英文摘要。
本脚本以档案为权威源，修正以下 5 条：
  - 20261205 四位新人物：summary 已是中文，补 summaryEn。
  - 20261204 卢荣景：summary 曾被误改为英文，改回中文并补 summaryEn。
同时处理 deaths.js / deaths-preview.js / deaths-rest.js 三个文件。
"""
import re
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FIX_IDS = [
    "20261205-yin-xiao-fang",
    "20261205-lee-ho-jae",
    "20261205-tian-jun",
    "20261205-janusz-magdon",
    "20261204-lu-rong-jing",
]


def dump_compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def has_cn(x):
    return bool(x and any("\u4e00" <= c <= "\u9fff" for c in str(x)))


# 档案：权威双语源
s = (ROOT / "archive-data/2026.js").read_text(encoding="utf-8")
arr = json.loads(re.search(r"window\.ARCHIVE_2026\s*=\s*(\[[\s\S]*\])\s*;?\s*$", s).group(1))
by = {x["id"]: x for x in arr}
for k in FIX_IDS:
    assert k in by, f"档案缺少 {k}"


def fix_obj(obj, label, cols):
    # deaths-rest.js 不存 cols，统一用全表列定义
    ci = {c: i for i, c in enumerate(cols)}
    n_cn = n_en = 0
    for row in obj["rows"]:
        k = row[0]
        if k not in FIX_IDS:
            continue
        r = by[k]
        cn, en = r["summaryCN"], r["summary"]
        # summary 必须为中文
        if not has_cn(row[ci["summary"]]):
            row[ci["summary"]] = cn
            n_cn += 1
        # summaryEn 必须为档案英文摘要
        if row[ci["summaryEn"]] != en:
            row[ci["summaryEn"]] = en
            n_en += 1
    print(f"{label}: summary 修正 {n_cn} 处, summaryEn 补充 {n_en} 处")
    return obj


# deaths.js
p = ROOT / "data/deaths.js"
s = p.read_text(encoding="utf-8")
m = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*$", s)
dd = json.loads(m.group(1))
COLS = dd["cols"]
dd = fix_obj(dd, "deaths.js", COLS)
p.write_text(s[: m.start(1)] + dump_compact(dd) + s[m.end(1) :], encoding="utf-8")

# deaths-preview.js（保留后续 DEATHS_META）
p = ROOT / "data/deaths-preview.js"
s = p.read_text(encoding="utf-8")
m = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*\nwindow\.DEATHS_META", s)
pv = fix_obj(json.loads(m.group(1)), "deaths-preview.js", COLS)
p.write_text(s[: m.start(1)] + dump_compact(pv) + s[m.end(1) :], encoding="utf-8")

# deaths-rest.js
p = ROOT / "data/deaths-rest.js"
s = p.read_text(encoding="utf-8")
m = re.search(r"window\.DEATHS_REST = (\{[\s\S]*\});\s*$", s)
rs = fix_obj(json.loads(m.group(1)), "deaths-rest.js", COLS)
p.write_text(s[: m.start(1)] + dump_compact(rs) + s[m.end(1) :], encoding="utf-8")

# 一致性：preview + rest == 全表
assert len(pv["rows"]) + len(rs["rows"]) == len(dd["rows"]), "分片数量不一致"
print(f"一致性 OK: preview {len(pv['rows'])} + rest {len(rs['rows'])} = {len(dd['rows'])}")
