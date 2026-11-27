# -*- coding: utf-8 -*-
"""生成中国籍重点人物讣告补全预览页 + 整体统计。"""
import os, json, html

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
BACKUP = os.path.join(AD, 'china-backup-2013-2025')
esc = html.escape


def load(path):
    t = open(path, encoding='utf-8').read()
    return json.loads(t[t.find('['):t.rfind(']') + 1])


# 收集已补 bio 的记录（含港澳台/海外华人：这些人物 country 字段可能为空或含多国，
# 但讣告同为权威中文来源补全，需一并展示）
done = []
for y in range(2013, 2026):
    for r in load(os.path.join(AD, f'{y}.js')):
        if r.get('bio'):
            done.append((y, r))
done.sort(key=lambda x: (x[0], x[1].get('date', '')))

cards = []
for y, r in done:
    cards.append(f'''<div class="card">
      <div class="hd"><span class="yr">{y}</span> {esc(r.get('name',''))}
        <span class="nat">{esc(r.get('nameOrig',''))}</span></div>
      <div class="meta">身份：{esc(r.get('identity',''))} ｜ 享年：{esc(str(r.get('age','—')))} ｜ 死因：{esc(r.get('causeOfDeath') or '未标注')}</div>
      <div class="bio">{esc(r.get('bio',''))}</div>
      <div class="src">资料来源：{esc(r.get('source',''))}</div>
    </div>''')

# 整体统计
info_rep = json.load(open(os.path.join(AD, 'china-enrich-report.json'), encoding='utf-8'))
g = info_rep['_grand']
obit_rep = json.load(open(os.path.join(AD, 'china-obits-report.json'), encoding='utf-8'))
n_obit = len([1 for x in obit_rep if x.get('fields') and 'bio' in x['fields']])
# 去重统计（报告里因多次运行有重复），用实际数据数
n_obit_actual = len(done)

doc = f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>中国籍讣告补全预览</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#0e0e10;color:#e8e6e1;font-family:-apple-system,"PingFang SC",sans-serif;padding:24px;max-width:900px;margin:0 auto}}
h1{{font-size:22px;font-weight:600;margin:0 0 6px}}
.sub{{color:#9a978f;font-size:13px;margin-bottom:20px;line-height:1.7}}
.stats{{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:16px}}
.stat{{background:#1a1a1d;border:1px solid #2a2a2e;border-radius:10px;padding:12px 18px;min-width:110px}}
.stat .num{{font-size:24px;font-weight:700;color:#d4a24c}}
.stat .lab{{font-size:12px;color:#9a978f;margin-top:2px}}
.note{{background:#1a1710;border-left:3px solid #d4a24c;padding:12px 16px;border-radius:6px;font-size:13px;color:#c9b892;line-height:1.8;margin-bottom:24px}}
.card{{background:#161618;border:1px solid #2a2a2e;border-radius:10px;padding:16px 18px;margin-bottom:12px}}
.hd{{font-size:17px;font-weight:600;margin-bottom:6px}}
.hd .yr{{color:#d4a24c;font-size:13px;margin-right:6px}}
.hd .nat{{font-size:12px;color:#7a7770;font-weight:400;margin-left:8px}}
.meta{{font-size:12px;color:#9a978f;margin-bottom:10px}}
.bio{{font-size:14px;line-height:1.9;color:#d8d5cf}}
.src{{font-size:12px;color:#6f9f6f;margin-top:10px}}
</style></head><body>
<h1>2013–2025 中国籍重点人物讣告补全预览</h1>
<div class="sub">信息层已全量补全（identity 中文化等），讣告/生平先对有公开权威讣告的知名人物逐条补入。</div>
<div class="stats">
<div class="stat"><div class="num">{g['total']}</div><div class="lab">中国籍总数</div></div>
<div class="stat"><div class="num">{g['identity']}</div><div class="lab">身份中文化</div></div>
<div class="stat"><div class="num">{g['wiki']}</div><div class="lab">维基链接补全</div></div>
<div class="stat"><div class="num">{n_obit_actual}</div><div class="lab">讣告已补</div></div>
</div>
<div class="note">数据源实测：Wikipedia/Wikidata 在本环境不可达；DBpedia 仅能补少量中文名与维基链接，无生平/死因。因此讣告只对有新华社/人民网/中科院/政府门户等官方讣告的知名人物逐条补，来源均可溯源。其余人物仍保留结构化身份信息。</div>
{''.join(cards)}
</body></html>'''

out = os.path.join(BASE, 'preview-china-obits.html')
open(out, 'w', encoding='utf-8').write(doc)
print(f'预览已生成: {out} ({len(doc)/1024:.0f} KB, {n_obit_actual} 位人物)')
