# -*- coding: utf-8 -*-
"""导出规则翻译器未能覆盖的中文简介，供人工翻译。"""
import os, sys, json, re, collections
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
sys.path.insert(0, AD)
import summary_dict as D

def load_year(y):
    t = open(os.path.join(AD, f'{y}.js'), encoding='utf-8').read()
    return json.loads(t[t.find('['):t.rfind(']')+1])

vals = collections.Counter()
for y in range(2000, 2027):
    for r in load_year(y):
        s = str(r.get('summary') or '').strip()
        if s:
            vals[s] += 1

nations = sorted(D.NATION_ADJ.items(), key=lambda kv: -len(kv[0]))
roles = sorted(D.ROLE.items(), key=lambda kv: -len(kv[0]))
deaths = sorted(D.DEATH_PHRASE.items(), key=lambda kv: -len(kv[0]))

def cap(s):
    return s[:1].upper() + s[1:] if s else s

def translate(s):
    s = s.strip().rstrip('。').strip()
    rest = s; death_tail = ''
    for cn, en in deaths:
        if cn in rest:
            idx = rest.find(cn)
            if idx > 0:
                death_tail = ', ' + en; rest = rest[:idx]
            elif idx == 0:
                return cap(en) + '.', True
            break
    parts = [p.strip() for p in re.split(r'[、，]', rest) if p.strip()]
    outs = []; ok_all = True
    for part in parts:
        prefix = ''
        for cn, en in [('著名', 'renowned '), ('前', 'former '), ('已故', 'late ')]:
            if part.startswith(cn):
                prefix += en; part = part[len(cn):]
        nation = ''
        for cn, en in nations:
            if part.startswith(cn):
                nation = en + ' '; part = part[len(cn):]; break
        role = None
        for cn, en in roles:
            if part == cn:
                role = en; break
        if not role:
            for cn, en in roles:
                if cn in part:
                    role = en; break
        if role:
            outs.append(prefix + nation + role)
        else:
            ok_all = False; outs.append(part)
    return cap(', '.join(outs)) + death_tail + '.', ok_all

unc = []
for cn, n in vals.most_common():
    en, ok = translate(cn)
    if not ok and re.search(r'[\u4e00-\u9fff]', en):
        unc.append(cn)
print('需人工翻译:', len(unc))
with open(os.path.join(BASE, 'archive-data', 'summary-manual-list.txt'), 'w', encoding='utf-8') as f:
    for cn in unc:
        f.write(cn + '\n')
lens = [len(c) for c in unc]
print('字数 min/中位/max:', min(lens), sorted(lens)[len(lens)//2], max(lens))
