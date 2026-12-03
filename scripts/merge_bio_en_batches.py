#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""合并并行翻译批次的 bioEn / factsEn 到档案库，并做严格质量校验。
校验项：id 齐全、factsEn 长度一致、译文无中文残留、无空值、无重复 id。
任一校验失败即中止，不写入。"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = ROOT / "archive-data" / "2026.js"
BATCH_DIR = Path("/root/.codebuddy/artifact/2f8a7d30-9c21-4f0b-1d7d-d7f7e664a000/i18n_batches")
CJK = re.compile(r"[\u4e00-\u9fff]")

def parse_batches(arg):
    if not arg:
        return list(range(1, 9))
    parts = []
    for seg in arg.split(","):
        seg = seg.strip()
        if "-" in seg:
            a, b = seg.split("-", 1)
            parts.extend(range(int(a), int(b) + 1))
        else:
            parts.append(int(seg))
    return parts

BATCHES = parse_batches(sys.argv[1] if len(sys.argv) > 1 else "")

def main():
    merged = {}
    for i in BATCHES:
        f = BATCH_DIR / ("batch_%d_en.json" % i)
        if not f.exists():
            raise SystemExit("缺少输出文件: " + str(f))
        arr = json.loads(f.read_text(encoding="utf-8"))
        if not isinstance(arr, list):
            raise SystemExit("%s 不是数组" % f)
        for item in arr:
            rid = item.get("id")
            if not rid:
                raise SystemExit("%s 有条目缺 id" % f)
            if rid in merged:
                raise SystemExit("重复 id: " + rid)
            merged[rid] = item
        print("batch_%d: %d 条" % (i, len(arr)))
    print("合并总计:", len(merged))

    raw = ARCHIVE.read_text(encoding="utf-8")
    m = re.match(r"(//[^\n]*\nwindow\.ARCHIVE_2026 = )(\[[\s\S]*?\])(\s*;\s*)$", raw)
    if not m:
        raise SystemExit("无法解析 2026.js")
    head, body, tail = m.groups()
    data = json.loads(body)
    by_id = {x["id"]: x for x in data}

    errors = []
    applied = 0
    for rid, item in merged.items():
        if rid not in by_id:
            errors.append("档案库无此 id: " + rid)
            continue
        x = by_id[rid]
        bio_en = (item.get("bioEn") or "").strip()
        facts_en = item.get("factsEn")
        if not bio_en:
            errors.append("bioEn 为空: " + rid)
        elif CJK.search(bio_en):
            errors.append("bioEn 含中文: " + rid + " -> " + bio_en[:60])
        if not isinstance(facts_en, list) or len(facts_en) != len(x.get("facts") or []):
            errors.append("factsEn 长度不符: %s 原文%d 译文%s" % (
                rid, len(x.get("facts") or []), len(facts_en) if isinstance(facts_en, list) else "非数组"))
        else:
            for j, f in enumerate(facts_en):
                if not str(f).strip():
                    errors.append("factsEn[%d] 为空: %s" % (j, rid))
                elif CJK.search(str(f)):
                    errors.append("factsEn[%d] 含中文: %s -> %s" % (j, rid, str(f)[:60]))
        if not errors or not any(rid in e for e in errors):
            x["bioEn"] = bio_en
            x["factsEn"] = facts_en
            applied += 1

    if errors:
        print("\n校验失败，共 %d 项：" % len(errors))
        for e in errors[:40]:
            print("  ", e)
        raise SystemExit("未写入档案库")

    suffix = "-".join(str(b) for b in BATCHES)
    shutil.copy2(ARCHIVE, str(ARCHIVE) + ".before-bioen-" + suffix + "-20261203")
    ARCHIVE.write_text(head + json.dumps(data, ensure_ascii=False, indent=2) + tail, encoding="utf-8")
    print("\n全部校验通过，已写入", applied, "条")

if __name__ == "__main__":
    main()
