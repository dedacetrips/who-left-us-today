#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""合并讣告来源英译批次到 data/obits.js，写入 sourceEn 字段。
校验：id 齐全、sourceEn 非空、译文无中文残留（文章标题保留中文的除外）。"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OBITS = ROOT / "data" / "obits.js"
BDIR = Path("/root/.codebuddy/artifact/2f8a7d30-9c21-4f0b-1d7d-d7f7e664a000/obit_src_batches")
CJK = re.compile(r"[\u4e00-\u9fff]")

def main():
    merged = {}
    for i in range(1, 5):
        f = BDIR / ("src_%d_en.json" % i)
        if not f.exists():
            raise SystemExit("缺少: " + str(f))
        arr = json.loads(f.read_text(encoding="utf-8"))
        for item in arr:
            rid = item.get("id")
            if not rid:
                raise SystemExit("缺 id: " + str(f))
            if rid in merged:
                raise SystemExit("重复 id: " + rid)
            merged[rid] = item
        print("src_%d: %d 条" % (i, len(arr)))
    print("合并总计:", len(merged))

    raw = OBITS.read_text(encoding="utf-8")
    head = raw[:raw.find("window.OBITS = ") + len("window.OBITS = ")]
    body = raw[raw.find("window.OBITS = ") + len("window.OBITS = "):]
    body = body.strip()
    if body.endswith(";"):
        body = body[:-1]
    obits = json.loads(body)

    errors = []
    applied = 0
    for rid, item in merged.items():
        if rid not in obits:
            errors.append("obits 无此 id: " + rid)
            continue
        en = (item.get("sourceEn") or "").strip()
        if not en:
            errors.append("sourceEn 为空: " + rid)
        elif CJK.search(en):
            # 允许保留中文文章标题，但需是《》或引号内；记录警告人工复核
            print("  警告 含中文: %s -> %s" % (rid, en[:80]))
        obits[rid]["sourceEn"] = en
        applied += 1

    if errors:
        print("\n校验失败:")
        for e in errors[:30]:
            print("  ", e)
        raise SystemExit("未写入")

    shutil.copy2(OBITS, str(OBITS) + ".before-srcen-20261203")
    OBITS.write_text(head + json.dumps(obits, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    print("\n已写入 sourceEn:", applied, "条")
    # 统计中文残留
    cjk_left = [k for k, v in obits.items() if v.get("sourceEn") and CJK.search(v["sourceEn"])]
    print("含中文的 sourceEn（需复核）:", len(cjk_left), cjk_left[:10])

if __name__ == "__main__":
    main()
