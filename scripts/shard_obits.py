#!/usr/bin/env python3
"""把 data/obits.js 按 id 哈希切成 16 个分片，供前端按需加载。

背景：obits.js 有 1.7MB / 816 条，打开任意讣告都需全量下载，慢网络下易超时。
分片后按 id 取模定位到单片（约 108KB），只加载该片即可秒开。

设计：
- 哈希函数用 FNV-1a 32 位，前端 JS 同款实现，保证 id → 片号一致（与 source-links 一致）
- 分片格式：window.OBITS_DATA = window.OBITS_DATA || {};
            window.OBITS_DATA[id] = {...};  （逐条赋值，避免大对象字面量）
- 原 data/obits.js 保留为主数据源（前端仅作为分片失败时的兜底）
- 校验：所有 key 恰好落在一片，拼合后与原文件逐键一致
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SRC = DATA / "obits.js"
OUTDIR = DATA / "obits-shards"
SHARDS = 16


def fnv1a(s: str, mod: int) -> int:
    h = 0x811c9dc5
    for ch in s.encode("utf-8"):
        h ^= ch
        h = (h * 0x01000193) & 0xffffffff
    return h % mod


def jdump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def main():
    s = SRC.read_text(encoding="utf-8")
    obits = json.loads(s[s.index("{"):s.rindex("}") + 1])
    OUTDIR.mkdir(exist_ok=True)

    buckets = [[] for _ in range(SHARDS)]
    for k in sorted(obits):
        buckets[fnv1a(k, SHARDS)].append(k)

    total_bytes = 0
    for i, keys in enumerate(buckets):
        lines = ["window.OBITS_DATA = window.OBITS_DATA || {};"]
        for k in keys:
            lines.append(f"window.OBITS_DATA[{jdump(k)}] = {jdump(obits[k])};")
        out = "\n".join(lines) + "\n"
        (OUTDIR / f"s{i}.js").write_text(out, encoding="utf-8")
        total_bytes += len(out.encode("utf-8"))

    # 校验：逐键比对
    got = {}
    for i in range(SHARDS):
        txt = (OUTDIR / f"s{i}.js").read_text(encoding="utf-8")
        for m in re.finditer(r'window\.OBITS_DATA\[("(?:[^"\\]|\\.)*")\] = (.+);', txt):
            k = json.loads(m.group(1))
            v = json.loads(m.group(2))
            assert fnv1a(k, SHARDS) == i, f"{k} 落错分片"
            got[k] = v
    assert got == obits, "拼合后与原文件不一致"
    assert sum(len(b) for b in buckets) == len(obits), "条数不守恒"

    print(f"原文件: {len(s.encode('utf-8')):,} 字节 / {len(obits)} 条")
    print(f"分片数: {SHARDS} | 分片总字节: {total_bytes:,}")
    print(f"各片条数: {[len(b) for b in buckets]}")
    print(f"单片最大: {max((OUTDIR/f's{i}.js').stat().st_size for i in range(SHARDS)):,} 字节")
    print("校验通过：条数守恒 / 落片正确 / 拼合后与原文件逐键一致")


if __name__ == "__main__":
    main()
