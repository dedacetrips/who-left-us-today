# -*- coding: utf-8 -*-
"""统一三页顶栏：logo 用档案页简化墓碑 SVG + 文字「今天谁离开了我们」；
菜单统一为 今日(index.html) / 历史(archive.html) / 知识(services.html)，当前页高亮。
档案页保留多语言切换并同步英文文案。运行一次即可，幂等。"""
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAMP = datetime.now().strftime("%Y%m%d-%H%M%S")

# 档案页的简化墓碑 logo（与 archive.html 顶栏一致）
LOGO_SVG = ('<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" '
            'aria-hidden="true"><path d="M50 60 L30 92 Q50 98 70 92 Z" fill="#fff"/></svg>')
# 档案页 favicon（墓碑，data URI）——从 archive.html 现成提取，保证三页完全一致
def _archive_favicon():
    s = (ROOT / "archive.html").read_text(encoding="utf-8")
    m = re.search(r'<link rel="icon" href="([^"]*)">', s)
    assert m, "archive.html 未找到 favicon"
    return m.group(1)

FAVICON = _archive_favicon()

BRAND = ('<div class="brand">\n'
         f'    <div class="brand-mark">{LOGO_SVG}</div>\n'
         '    <div class="brand-name" id="brandName">今天谁离开了我们</div>\n'
         '  </div>')

def nav(current):
    """current in {today, history, knowledge}。返回带 id 与新文案的导航。"""
    items = [
        ("today", "index.html", "navToday", "今日"),
        ("history", "archive.html", "navHistory", "历史"),
        ("knowledge", "services.html", "navKnowledge", "知识"),
    ]
    out = []
    for key, href, _id, label in items:
        cls = ' class="on"' if key == current else ""
        out.append(f'<a href="{href}" id="{_id}"{cls}>{label}</a>')
    return '  <nav class="topnav" aria-label="站点导航">\n    ' + '\n    '.join(out) + '\n  </nav>'

def backup(p):
    b = p.with_name(p.name + ".before-nav-" + STAMP)
    b.write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
    return b

def replace_header(html, current, keep_lang):
    # 匹配整个 <header class="topbar"> ... </header>
    m = re.search(r'<header class="topbar">.*?</header>', html, re.S)
    assert m, "未找到 topbar header"
    parts = ['<header class="topbar">', BRAND, '  <div class="topbar-spacer"></div>', nav(current)]
    if keep_lang:
        parts.append('  <div class="lang-switch" id="langSwitch" role="group" aria-label="Language / 语言">\n'
                     '    <button type="button" data-lang="zh" class="on">中文</button>\n'
                     '    <button type="button" data-lang="en">EN</button>\n'
                     '  </div>')
    parts.append('</header>')
    new = '\n'.join(parts)
    return html[:m.start()] + new + html[m.end():]

def process(name, current, keep_lang, update_css=False):
    p = ROOT / name
    s = p.read_text(encoding="utf-8")
    backup(p)
    s = replace_header(s, current, keep_lang)
    # favicon 统一为档案页墓碑
    s = re.sub(r'<link rel="icon" href="[^"]*">', f'<link rel="icon" href="{FAVICON}">', s, count=1)
    # 档案页多语言文案同步
    if name == "archive.html":
        s = s.replace('$("#navToday") && ($("#navToday").textContent = LANG==="en" ? "Today" : "今天");',
                      '$("#navToday") && ($("#navToday").textContent = LANG==="en" ? "Today" : "今日");')
        s = s.replace('$("#navServices") && ($("#navServices").textContent = LANG==="en" ? "Life Services" : "生命服务图谱");',
                      '$("#navHistory") && ($("#navHistory").textContent = LANG==="en" ? "History" : "历史");\n'
                      '  $("#navKnowledge") && ($("#navKnowledge").textContent = LANG==="en" ? "Knowledge" : "知识");')
    # 服务页顶栏 CSS 统一为档案页浅色系结构（深色变量本身一致，统一尺寸/间距/导航样式）
    if update_css:
        old_css = re.search(r'\.topbar\{[^}]*\}\n\.brand\{[^}]*\}\n\.brand-mark\{[^}]*\}\n\.brand-name\{[^}]*\}\n', s)
        assert old_css, "未找到 services 顶栏 CSS"
        new_css = ('.topbar{\n'
                   '  position:sticky;top:0;z-index:40;\n'
                   '  display:flex;align-items:center;gap:12px;\n'
                   '  padding:12px 18px;\n'
                   '  background:var(--paper);\n'
                   '  background:color-mix(in srgb,var(--paper) 86%,transparent);\n'
                   '  backdrop-filter:blur(14px) saturate(1.1);\n'
                   '  -webkit-backdrop-filter:blur(14px) saturate(1.1);\n'
                   '  border-bottom:1px solid var(--line);\n'
                   '}\n'
                   '.brand{display:flex;align-items:center;gap:9px;min-width:0}\n'
                   '.brand-mark{\n'
                   '  width:44px;height:44px;flex:0 0 44px;border:1px solid var(--ink);\n'
                   '  display:grid;place-items:center;padding:5px;box-sizing:border-box;\n'
                   '}\n'
                   '.brand-mark svg{width:100%;height:100%;display:block}\n'
                   '.brand-name{\n'
                   '  font-family:var(--serif);font-size:15px;letter-spacing:.06em;\n'
                   '  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;\n'
                   '}\n'
                   '.topbar-spacer{flex:1}\n'
                   '.topnav{display:flex;align-items:center;gap:16px}\n'
                   '.topnav a{color:var(--ink-2);font-size:12px;letter-spacing:.04em;text-decoration:none;border-bottom:1px solid transparent;transition:.2s;white-space:nowrap;padding:3px 0}\n'
                   '.topnav a:hover,.topnav a.on{color:var(--ink);border-bottom-color:var(--ink)}\n')
        s = s[:old_css.start()] + new_css + s[old_css.end():]
    p.write_text(s, encoding="utf-8")
    print(f"{name}: header 更新(current={current}), favicon 统一, css统一={update_css}")

if __name__ == "__main__":
    process("index.html", "today", False)
    process("archive.html", "history", True)
    process("services.html", "knowledge", False, update_css=True)
    print("完成")
