#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""剔除 dead-people 补录中的罪犯类人物（连环杀手/黑帮头目/杀人犯）。

从 archive-data/2026.js、data/deaths.js、preview/rest、obits.js、archive-index.js
移除指定 id，并按日期降序重建分片、同步统计。
"""
import json, re, shutil, datetime

BASE = '/workspace/memento-web'
REMOVE_IDS = {
    '20261207-francis-heaulme',            # 法国连环杀手
    '20261124-victor-orena',               # 美国黑帮头目
    '20261201-ricardo-maldonado-gonzalez', # 美国杀人犯
}

def load(path, marker):
    t = open(path, encoding='utf-8').read()
    return json.JSONDecoder().raw_decode(t[t.index(marker):])

def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
              'data/obits.js','archive-data/archive-index.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-rmcriminal-{ts}')

    # ---- archive 2026 ----
    arr, _ = load(f'{BASE}/archive-data/2026.js', '[')
    before = len(arr)
    removed_a = [r for r in arr if r['id'] in REMOVE_IDS]
    arr = [r for r in arr if r['id'] not in REMOVE_IDS]
    print(f'archive 2026: {before} -> {len(arr)} (移除 {len(removed_a)})')

    # ---- deaths.js ----
    dd, _ = load(f'{BASE}/data/deaths.js', '{')
    cols = dd['cols']; ci = {c:i for i,c in enumerate(cols)}
    before = len(dd['rows'])
    dd['rows'] = [r for r in dd['rows'] if r[0] not in REMOVE_IDS]
    print(f'deaths.js: {before} -> {len(dd["rows"])}')
    # 按日期降序重排
    dd['rows'].sort(key=lambda r: str(r[ci['date']] or ''), reverse=True)
    open(f'{BASE}/data/deaths.js','w',encoding='utf-8').write(
        'window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',',':')) + ';\n')
    # 分片
    preview, rest = dd['rows'][:50], dd['rows'][50:]
    open(f'{BASE}/data/deaths-preview.js','w',encoding='utf-8').write(
        'window.DEATHS_PREVIEW = ' + json.dumps(
            {'cols':cols,'rows':preview,'meta':{'total':len(dd['rows']),'count':len(preview)}},
            ensure_ascii=False, separators=(',',':')) + ';\n')
    open(f'{BASE}/data/deaths-rest.js','w',encoding='utf-8').write(
        'window.DEATHS_REST = ' + json.dumps(
            {'cols':cols,'rows':rest}, ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'preview={len(preview)} rest={len(rest)} total={len(dd["rows"])}')

    # archive 也按日期降序重排并写回
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    open(f'{BASE}/archive-data/2026.js','w',encoding='utf-8').write(
        '// 2026 年逝世人物（已剔除罪犯类人物；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n')

    # ---- obits ----
    od, _ = load(f'{BASE}/data/obits.js', '{')
    before = len(od)
    for rid in REMOVE_IDS:
        od.pop(rid, None)
    open(f'{BASE}/data/obits.js','w',encoding='utf-8').write(
        'window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'obits: {before} -> {len(od)}')

    # ---- index ----
    idx, _ = load(f'{BASE}/archive-data/archive-index.js', '{')
    y = next(y for y in idx['years'] if y['year']=='2026')
    idx['total'] -= len(removed_a)
    y['count'] -= len(removed_a)
    for r in removed_a:
        for fld in r.get('fields', []):
            if fld in y['fields']: y['fields'][fld] = max(0, y['fields'][fld]-1)
        c = r.get('country') or ''
        if c and 'topCountries' in y and c in y['topCountries']:
            y['topCountries'][c] = max(0, y['topCountries'][c]-1)
    # dateMax 重新计算
    y['dateMax'] = max((r.get('date') or '') for r in arr if r.get('date')) or y['dateMax']
    open(f'{BASE}/archive-data/archive-index.js','w',encoding='utf-8').write(
        'window.ARCHIVE_INDEX = ' + json.dumps(idx, ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'index: 2026 count={y["count"]} total={idx["total"]} dateMax={y["dateMax"]}')

    # ---- 校验 ----
    _, fdd = load(f'{BASE}/data/deaths.js', '{')
    _, pdd = load(f'{BASE}/data/deaths-preview.js', '{')
    _, rdd = load(f'{BASE}/data/deaths-rest.js', '{')
    ids = [r[0] for r in fdd['rows']]
    print(f'校验 preview({len(pdd["rows"])})+rest({len(rdd["rows"])})={len(pdd["rows"])+len(rdd["rows"])} / 全表={len(ids)} id唯一={len(ids)==len(set(ids))}')
    print('残留待删 id:', [rid for rid in REMOVE_IDS if rid in ids])

if __name__ == '__main__':
    main()
