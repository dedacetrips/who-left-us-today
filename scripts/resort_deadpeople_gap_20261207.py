#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""修正：dead-people 缺口记录按日期降序插入全表正确位置，重建 preview/rest。
archive 2026.js 同为日期降序，一并重排。
"""
import json, re

BASE = '/workspace/memento-web'

def load_js(path, marker):
    t = open(path, encoding='utf-8').read()
    return t, json.JSONDecoder().raw_decode(t[t.index(marker):])

def date_key(s):
    return str(s or '')

def main():
    # ---- deaths.js 全表按日期降序重排 ----
    dt, (dd, _) = load_js(f'{BASE}/data/deaths.js', '{')
    cols = dd['cols']
    ci = {c: i for i, c in enumerate(cols)}
    rows = dd['rows']
    # 稳定排序：日期降序；同日期保持原有相对顺序（新记录 append 在后）
    rows.sort(key=lambda r: date_key(r[ci['date']]), reverse=True)
    dd['rows'] = rows
    open(f'{BASE}/data/deaths.js', 'w', encoding='utf-8').write(
        'window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',', ':')) + ';\n')

    preview = rows[:50]
    rest = rows[50:]
    open(f'{BASE}/data/deaths-preview.js', 'w', encoding='utf-8').write(
        'window.DEATHS_PREVIEW = ' + json.dumps(
            {'cols': cols, 'rows': preview, 'meta': {'total': len(rows), 'count': len(preview)}},
            ensure_ascii=False, separators=(',', ':')) + ';\n')
    open(f'{BASE}/data/deaths-rest.js', 'w', encoding='utf-8').write(
        'window.DEATHS_REST = ' + json.dumps(
            {'cols': cols, 'rows': rest}, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'deaths 重排: total={len(rows)} preview={len(preview)} rest={len(rest)}')
    print('preview 前5日期:', [r[ci['date']] for r in preview[:5]])

    # ---- archive 2026 按日期降序重排 ----
    at, (arr, _) = load_js(f'{BASE}/archive-data/2026.js', '[')
    arr.sort(key=lambda r: date_key(r.get('date')), reverse=True)
    open(f'{BASE}/archive-data/2026.js', 'w', encoding='utf-8').write(
        '// 2026 年逝世人物（dead-people 缺口批量补录；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'archive 重排: total={len(arr)} 前3日期:', [r.get('date') for r in arr[:3]])

    # ---- 校验 ----
    _, (pdd, _) = load_js(f'{BASE}/data/deaths-preview.js', '{')
    _, (rdd, _) = load_js(f'{BASE}/data/deaths-rest.js', '{')
    _, (fdd, _) = load_js(f'{BASE}/data/deaths.js', '{')
    ids = [r[0] for r in fdd['rows']]
    print(f'校验 preview+rest={len(pdd["rows"])+len(rdd["rows"])} / 全表={len(fdd["rows"])} id唯一={len(ids)==len(set(ids))}')

if __name__ == '__main__':
    main()
