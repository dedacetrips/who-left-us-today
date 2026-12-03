# -*- coding: utf-8 -*-
"""按 2026 的 24 字段标准对齐 2006-2012 年度档案数据（本地，不上线）。
这批为姓名骨架数据：identity/summary/bio/facts 全空，无身份文本可回填，
因此 identityEn/identityCN/summaryCN/bioEn/factsEn 仅补空默认值，
目标是把字段集合与顺序对齐 2026 标准（保证字段一致）。
规则与 2013-2019 批次一致：写回前备份 .before-field-align-<时间戳>。
"""
import re, json, os, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')

def load(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'^\s*//.*\n', '', s)  # 去行注释
    s = re.sub(r'^\s*window\.ARCHIVE_\d+\s*=\s*', '', s).strip().rstrip(';').strip()
    return json.loads(s)

STD = list(load(os.path.join(AD, '2026.js'))[0].keys())
LIST_FIELDS = ('facts', 'factsEn', 'fields')
DEFAULTS = {'summaryCN': '', 'identityCN': '', 'identityEn': '', 'bioEn': '', 'factsEn': []}

def main():
    summary = {}
    bak_tag = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for y in range(2006, 2013):
        path = os.path.join(AD, f'{y}.js')
        raw = open(path, encoding='utf-8').read()
        rows = load(path)
        stat = {'total': len(rows), 'filled_identityEn': 0, 'filled_identityCN': 0}
        new_rows = []
        for r in rows:
            row = {}
            for k in STD:
                if k in r:
                    row[k] = r[k]
                else:
                    row[k] = DEFAULTS.get(k, [] if k in LIST_FIELDS else '')
            for lk in LIST_FIELDS:
                if not isinstance(row.get(lk), list):
                    row[lk] = []
            new_rows.append(row)
        out = f'window.ARCHIVE_{y} = ' + json.dumps(new_rows, ensure_ascii=False, indent=2) + ';\n'
        bak = path + '.before-field-align-' + bak_tag + '.js'
        open(bak, 'w', encoding='utf-8').write(raw)
        open(path, 'w', encoding='utf-8').write(out)
        summary[y] = stat
        print(f'{y}: {stat}')
    print('\n完成。')

if __name__ == '__main__':
    main()
