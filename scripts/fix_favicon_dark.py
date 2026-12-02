# -*- coding: utf-8 -*-
"""把三页 favicon 从白色墓碑线条改为：白色圆角背景 + 黑色墓碑线条，
保证在浅色/白色浏览器标签栏下清晰可见，深色标签栏下同样可见。幂等。"""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 取当前墓碑 path（从任一页的 favicon 解码），只替换 fill 与背景
def current_path():
    s = (ROOT / "index.html").read_text(encoding="utf-8")
    m = re.search(r'href="data:image/svg\+xml;base64,([^"]+)"', s)
    svg = base64.b64decode(m.group(1)).decode("utf-8")
    pm = re.search(r'<path d="([^"]+)" fill="#fff"/>', svg)
    assert pm, "未找到墓碑 path"
    return pm.group(1)

path_d = current_path()
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
    '<rect width="100" height="100" rx="18" fill="#fff"/>'
    f'<path d="{path_d}" fill="#000"/>'
    '</svg>'
)
b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
href = f"data:image/svg+xml;base64,{b64}"

for name in ["index.html", "archive.html", "services.html"]:
    p = ROOT / name
    s = p.read_text(encoding="utf-8")
    s2, n = re.subn(r'(<link rel="icon" href=")[^"]*(">)', lambda m: m.group(1) + href + m.group(2), s, count=1)
    assert n == 1, f"{name} favicon 替换失败"
    p.write_text(s2, encoding="utf-8")
    print(f"{name}: favicon 已更新（白底黑线墓碑）")

print("完成，新 favicon SVG:", svg[:80], "...")
