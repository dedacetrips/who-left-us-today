# -*- coding: utf-8 -*-
"""生成 archive-data/i18n.js 与 i18n-preview.html（结构化字段中英对照，供审阅）。

用法: python3.11 scripts/build_i18n.py
"""
import os, sys, json, collections

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
sys.path.insert(0, AD)
import i18n_map as M

def load_year(y):
    p = os.path.join(AD, f'{y}.js')
    t = open(p, encoding='utf-8').read()
    return json.loads(t[t.find('['):t.rfind(']')+1])

# 收集数据中实际出现的结构化取值
countries, fields, cats, causes = set(), set(), set(), set()
for y in range(2000, 2027):
    for r in load_year(y):
        if r.get('country'):
            for part in str(r['country']).split(';'):
                countries.add(part.strip())
        for f in (r.get('fields') or []):
            fields.add(f)
        if r.get('causeCategory'):
            cats.add(r['causeCategory'])
        if r.get('causeOfDeath'):
            causes.add(r['causeOfDeath'])

def check(name, data, mapping):
    miss = sorted(data - set(mapping.keys()))
    extra = sorted(set(mapping.keys()) - data)
    print(f'{name}: 数据 {len(data)} / 映射 {len(mapping)} / 缺失 {len(miss)} / 多余 {len(extra)}')
    if miss:
        print('  缺失:', miss[:40])
    return miss

print('=== 覆盖度检查 ===')
mc = check('国家/地区', countries, M.COUNTRY)
mf = check('领域标签', fields, M.FIELD)
mk = check('死因分类', cats, M.CATEGORY)
mz = check('死因', causes, M.CAUSE)
if mc or mf or mk or mz:
    print('[警告] 存在未覆盖项，前端会回退显示原文')

# ── 生成前端 i18n.js ──
payload = {
    'country': M.COUNTRY, 'field': M.FIELD, 'category': M.CATEGORY,
    'cause': M.CAUSE, 'ui': M.UI, 'heroCN': M.HERO_CN, 'heroEN': M.HERO_EN,
}
js = '// 归档页结构化字段中英映射（自动生成，源文件 archive-data/i18n-map.py）\nwindow.ARCHIVE_I18N = ' + \
     json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n'
out_js = os.path.join(AD, 'i18n.js')
open(out_js, 'w', encoding='utf-8').write(js)
print(f'\n已生成 {os.path.basename(out_js)} ({len(js)} 字符)')

# ── 生成对照表预览 HTML ──
def rows(mapping, keys, total=None):
    tr = []
    for k in sorted(keys):
        v = mapping.get(k, '<span style="color:#c0392b">（缺映射）</span>')
        tr.append(f'<tr><td class="zh">{k}</td><td class="en">{v}</td></tr>')
    return '\n'.join(tr)

def tbl(title, mapping, keys, note=''):
    return f'''<section><h2>{title} <span class="cnt">{len(keys)}</span></h2>
{note}
<table><thead><tr><th>中文</th><th>English</th></tr></thead><tbody>
{rows(mapping, keys)}
</tbody></table></section>'''

cause_sorted = sorted(causes, key=lambda x: (-sum(1 for y in range(2000, 2027) for r in [] ), x))
html = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>归档页 i18n 字段对照表</title>
<style>
body{{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;max-width:1080px;margin:40px auto;padding:0 20px;color:#1a1a1a;line-height:1.6}}
h1{{font-size:24px;border-bottom:2px solid #111;padding-bottom:12px}}
h2{{font-size:18px;margin-top:38px;border-left:4px solid #111;padding-left:10px}}
.cnt{{font-size:12px;color:#888;font-weight:normal}}
.note{{font-size:13px;color:#666;background:#f6f6f6;padding:10px 14px;border-radius:4px}}
table{{border-collapse:collapse;width:100%;font-size:13px;margin-top:10px}}
th,td{{border:1px solid #ddd;padding:7px 10px;text-align:left;vertical-align:top}}
th{{background:#f0f0f0;position:sticky;top:0}}
td.zh{{width:42%;color:#333}}
td.en{{color:#1a4f8a}}
tr:nth-child(even) td{{background:#fafafa}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}
@media(max-width:760px){{.two{{grid-template-columns:1fr}}}}
</style></head><body>
<h1>归档页 i18n 结构化字段对照表</h1>
<p class="note">国家 998 种 = 176 基础国家/地区 + 822 种分号拼接的多重国籍组合；前端按「;」拆分后逐段翻译。生平 bio、简介 summary、要点 facts、讣告长文本保留中文。</p>
{tbl('国家 / 地区（基础值）', M.COUNTRY, countries)}
<div class="two">
{tbl('领域标签', M.FIELD, fields)}
{tbl('死因分类', M.CATEGORY, cats)}
</div>
{tbl('死因', M.CAUSE, causes)}
{tbl('界面文案', M.UI, M.UI.keys())}
</body></html>'''
out_html = os.path.join(BASE, 'i18n-preview.html')
open(out_html, 'w', encoding='utf-8').write(html)
print(f'已生成 {os.path.basename(out_html)} ({len(html)} 字符)')
