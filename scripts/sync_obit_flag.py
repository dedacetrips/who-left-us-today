#!/usr/bin/env python3
"""将档案库 archive-data/20XX.js 的 obit 布尔标记与讣告库 data/obits.js 对齐。

背景：obit=true 控制首页/档案页是否显示「阅读讣告」按钮。此前补录的大量讣告
只写入了 obits.js，未回写档案记录的 obit 标记，导致按钮不显示。

规则：id 在讣告库中且讣告正文非空 → 档案 obit=true；不反向清除（保留原有标记）。
"""
import json
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OBITS = ROOT / "data" / "obits.js"
ARCH = ROOT / "archive-data"

o = OBITS.read_text(encoding="utf-8")
OB, _ = json.JSONDecoder().raw_decode(o[o.find("{"):])
with_text = {k for k, v in OB.items() if (v.get("textCN") or v.get("textEn"))}

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
total = 0
for path in sorted(ARCH.glob("20*.js")):
    if "before" in path.name or "tda" in path.name or "enriched" in path.name:
        continue
    s = path.read_text(encoding="utf-8")
    if "window.ARCHIVE_" not in s:
        continue
    arr = json.loads(s[s.find("["):s.rfind("]") + 1])
    changed = 0
    for r in arr:
        if r.get("id") in with_text and r.get("obit") is not True:
            r["obit"] = True
            changed += 1
    if changed:
        shutil.copy2(path, path.parent / f"{path.stem}.before-obitflag-{stamp}.js")
        header = s[:s.find("[")].split("\n")[0] + "\n"
        var = "window.ARCHIVE_" + path.stem
        path.write_text(
            header + var + " = " + json.dumps(arr, ensure_ascii=False, indent=2) + "\n ;\n",
            encoding="utf-8",
        )
        print(f"{path.name}: 标记 {changed} 条")
        total += changed
print(f"共标记 {total} 条")
