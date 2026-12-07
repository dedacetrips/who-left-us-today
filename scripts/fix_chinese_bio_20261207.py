#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""修复本次 193 条 dead-people 补录数据中文生平/讣告混英文的问题。

用中文字段（译名、国别、职业、日期、年龄、死因）重写：
  - archive 2026.js 的 bio（去掉"相关生平：英文"）
  - data/deaths.js 的 bio（同源）
  - data/obits.js 的 textCN / text（纯中文）
英文内容保留在 bioEn / summaryEn / textEn。
"""
import json, re, sys, shutil, datetime
sys.path.insert(0, '/workspace/memento-web/scripts')
from transliterate import transliterate

BASE = '/workspace/memento-web'

# 补全解析数据里缺失的中文职业
OCC_FIX = {
 'win-variation': ['赛马'],
 'madan-mitra': ['政治人物'],
 'keith-skues': ['电台主持人'],
 'jorgen-persson-cinematographer': ['电影摄影师'],
 'adriano-tancon': ['商人'],
 'michel-bonnus': ['餐馆老板'],
 'roger-cohn': ['环境记者'],
 'carol-cartwright': ['大学行政管理者'],
 'ivanov-denis-vladimirovich-restorator': ['餐馆老板'],
 'alfons-tomke': ['公众人物'],
 'stephen-c-reber': ['主教'],
 'george-black-raf-officer': ['空军军官'],
 'ainslie-sheil': ['公众人物'],
 'ricky-ross-basketball': ['篮球运动员'],
 'mary-peacock': ['杂志编辑'],
 'maggie-goodman': ['杂志编辑'],
 'ronnie-zito': ['爵士鼓手'],
}

MONTHS = {1:'一月',2:'二月',3:'三月',4:'四月',5:'五月',6:'六月',7:'七月',
          8:'八月',9:'九月',10:'十月',11:'十一月',12:'十二月'}

def cn_date(date):
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', str(date or ''))
    if not m: return '2026 年'
    y, mo, d = m.groups()
    return f'{y} 年 {int(mo)} 月 {int(d)} 日'

def parse_map():
    """slug -> 解析数据（含补全职业）。"""
    p = {}
    for x in json.load(open(f'{BASE}/archive-data/dp_missing_parsed_20261207.json', encoding='utf-8')):
        occ = x.get('occupations_cn') or []
        if not occ and x['slug'] in OCC_FIX:
            occ = OCC_FIX[x['slug']]
        x['occupations_cn'] = occ
        p[x['slug']] = x
    return p

def slug_of(rid, slugs):
    # 长的 slug 优先，避免后缀包含误配
    for s in sorted(slugs, key=len, reverse=True):
        if rid.endswith(s): return s
    return None

def build_cn_bio(r, x):
    """纯中文生平。"""
    name_cn = r.get('name', '')
    name_en = r.get('nameOrig', '')
    country = r.get('country') or ''
    occ = '、'.join((x.get('occupations_cn') or [])[:3]) or '公众人物'
    date_cn = cn_date(r.get('date'))
    age = r.get('age')
    head = f'{name_cn}（{name_en}），{country}{occ}，于 {date_cn} 逝世' + (f'，享年 {age} 岁' if age else '') + '。'
    parts = [head]
    cause = x.get('cause_cn') or ''
    if cause and cause not in ('未公开', 'Unknown'):
        parts.append(f'据公开资料，死因为{cause}。')
    return '\n\n'.join(parts)

def build_cn_obit(r, x):
    """纯中文讣告正文。"""
    bio = build_cn_bio(r, x)
    return bio

def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js','data/deaths.js','data/obits.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-cnfix-{ts}')

    pmap = parse_map()
    slugs = set(pmap)

    # ---- archive ----
    at = open(f'{BASE}/archive-data/2026.js', encoding='utf-8').read()
    arr, _ = json.JSONDecoder().raw_decode(at[at.index('['):])
    fixed = 0
    bio_by_id = {}
    for r in arr:
        if '相关生平：' not in (r.get('bio') or ''):
            continue
        s = slug_of(r['id'], slugs)
        if not s: continue
        nb = build_cn_bio(r, pmap[s])
        r['bio'] = nb
        bio_by_id[r['id']] = nb
        fixed += 1
    open(f'{BASE}/archive-data/2026.js', 'w', encoding='utf-8').write(
        '// 2026 年逝世人物（中文生平已去除英文混排；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'archive bio 修复: {fixed}')

    # ---- deaths.js（按 id 同步 bio）----
    dt = open(f'{BASE}/data/deaths.js', encoding='utf-8').read()
    dd, _ = json.JSONDecoder().raw_decode(dt[dt.index('{'):])
    cols = dd['cols']; ci = {c: i for i, c in enumerate(cols)}
    bi = ci['bio']
    sync = 0
    for row in dd['rows']:
        if row[0] in bio_by_id:
            row[bi] = bio_by_id[row[0]]
            sync += 1
    open(f'{BASE}/data/deaths.js', 'w', encoding='utf-8').write(
        'window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'deaths bio 同步: {sync}')

    # ---- obits 的 textCN / text ----
    ot = open(f'{BASE}/data/obits.js', encoding='utf-8').read()
    od, _ = json.JSONDecoder().raw_decode(ot[ot.index('{'):])
    ofix = 0
    for rid in bio_by_id:
        if rid in od:
            cn = build_cn_obit(next(r for r in arr if r['id']==rid), pmap[slug_of(rid, slugs)])
            od[rid]['textCN'] = cn
            od[rid]['text'] = cn
            ofix += 1
    open(f'{BASE}/data/obits.js', 'w', encoding='utf-8').write(
        'window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'obits textCN 修复: {ofix}')

    # ---- 校验：中文 bio/讣告不再含整句英文 ----
    bad_bio = [r['id'] for r in arr if re.search(r'(?:[A-Za-z]+\s+){6,}', r.get('bio') or '')]
    bad_ob = [k for k in bio_by_id if re.search(r'(?:[A-Za-z]+\s+){6,}', od.get(k, {}).get('textCN') or '')]
    print(f'校验：bio 残留整句英文 {len(bad_bio)}，讣告残留 {len(bad_ob)}')

if __name__ == '__main__':
    main()
