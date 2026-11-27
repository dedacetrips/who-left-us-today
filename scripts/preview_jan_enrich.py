# -*- coding: utf-8 -*-
"""生成 2000 年 1 月 TDA 补全效果的补前/补后对比预览页（自包含）"""
import os, json, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    s = open(os.path.join(BASE, rel), encoding='utf-8').read()
    return json.loads(s[s.index('['):s.rindex(']') + 1])


before = load('archive-data/2000-before-jan-enrich-backup.js')
after = load('archive-data/2000.js')
bmap = {r['nameOrig']: r for r in before}
rep = json.load(open(os.path.join(BASE, 'archive-data/enrich-2000-jan-report.json'), encoding='utf-8'))

FIELDS = [
    ('identity', '身份'), ('summary', '简介'), ('bio', '生平'),
    ('causeOfDeath', '死因'), ('causeCategory', '死因大类'),
    ('fields', '领域'), ('wikipedia', '维基'), ('source', '资料来源'),
]


def has(r, k):
    return bool(r and r.get(k) not in (None, '', [], {}))


def fmt(k, v):
    if v in (None, '', [], {}):
        return '<span class="empty">—</span>'
    if k in ('source', 'wikipedia') and isinstance(v, str) and v.startswith('http'):
        label = v.replace('https://', '').replace('http://', '').rstrip('/')
        return f'<a href="{html.escape(v)}" target="_blank">{html.escape(label)} ↗</a>'
    if isinstance(v, list):
        return '、'.join(html.escape(str(x)) for x in v)
    s = html.escape(str(v))
    return s[:100] + '…' if len(s) > 100 else s


CSS = '''
:root{--bg:#efe9dc;--paper:#fbf8f1;--ink:#2b2620;--ink2:#6a6154;--accent:#8b3a2f;--new:#3d6b45;--newbg:#eef4ec;--line:#ddd4c1}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Georgia,"Songti SC","Noto Serif CJK SC",serif;line-height:1.6}
.wrap{max-width:1100px;margin:0 auto;padding:36px 22px 70px}
header{border-bottom:1px solid var(--line);padding-bottom:22px;margin-bottom:24px}
.kicker{font-size:12px;letter-spacing:.2em;color:var(--accent);font-weight:700}
h1{font-size:25px;margin:9px 0 7px}
.sub{color:var(--ink2);font-size:13px;margin:0}
.stats{display:flex;gap:20px;flex-wrap:wrap;margin:20px 0 26px}
.stat{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:12px 18px;min-width:130px}
.stat b{display:block;font-size:22px;color:var(--accent)}
.stat span{font-size:12px;color:var(--ink2)}
.note{background:#fff8e8;border:1px solid #ecdcae;border-radius:8px;padding:10px 14px;font-size:12px;color:#7a6320;margin-bottom:22px}
.card{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin-bottom:14px}
.head{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px dashed var(--line);padding-bottom:8px;margin-bottom:10px}
.name{font-size:17px}
.orig{font-size:11px;color:var(--ink2);font-style:italic;margin-left:7px}
.tags{font-size:11px}
.tag{background:var(--accent);color:#fff;border-radius:9px;padding:1px 7px;margin-left:4px}
.tag.new{background:var(--new)}
.rows{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.col h4{font-size:12px;margin:0 0 8px;color:var(--ink2)}
.col.after h4{color:var(--new)}
.f{display:flex;flex-direction:column;font-size:11.5px;padding:4px 7px;border-radius:5px;margin-bottom:4px}
.f .k{color:var(--ink2);font-size:10px}
.f .v{color:var(--ink)}
.f.added{background:var(--newbg)}
.f.added .k{color:var(--new);font-weight:700}
.empty{color:#b3a996}
.miss{color:var(--ink2);font-size:12px;padding:18px;border:1px dashed var(--line);border-radius:8px;text-align:center}
a{color:var(--accent);text-decoration:none;word-break:break-all}
footer{margin-top:26px;font-size:11px;color:var(--ink2);border-top:1px solid var(--line);padding-top:14px}
@media(max-width:760px){.rows{grid-template-columns:1fr}}
'''

cards = []
newc = 0
fieldc = 0
for c in rep:
    name = c['name']
    b = bmap.get(name)
    a = next((r for r in after if r.get('nameOrig') == name or r.get('id') == c['id']), None)
    if not a:
        continue
    is_new = any(k == '_new_record' for k in c['filled'])
    if is_new:
        newc += 1
    added_keys = [k for k in c['filled'] if k != '_new_record']
    fieldc += len(added_keys)

    if is_new or not b:
        before_html = '<div class="miss">原 2000.js 中无此人<br>（TDA 独有新增）</div>'
    else:
        before_html = ''.join(
            f'<div class="f"><span class="k">{lab}</span><span class="v">{fmt(k, b.get(k))}</span></div>'
            for k, lab in FIELDS
        )
    after_html = ''
    for k, lab in FIELDS:
        added = k in c['filled']
        cls = 'f added' if added else 'f'
        after_html += (f'<div class="{cls}"><span class="k">{lab}</span>'
                       f'<span class="v">{fmt(k, a.get(k))}</span></div>')

    tags = ''
    if is_new:
        tags += '<span class="tag new">新增</span>'
    if a.get('causeOfDeath'):
        tags += f'<span class="tag">死因 {html.escape(str(a["causeOfDeath"]))}</span>'
    cards.append(f'''
    <div class="card">
      <div class="head">
        <div class="name">{html.escape(a.get("name") or name)} <span class="orig">{html.escape(name)}</span></div>
        <div class="tags">{tags}</div>
      </div>
      <div class="rows">
        <div class="col before"><h4>补全前</h4>{before_html}</div>
        <div class="col after"><h4>补全后（绿色为本次新增）</h4>{after_html}</div>
      </div>
    </div>''')

doc = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>2000年1月 TDA补全效果</title><style>{CSS}</style></head><body>
<div class="wrap">
  <header>
    <div class="kicker">WHO LEFT US . TODAY · 数据补全</div>
    <h1>2000 年 1 月 · The Deaths Archive 补全效果</h1>
    <p class="sub">逐人抓取 TDA 详情页，按定稿规则（周岁/死因字典/来源URL/只补空缺）补入。共 50 人。</p>
  </header>
  <div class="stats">
    <div class="stat"><b>{len(rep)}</b><span>本次补入人数</span></div>
    <div class="stat"><b>{newc}</b><span>TDA 独有新增</span></div>
    <div class="stat"><b>{len(rep) - newc}</b><span>原有记录补字段</span></div>
    <div class="stat"><b>{fieldc}</b><span>补充字段项</span></div>
  </div>
  <div class="note">
    抓取说明：1 月 TDA 日期页成功抓取 5 天（1/4/5/6/7），得 62 人索引；逐人抓详情页成功 56 人，
    其中 1 人（Celia，最后一只纯种比利牛斯山羊）为非人类实体已排除，5 人详情页持续渲染失败未抓到。
    补入 50 人（部分与早期 6 人样本重合，字段已存在故未重复补）。
  </div>
  {''.join(cards)}
  <footer>数据来源：The Deaths Archive / Wikipedia（CC BY-SA 4.0）。资料来源已指向 TDA 详情页 URL，满足溯源署名。</footer>
</div></body></html>'''

out = os.path.join(BASE, 'preview-jan-enrich.html')
open(out, 'w', encoding='utf-8').write(doc)
print('已生成:', out)
print(f'{len(rep)} 人 / 新增 {newc} / 补字段 {fieldc} 项')
