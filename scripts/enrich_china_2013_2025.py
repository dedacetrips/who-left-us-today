# -*- coding: utf-8 -*-
"""
2013-2025 中国籍人员信息层全量补全
- identity 中文化（职业·领域复合风格，来自 identity-cn-map.json）
- name 中文名补全（name 非中文且 DBpedia 年份池命中，去括号/繁转简）
- wikipedia 链接补全（空值且 DBpedia 池命中 resource）
- 死因：DBpedia 年份池无此字段，不臆造

规则：
- 只补空缺，不覆盖已有值（除 identity 中文化是整体替换）
- 台港澳写法规范、繁体转简体
- source 保持原值不动
- 备份在 archive-data/china-backup-2013-2025/

用法:
    python3.11 scripts/enrich_china_2013_2025.py [--dry-run]
"""
import os, re, json, sys, urllib.parse
import zhconv

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
BACKUP = os.path.join(AD, 'china-backup-2013-2025')
DBP = os.path.join(AD, 'dbpedia-china-2013-2025')
HAN = re.compile(r'[\u4e00-\u9fff]')


def load(path):
    t = open(path, encoding='utf-8').read()
    return json.loads(t[t.find('['):t.rfind(']') + 1])


def save(path, rows):
    js = '// 年份逝世人物（全量，字段结构与线上精选表一致）\nwindow.ARCHIVE_%s = %s;\n' % (
        os.path.basename(path).split('.')[0],
        json.dumps(rows, ensure_ascii=False, separators=(',', ':'))
    )
    open(path, 'w', encoding='utf-8').write(js)


def norm(s):
    s = urllib.parse.unquote(s or '').lower()
    return re.sub(r'[^a-z0-9]', '', s)


def clean_zh(zh):
    """清洗 DBpedia 中文 label：去括号消歧义、繁转简、去空白。"""
    if not zh:
        return ''
    zh = zh.split('(')[0].split('（')[0].strip()   # 去 '杨洁 (导演)' 的括号部分
    zh = zh.replace('\u00a0', '').strip()
    zh = zhconv.convert(zh, 'zh-cn')
    return zh


def build_dbpedia_pool():
    """按年份池建立 norm -> {zh, res}"""
    pool = {}
    for y in range(2013, 2026):
        p = os.path.join(DBP, f'{y}.json')
        if not os.path.exists(p):
            continue
        for d in json.load(open(p, encoding='utf-8')):
            for k in (d.get('res', ''), d.get('name', '')):
                kk = norm(k)
                if kk and d.get('zh'):
                    pool.setdefault(kk, {'zh': d['zh'], 'res': d.get('res', '')})
    return pool


def find_row(row, pool):
    for k in (norm(row.get('nameOrig')), norm(row.get('name'))):
        if k in pool:
            return pool[k]
    return None


def main():
    dry = '--dry-run' in sys.argv
    idmap = json.load(open(os.path.join(AD, 'identity-cn-map.json'), encoding='utf-8'))
    pool = build_dbpedia_pool()

    report = {}
    grand = {'total': 0, 'identity': 0, 'name': 0, 'wiki': 0}

    for y in range(2013, 2026):
        rows = load(os.path.join(BACKUP, f'{y}.js'))
        yr = {'total': 0, 'identity': 0, 'name': 0, 'wiki': 0, 'items': []}
        for r in rows:
            if r.get('country') != '中国':
                continue
            yr['total'] += 1
            ch = {'name': r.get('name'), 'id': r.get('id')}

            # 1. identity 中文化
            en = r.get('identity') or ''
            if en and en in idmap and idmap[en] != en:
                r['identity'] = idmap[en]
                yr['identity'] += 1
                ch['identity'] = idmap[en]

            # 2. name 中文名补全
            if not HAN.search(r.get('name') or ''):
                f = find_row(r, pool)
                if f:
                    zh = clean_zh(f['zh'])
                    if zh and HAN.search(zh):
                        orig = r.get('name')
                        if not r.get('nameOrig') or r.get('nameOrig') == orig:
                            r['nameOrig'] = orig
                        r['name'] = zh
                        yr['name'] += 1
                        ch['name'] = zh

            # 3. wikipedia 链接补全
            if not r.get('wikipedia'):
                f = find_row(r, pool)
                if f and f.get('res'):
                    wiki = 'https://en.wikipedia.org/wiki/' + f['res']
                    r['wikipedia'] = wiki
                    yr['wiki'] += 1
                    ch['wikipedia'] = wiki

            if len(ch) > 2:
                yr['items'].append(ch)

        report[str(y)] = yr
        for k in grand:
            grand[k] += yr[k]
        if not dry:
            save(os.path.join(AD, f'{y}.js'), rows)
        print(f'{y}: 中国籍{yr["total"]:3d}  identity中文化{yr["identity"]:3d}  '
              f'中文名{yr["name"]:2d}  维基链接{yr["wiki"]:3d}')

    report['_grand'] = grand
    rp = os.path.join(AD, 'china-enrich-report.json')
    json.dump(report, open(rp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'\n合计: {grand}')
    print(f'报告: {rp}')
    if dry:
        print('[DRY-RUN] 未写回')


if __name__ == '__main__':
    main()
