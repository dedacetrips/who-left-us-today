#!/usr/bin/env python3
"""生成数据文件的 SRI 完整性清单（SHA-384）。

产出：
  data/sri-manifest.js   —— 前端可同步读取：window.SRI_MANIFEST = {"路径": "sha384-...", ...}
  data/sri-manifest.json —— 供审阅/比对

设计要点：
  - 只对「页面实际会加载」的数据文件计算哈希，排除所有 before-/backup 快照。
  - 前端动态加载脚本时从 manifest 取哈希写入 integrity 属性（浏览器原生校验）。
  - 数据文件更新后必须重跑本脚本：任何修改数据的脚本末尾都应调用 refresh_sri()。
  - 前端校验失败会去掉 integrity 重试一次，避免哈希过期导致数据无法加载（白屏）。

用法：python3 scripts/build_sri.py
"""
import base64
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 页面实际加载的数据文件（相对站点根目录，用正斜杠，与前端 s.src 一致）
TARGETS = []

# 主站数据
for name in ("deaths-preview.js", "deaths-rest.js", "obits.js"):
    p = os.path.join(ROOT, "data", name)
    if os.path.isfile(p):
        TARGETS.append("data/" + name)

# source-links 分片 s0..s15
sdir = os.path.join(ROOT, "data", "source-links")
if os.path.isdir(sdir):
    for fn in os.listdir(sdir):
        if re.fullmatch(r"s\d+\.js", fn):
            TARGETS.append("data/source-links/" + fn)

# obits-shards 分片 s0..s15（讣告按需加载）
sdir = os.path.join(ROOT, "data", "obits-shards")
if os.path.isdir(sdir):
    for fn in os.listdir(sdir):
        if re.fullmatch(r"s\d+\.js", fn):
            TARGETS.append("data/obits-shards/" + fn)

# 归档索引与 i18n
for name in ("archive-index.js", "i18n.js"):
    p = os.path.join(ROOT, "archive-data", name)
    if os.path.isfile(p):
        TARGETS.append("archive-data/" + name)

# 年度分片 YYYY.js（严格四位数字，排除 before/backup/tda-enriched 等）
for fn in os.listdir(os.path.join(ROOT, "archive-data")):
    if re.fullmatch(r"\d{4}\.js", fn):
        TARGETS.append("archive-data/" + fn)

TARGETS = sorted(set(TARGETS))


def sha384_b64(path):
    h = hashlib.sha384()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "sha384-" + base64.b64encode(h.digest()).decode("ascii")


def build():
    manifest = {}
    for rel in TARGETS:
        abs_path = os.path.join(ROOT, rel.replace("/", os.sep))
        if not os.path.isfile(abs_path):
            print("跳过（不存在）:", rel)
            continue
        manifest[rel] = sha384_b64(abs_path)

    js = ("/* 由 scripts/build_sri.py 自动生成，请勿手工编辑。\n"
          "   数据文件更新后必须重跑该脚本，否则前端 SRI 校验会失败并触发降级重试。 */\n"
          "window.SRI_MANIFEST = " + json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=0) + ";\n")
    js_path = os.path.join(ROOT, "data", "sri-manifest.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write(js)

    json_path = os.path.join(ROOT, "data", "sri-manifest.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, sort_keys=True, indent=2)

    total_size = sum(os.path.getsize(os.path.join(ROOT, r.replace("/", os.sep))) for r in manifest)
    print(f"已生成 SRI 清单：{len(manifest)} 个文件，{total_size/1024/1024:.1f} MB")
    print("  →", js_path)
    print("  →", json_path)
    return manifest


if __name__ == "__main__":
    build()
