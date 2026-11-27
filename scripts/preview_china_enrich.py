# -*- coding: utf-8 -*-
"""生成 2013-2025 中国籍补全的补前/补后对比预览页。"""
import os, json, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
BACKUP = os.path.join(AD, 'china-backup-2013-2025')


def load(path):
    t = open(path, encoding='utf-8').read()
    return json.loads(t[t.find('['):t.rfind(']') + 1])


def idx(rows):
    return {r.get('id'): r for r in rows}


b = {}
for y in range(2013, 2026):
    b[y] = idx(load(os.path.join(BACKUP, f'{y}.js')))
a = {}
for y in range(2013, 2026):
    a[y] = idx(load(os.path.join(AD, f'{y}.js')))

rep = json.load(open(os.path.join(AD, 'china-enrich-report.json'), encoding='utf-8'))
esc = html.escape

rows_html = []
n = 0
for y in range(2013, 2026):
    for ch in rep[str(y)]['items']:
        r0 = b[y].get(ch['id'], {})
        r1 = a[y].get(ch['id'], {})
        diffs = []
        for k, label in [('identity', '身份'), ('name', '中文名'), ('wikipedia', '维基链接')]:
            v0, v1 = r0.get(k), r1.get(k)
            if v0 != v1:
                diffs.append(
                    f'<div class="d"><span class="lbl">{label}</span>'
                    f'<span class="old">{esc(str(v0 or "（空）"))}</span>'
                    f'<span class="arrow">→</span>'
                    f'<span class="new">{esc(str(v1 or ""))}</span></div>'
                )
        if diffs:
            n += 1
            rows_html.append(
                f'<div class="card"><div class="hd">{y} · {esc(r1.get("name", ch["name"]))} '
                f'<span class="nat">{esc(r1.get("nameOrig", ""))}</span></div>'
                + ''.join(diffs) + '</div>'
            )

g = rep['_grand']
html_doc = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>2013-2025 中国籍补全预览</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#0e0e10;color:#e8e6e1;font-family:-apple-system,"PingFang SC",sans-serif;padding:24px;max-width:1000px;margin:0 auto}}
h1{{font-size:22px;font-weight:600;margin:0 0 6px}}
.sub{{color:#9a978f;font-size:13px;margin-bottom:20px}}
.stats{{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:24px}}
.stat{{background:#1a1a1d;border:1px solid #2a2a2e;border-radius:10px;padding:12px 18px;min-width:120px}}
.stat .num{{font-size:24px;font-weight:700;color:#d4a24c}}
.stat .lab{{font-size:12px;color:#9a978f;margin-top:2px}}
.card{{background:#161618;border:1px solid #2a2a2e;border-radius:10px;padding:14px 16px;margin-bottom:10px}}
.hd{{font-size:15px;font-weight:600;margin-bottom:8px;color:#e8e6e1}}
.hd .nat{{font-size:12px;color:#7a7770;font-weight:400;margin-left:8px}}
.d{{display:flex;align-items:baseline;gap:8px;font-size:13px;padding:3px 0;flex-wrap:wrap}}
.lbl{{color:#7a7770;width:52px;flex:none}}
.old{{color:#8a7a7a;text-decoration:line-through}}
.arrow{{color:#d4a24c}}
.new{{color:#8fbf8f}}
</style></head><body>
<h1>2013–2025 中国籍人员信息补全预览</h1>
<div class="sub">补前 / 补后对比 · 共 {n} 条记录有改动 · identity 中文化为职业·领域复合风格</div>
<div class="stats">
<div class="stat"><div class="num">{g['total']}</div><div class="lab">中国籍总数</div></div>
<div class="stat"><div class="num">{g['identity']}</div><div class="lab">身份中文化</div></div>
<div class="stat"><div class="num">{g['name']}</div><div class="lab">中文名补全</div></div>
<div class="stat"><div class="num">{g['wiki']}</div><div class="lab">维基链接补全</div></div>
</div>
{''.join(rows_html)}
</body></html>'''

out = os.path.join(BASE, 'preview-china-enrich.html')
open(out, 'w', encoding='utf-8').write(html_doc)
print(f'预览已生成: {out} ({len(html_doc)/1024:.0f} KB, {n} 条改动)')
