# -*- coding: utf-8 -*-
"""把 assets/portraits/*.webp 打包成 base64 dataURI，供详情页离线 Canvas 下载卡片使用。

用法：python3 scripts/build_portraits_b64.py
输出：archive-data/portraits-b64.js  ->  window.PORTRAITS_B64 = { "文件名.webp": "data:image/webp;base64,..." }
"""
import base64, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "portraits"
OUT = ROOT / "archive-data" / "portraits-b64.js"

files = sorted([p for p in SRC.iterdir() if p.suffix.lower() in (".webp", ".png", ".jpg", ".jpeg")])
data = {}
for f in files:
    mime = "image/webp" if f.suffix.lower() == ".webp" else ("image/png" if f.suffix.lower() == ".png" else "image/jpeg")
    b64 = base64.b64encode(f.read_bytes()).decode("ascii")
    data[f.name] = f"data:{mime};base64,{b64}"

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("// 头像 base64 数据（由 scripts/build_portraits_b64.py 生成，离线下载卡片用）\n"
               "window.PORTRAITS_B64 = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n",
               encoding="utf-8")
print(f"已打包 {len(data)} 张头像 -> {OUT.relative_to(ROOT)} ({OUT.stat().st_size/1024/1024:.2f} MB)")
