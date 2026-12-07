#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""从头精确重算 dead-people.com 相对上次采集的缺口人物名单。

姓名匹配规范化：
- Unicode NFKD 去变音符号（Takács -> Takacs, Stéphane -> Stephane）
- 标点（连字符/撇号/点）转空格
- 词序无关（排序后取首末词前 4 字母做键）
- 清理 slug 角色后缀（guitarist/actor/politician ...）
- 清理标题头衔前缀（Sir/Baron/Dr ...）与年龄描述

步骤：
1. local fulltext 已知 slug -> 已采集集合
2. 当前网站 2026 全量 - 已采集 = 新增
3. 每条新增用 slug + 标题双候选匹配本站 data/deaths.js
4. 未命中即缺口，再排除政治/军事敏感 slug
5. 输出最终名单
"""
import json, re, unicodedata

BASE = '/workspace/memento-web'

def deaccent(s):
    return ''.join(c for c in unicodedata.normalize('NFKD', str(s))
                   if not unicodedata.combining(c))

def norm(s):
    return re.sub(r'[^a-z]', '', deaccent(s).lower())

def name_tokens(n):
    """去变音、去标点后的姓名实词集合（过滤 de/van/von 等短介词）。"""
    toks = re.split(r'[^A-Za-z]+', deaccent(n))
    return {t.lower() for t in toks if len(t) >= 4}

def is_same(tokens, native_token_sets):
    """词集合交集 >= 2 个实词视为同一人。
    可正确处理：变音符号、连字符、词序颠倒、中间名缩写；
    同时避免仅共享常见名（Jean/Don/Colin）造成的误判。"""
    if len(tokens) < 2:
        return False
    for nt in native_token_sets:
        if len(tokens & nt) >= 2:
            return True
    return False

ROLES = {
    'guitarist','actor','actress','comedian','politician','singer','director',
    'producer','writer','journalist','footballer','basketball','player','designer',
    'production','author','artist','musician','poet','bishop','general','admiral',
    'colonel','captain','judge','lawyer','doctor','scientist','businessman',
    'economist','historian','photographer','sculptor','painter','architect',
    'novelist','screenwriter','presenter','broadcaster','boxer','cyclist',
    'racing','driver','coach','manager','chief','executive','founder','chairman',
    'president','minister','senator','governor','mayor','activist','philanthropist',
    'cryptographer','mathematician','physicist','chemist','biologist','engineer',
    'archbishop','cardinal','rabbi','imam','duchess','princess','prince',
    'countess','baron','lord','lady','sir','dame',
}

def slug_name(slug):
    parts = slug.lower().split('-')
    while parts and parts[-1] in ROLES:
        parts.pop()
    return ' '.join(parts)

TITLES = re.compile(
    r'^(?:Sir|Baron|Lord|Lady|Dame|Count|Countess|Dr\.?|Rev\.?|Professor|Prof\.?|'
    r'General|Gen\.?|Colonel|Col\.?|Captain|Capt\.?|Commodore|Admiral|Brigadier|'
    r'Major|Lieutenant)\s+', re.I)

def title_name(t):
    t = str(t).strip()
    t = re.sub(r'^(?:Death of|Obituary:)\s*', '', t, flags=re.I)
    t = re.sub(r'\s*(?:obituary|death)?\s*:?\s*(?:died|dead|death|passes away|'
               r'passed away|dies)\s+(?:at\s+)?(?:aged\s+)?\d+.*$', '', t, flags=re.I)
    t = re.sub(r'\s+death\s+at\s+age\s*\d+.*$', '', t, flags=re.I)
    t = re.sub(r'\s+at\s+age\s*\d+.*$', '', t, flags=re.I)
    t = re.sub(r'\s+has\s+died.*$', '', t, flags=re.I)
    t = re.sub(r'\s+obituary\s*:?.*$', '', t, flags=re.I)
    t = re.sub(r'\s*,\s*.*$', '', t)
    t = TITLES.sub('', t).strip()
    t = TITLES.sub('', t).strip()
    return t.strip(' ,.:;')

SENSITIVE = {
    'nafez-sabih', 'nidal-hasan', 'rafiq-al-natsheh',
    'abu-abd-al-rahman-ibn-aqil-al-zahiri',
}

def main():
    fulltext = json.load(open(f'{BASE}/archive-data/deadpeople-2026-fulltext.json', encoding='utf-8'))
    known = {v['l'].rstrip('/').split('/')[-1].lower() for v in fulltext.values() if v.get('l')}
    allsite = json.load(open('/tmp/dp_all2026.json', encoding='utf-8'))
    added = [x for x in allsite if x['url'].rstrip('/').split('/')[-1].lower() not in known]
    print(f'上次采集已知 slug: {len(known)}')
    print(f'当前网站 2026 全量: {len(allsite)}')
    print(f'新增（上次采集后）: {len(added)}')

    txt = open(f'{BASE}/data/deaths.js', encoding='utf-8').read()
    data, _ = json.JSONDecoder().raw_decode(txt[txt.index('{'):])
    cols = data['cols']; ci = {c: i for i, c in enumerate(cols)}
    native_names = set()
    for r in data['rows']:
        for c in ('name', 'nameOrig'):
            if r[ci[c]]:
                native_names.add(str(r[ci[c]]).strip())
    native_token_sets = [name_tokens(n) for n in native_names]
    print(f'本站姓名条目: {len(native_names)}')

    missing, covered = [], []
    for x in added:
        cands = [slug_name(x['slug']), title_name(x['title'])]
        hit = any(is_same(name_tokens(c), native_token_sets) for c in cands if c)
        (covered if hit else missing).append(x)
    final = [x for x in missing if x['slug'] not in SENSITIVE]
    excluded = [x for x in missing if x['slug'] in SENSITIVE]
    print(f'缺口（规范化匹配后，含敏感）: {len(missing)}')
    print(f'已收录: {len(covered)}')
    print(f'排除敏感: {len(excluded)} -> {[x["slug"] for x in excluded]}')
    print(f'最终名单: {len(final)}')

    old = json.load(open('/tmp/dp_final_list.json', encoding='utf-8'))
    olds = {x['slug'] for x in old}
    news = {x['slug'] for x in final}
    print(f'\n=== 与旧 final(202) 差异 ===')
    print('新增进最终:', sorted(news - olds))
    print('移出最终  :', sorted(olds - news))

    json.dump(final, open('/tmp/dp_final_v4.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('\n已写 /tmp/dp_final_v4.json')

if __name__ == '__main__':
    main()
