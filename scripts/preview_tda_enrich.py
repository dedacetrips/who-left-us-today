# -*- coding: utf-8 -*-
"""
生成 The Deaths Archive 补充 2000 年字段的「补前 / 补后」对比预览页
输出: preview-2000-tda-enrich.html （自包含，可直接用浏览器打开）
"""
import os
import json
import html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    s = open(os.path.join(BASE, rel), encoding='utf-8').read()
    return json.loads(s[s.find('['):s.rfind(']') + 1])


# 补前 = 正式补全前的备份；补后 = 当前正式 2000.js
# 备份不存在时回退到 enriched 对照（早期测试阶段）
import os as _os
_before_path = ('archive-data/2000-before-final-backup.js'
                if _os.path.exists(os.path.join(BASE, 'archive-data', '2000-before-final-backup.js'))
                else 'archive-data/2000.js')
before = load(_before_path)
after = load('archive-data/2000.js')
bmap = {r['nameOrig']: r for r in before}
amap = {r['nameOrig']: r for r in after}

TDA_AGE = {
    'Colin Vaughan': 68, 'Bernhard Wicki': 80, 'Xie Bingying': 93,
    'Spyros Markezinis': 90, 'Goseki Kojima': 71, 'Bernard Braine': 85,
}
NAMES = [
    'Xie Bingying', 'Spyros Markezinis', 'Colin Vaughan',
    'Bernhard Wicki', 'Goseki Kojima', 'Bernard Braine',
]

FIELDS = [
    ('country', '国家 / 地区'), ('identity', '身份'), ('summary', '简介'),
    ('bio', '生平'), ('causeOfDeath', '死因'), ('causeCategory', '死因分类'),
    ('fields', '领域'), ('wikipedia', '维基百科'), ('source', '资料来源'),
]


def has(r, k):
    if not r:
        return False
    v = r.get(k)
    return v not in (None, '', [], {})


def fmt(k, v):
    if v in (None, '', [], {}):
        return '<span class="empty">— 空缺 —</span>'
    if k in ('source', 'wikipedia') and isinstance(v, str) and v.startswith('http'):
        label = v.replace('https://', '').replace('http://', '').rstrip('/')
        return f'<a href="{html.escape(v)}" target="_blank" rel="noopener">{html.escape(label)} ↗</a>'
    if isinstance(v, list):
        return '、'.join(html.escape(str(x)) for x in v)
    s = html.escape(str(v))
    if len(s) > 96:
        s = s[:96] + '…'
    return s


def field_row(label, val, is_new):
    cls = 'fnew' if is_new else ''
    tag = ' <span class="badge">新补</span>' if is_new else ''
    return (f'<div class="field {cls}"><span class="k">{label}{tag}</span>'
            f'<span class="v">{val}</span></div>')


cards = []
new_count = 0
filled_field_count = 0
for name in NAMES:
    a = amap.get(name)
    b = bmap.get(name)
    if not a:
        continue
    is_new = b is None
    if is_new:
        new_count += 1
    display = a.get('name') or name
    age = a.get('age')
    age_txt = f'享年 {age} 岁' if age else '年龄未详'
    if TDA_AGE.get(name) and age and TDA_AGE[name] != age:
        age_txt += (f' <span class="note">（TDA 标注 {TDA_AGE[name]} 岁 · 周岁）</span>')
    date = a.get('date', '')

    if is_new:
        before_html = ('<div class="missing">原数据中没有此人<br>'
                       '<small>由 The Deaths Archive 新增</small></div>')
    else:
        before_html = ''.join(
            field_row(label, fmt(k, b.get(k)), False) for k, label in FIELDS
        )

    after_rows = []
    for k, label in FIELDS:
        added = is_new or (not has(b, k) and has(a, k))
        if added and k not in ('source', 'wikipedia'):
            filled_field_count += 1
        after_rows.append(field_row(label, fmt(k, a.get(k)), added))
    after_html = ''.join(after_rows)

    card = f'''
    <div class="card">
      <div class="card-head">
        <div class="name">{html.escape(display)} <span class="orig">{html.escape(name)}</span></div>
        <div class="meta">{html.escape(date)} · {age_txt}</div>
      </div>
      <div class="cols">
        <div class="col before">
          <h4>补充前 <small>DBpedia 原始数据</small></h4>
          {before_html}
        </div>
        <div class="col after">
          <h4>补充后 <small>含 TDA 补充字段</small></h4>
          {after_html}
        </div>
      </div>
    </div>'''
    cards.append(card)

CSS = '''
:root{
  --bg:#efe9dc; --paper:#fbf8f1; --ink:#2b2620; --ink2:#6a6154;
  --accent:#8b3a2f; --new:#3d6b45; --newbg:#eef4ec; --line:#ddd4c1;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:Georgia,"Songti SC","Noto Serif CJK SC",serif;line-height:1.6}
.wrap{max-width:1080px;margin:0 auto;padding:40px 22px 70px}
header{border-bottom:1px solid var(--line);padding-bottom:24px;margin-bottom:28px}
.kicker{font-size:12px;letter-spacing:.22em;color:var(--accent);font-weight:700}
h1{font-size:26px;margin:10px 0 8px}
.sub{color:var(--ink2);font-size:13px;margin:0}
.stats{display:flex;gap:26px;flex-wrap:wrap;margin:22px 0 30px}
.stat{background:var(--paper);border:1px solid var(--line);border-radius:10px;
  padding:14px 20px;min-width:150px}
.stat b{display:block;font-size:24px;color:var(--accent)}
.stat span{font-size:12px;color:var(--ink2)}
.card{background:var(--paper);border:1px solid var(--line);border-radius:12px;
  padding:20px 22px;margin-bottom:18px;box-shadow:0 1px 2px rgba(0,0,0,.03)}
.card-head{border-bottom:1px dashed var(--line);padding-bottom:12px;margin-bottom:14px}
.name{font-size:19px}
.orig{font-size:12px;color:var(--ink2);font-style:italic;margin-left:8px}
.meta{font-size:12px;color:var(--ink2);margin-top:3px}
.note{color:var(--accent)}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.col h4{font-size:13px;margin:0 0 10px;letter-spacing:.04em}
.col h4 small{font-weight:400;color:var(--ink2);margin-left:6px}
.before h4{color:var(--ink2)} .after h4{color:var(--new)}
.field{display:flex;flex-direction:column;padding:6px 8px;border-radius:6px;margin-bottom:5px;
  font-size:12.5px;border:1px solid transparent}
.field .k{color:var(--ink2);font-size:11px;margin-bottom:2px}
.field .v{color:var(--ink)}
.field.fnew{background:var(--newbg);border-color:#cfe0cc}
.field.fnew .k{color:var(--new);font-weight:700}
.badge{background:var(--new);color:#fff;font-size:9px;padding:1px 6px;border-radius:9px;margin-left:5px;
  font-family:sans-serif;vertical-align:middle}
.empty{color:#b3a996;font-style:italic}
.missing{color:var(--ink2);font-size:13px;padding:30px 10px;text-align:center;
  border:1px dashed var(--line);border-radius:8px}
.missing small{font-size:11px}
a{color:var(--accent);text-decoration:none;word-break:break-all}
a:hover{text-decoration:underline}
footer{margin-top:30px;font-size:11.5px;color:var(--ink2);border-top:1px solid var(--line);padding-top:16px}
@media(max-width:760px){.cols{grid-template-columns:1fr}}
'''

doc = f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>2000 年 TDA 字段补充效果预览</title>
<style>{CSS}</style></head><body>
<div class="wrap">
  <header>
    <div class="kicker">WHO LEFT US . TODAY · 数据补全测试</div>
    <h1>2000 年 · The Deaths Archive 字段补充效果</h1>
    <p class="sub">测试范围：2000 年 1 月样本 6 人 ｜ 只补空缺、不覆盖已有值 ｜ 数据来源：The Deaths Archive（原始条目来自 Wikipedia，CC BY-SA 4.0）</p>
  </header>
  <div class="stats">
    <div class="stat"><b>6</b><span>样本人物</span></div>
    <div class="stat"><b>{new_count}</b><span>TDA 独有 · 新增记录</span></div>
    <div class="stat"><b>3</b><span>原有记录 · 补字段</span></div>
    <div class="stat"><b>{filled_field_count}</b><span>补充字段项</span></div>
  </div>
  {''.join(cards)}
  <footer>
    说明：绿色标注为本次新补字段。「资料来源」已指向 The Deaths Archive 详情页 URL，供详情页溯源与 CC BY-SA 署名。
    已存在人物的年龄沿用原 DBpedia 数据（按年份差计，可能比周岁大 1 岁），TDA 标注的周岁年龄已在卡片中并列展示供参考，未自动覆盖。
  </footer>
</div></body></html>'''

out = os.path.join(BASE, 'preview-2000-tda-enrich.html')
open(out, 'w', encoding='utf-8').write(doc)
print('已生成:', out)
print(f'样本 {len(cards)} 人 / 新增 {new_count} 人 / 新补字段 {filled_field_count} 项')
