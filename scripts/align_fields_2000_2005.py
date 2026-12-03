# -*- coding: utf-8 -*-
"""按 2026 的 24 字段标准对齐 2000-2005 年度档案数据（本地，不上线）。
- 2000：带注释头；4054 条中 56 条有中文 identity/summaryCN/bio，其余为骨架。
  对这 56 条：identityCN 复用 identity，identityEn 用反向词典+正向词典反向拼装生成
  （复用 align_fields_2013_2019 的函数），summaryCN/bioEn/factsEn 保持或补空。
- 2001-2005：纯姓名骨架数据，仅补空默认值对齐字段。
写回前备份 .before-field-align-<时间戳>。
"""
import re, json, os, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
import sys
sys.path.insert(0, os.path.join(BASE, 'scripts'))
import align_fields_2013_2019 as A   # 复用 zh_identity_to_en / rev / make_identity_en

def load(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'^\s*//.*\n', '', s)
    s = re.sub(r'^\s*window\.ARCHIVE_\d+\s*=\s*', '', s).strip().rstrip(';').strip()
    return json.loads(s)

STD = list(load(os.path.join(AD, '2026.js'))[0].keys())
LIST_FIELDS = ('facts', 'factsEn', 'fields')
DEFAULTS = {'summaryCN': '', 'identityCN': '', 'identityEn': '', 'bioEn': '', 'factsEn': []}

def process(path, year):
    raw = open(path, encoding='utf-8').read()
    rows = load(path)
    stat = {'total': len(rows), 'identityCN_filled': 0, 'identityEn_filled': 0, 'zh_fallback': 0}
    new_rows = []
    for r in rows:
        row = {}
        for k in STD:
            row[k] = r[k] if k in r else DEFAULTS.get(k, [] if k in LIST_FIELDS else '')
        for lk in LIST_FIELDS:
            if not isinstance(row.get(lk), list):
                row[lk] = []
        ident = (row.get('identity') or '').strip()
        if ident:
            # 2000 有内容条目：identity 是中文身份
            if not (row.get('identityCN') or '').strip():
                row['identityCN'] = ident
                stat['identityCN_filled'] += 1
            if not (row.get('identityEn') or '').strip():
                en = A.make_identity_en({'identity': ident})
                row['identityEn'] = en
                if en:
                    stat['identityEn_filled'] += 1
                    if ident not in A.rev:
                        stat['zh_fallback'] += 1
        new_rows.append(row)
    out = f'window.ARCHIVE_{year} = ' + json.dumps(new_rows, ensure_ascii=False, indent=2) + ';\n'
    bak = path + '.before-field-align-' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S') + '.js'
    open(bak, 'w', encoding='utf-8').write(raw)
    open(path, 'w', encoding='utf-8').write(out)
    return stat

def main():
    for y in range(2000, 2006):
        path = os.path.join(AD, f'{y}.js')
        stat = process(path, y)
        print(f'{y}: {stat}')
    print('\n完成。')

if __name__ == '__main__':
    main()
