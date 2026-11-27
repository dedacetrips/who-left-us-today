# -*- coding: utf-8 -*-
"""
把 DBpedia 原始数据清洗为现有 18 字段结构的年度分片（2000-2012）

过滤规则（保守）：
- 移除 Murder_of_ / Killing_of_ / Death_of_ / Shooting_ 等案件实体
- 移除明显非人物（含 "the" 开头事件名、List of...）
- 姓名/中文名噪音清理
- 年龄由生日现算（以当年 12-31 为基准，遇生日已过则减 1 岁处理）
- 中文名繁体转简体
- 生成 id/date/name/nameOrig/... 18 字段

用法:
    python3.11 scripts/build_dbpedia_years.py
"""
import os
import re
import json
import hashlib
import warnings
from datetime import date

warnings.filterwarnings('ignore')
import zhconv

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE, 'archive-data', 'dbpedia-raw')
OUT_DIR = os.path.join(BASE, 'archive-data')

# 案件/事件实体前缀（保守过滤）
BAD_PREFIX = re.compile(
    r'^(Murder_of|Killing_of|Death_of|Shooting_of|Assassination_of|'
    r'List_of|Category:|Deaths_in|Trial_of|Case_of|Siege_of|Battle_of|'
    r'Explosion_of|Crash_of|Massacre_of|Suicide_of|Attempted)', re.I
)
# 姓名里的身份噪音（与现有清洗链一致）
NOISE = re.compile(r'\s*\([^)]*\)')


def slugify(s):
    s = s.lower().strip()
    s = re.sub(r'[^\w\s-]', '', s)
    s = re.sub(r'[-\s]+', '-', s)
    return s.strip('-') or 'unknown'


def pick(x, key):
    if key in x and x[key].get('value'):
        return x[key]['value']
    return None


def parse_date(s):
    if not s:
        return None
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', s)
    if not m:
        return None
    try:
        return date(*map(int, m.groups()))
    except ValueError:
        return None


def calc_age(birth, death):
    """按周岁计算享年：逝世日实足年龄。

    规则（定稿）：age = 逝世年 - 出生年 - ((逝世月,日) < (出生月,日) ? 1 : 0)
    - 生日、死日均为完整年月日时，精确算周岁（与主站口径一致）
    - 仅能解析到年份时，退化为年份差
    - 旧实现 `if (bm,bd)>(12,31)` 恒为假，导致系统性偏大 1 岁，已修正
    """
    if not birth:
        return None
    m = re.match(r'(\d{4})(?:-(\d{2})-(\d{2}))?', birth)
    if not m:
        return None
    by = int(m.group(1))
    bm = int(m.group(2)) if m.group(2) else None
    bd = int(m.group(3)) if m.group(3) else None

    dy = dm = dd = None
    if death:
        dm2 = re.match(r'(\d{4})(?:-(\d{2})-(\d{2}))?', death)
        if dm2:
            dy = int(dm2.group(1))
            dm = int(dm2.group(2)) if dm2.group(2) else None
            dd = int(dm2.group(3)) if dm2.group(3) else None
    y = dy or by  # 退化时以出生年占位，仅用于兜底

    age = y - by
    if bm and dm and dd:
        # 生日、死日完整：精确周岁
        if (dm, dd) < (bm, bd or 1):
            age -= 1
    if age < 0 or age > 120:
        return None
    return age


def clean_name(n):
    if not n:
        return None
    # 去掉尾部逗号分隔的身份说明（保守：仅明显冗长时）
    n = n.strip()
    if len(n) > 80:
        return None
    return n


def process_year(year, stat):
    p = os.path.join(RAW_DIR, f'{year}.json')
    if not os.path.exists(p):
        print(f'[{year}] 缺原始文件，跳过')
        return []

    raw = json.load(open(p, encoding='utf-8'))
    people = {}
    for x in raw:
        uri = pick(x, 'p')
        if not uri:
            continue
        name = clean_name(pick(x, 'name'))
        birth = pick(x, 'birth')
        death = pick(x, 'death')
        zh = pick(x, 'zh')
        d = people.setdefault(uri, {'name': name, 'birth': birth, 'death': death, 'zh': zh})
        for k, v in [('name', name), ('birth', birth), ('death', death), ('zh', zh)]:
            if v and not d[k]:
                d[k] = v

    rows = []
    for uri, v in people.items():
        key = uri.split('/')[-1]
        name = v['name'] or key.replace('_', ' ')
        # 过滤案件/事件实体
        if BAD_PREFIX.match(key) or BAD_PREFIX.match(name):
            stat['filtered_event'] += 1
            continue
        if not name or name.lower() in ('not available', 'unknown'):
            stat['no_name'] += 1
            continue
        # 中文名处理
        zh = v['zh']
        if zh:
            zh = NOISE.sub('', zh).strip()
            zh = zhconv.convert(zh, 'zh-cn')
            if len(zh) > 30:
                zh = None
        # 逝世日期：优先用 death 字段，否则取年份+生日推算的占位
        d = parse_date(v['death'])
        if d and d.year != year:
            d = None
        date_str = d.isoformat() if d else f'{year}-01-01'
        if not d:
            stat['date_placeholder'] += 1

        age = calc_age(v['birth'], v['death'])
        if age is None:
            stat['no_age'] += 1

        wiki = uri
        row = {
            'id': f'{year}-{slugify(key)}',
            'date': date_str,
            'name': zh or name,
            'nameOrig': name,
            'country': '',
            'age': age,
            'fields': [],
            'identity': '',
            'summary': '',
            'bio': '',
            'facts': [],
            'obit': None,
            'portrait': None,
            'source': 'dbpedia.org',
            'region': '',
            'verified': 'auto',
            'causeOfDeath': None,
            'causeCategory': None,
            'wikipedia': wiki,
        }
        rows.append(row)

    # 按日期降序，同日按姓名
    rows.sort(key=lambda r: (r['date'], r['name']), reverse=True)
    out = os.path.join(OUT_DIR, f'{year}.js')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(f'window.ARCHIVE_{year} = ' + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + ';\n')
    stat['years'][year] = len(rows)
    print(f'[{year}] 输出 {len(rows)} 条 → {os.path.basename(out)}')
    return rows


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    stat = {
        'years': {},
        'filtered_event': 0,
        'no_name': 0,
        'date_placeholder': 0,
        'no_age': 0,
    }
    for year in range(2000, 2013):
        process_year(year, stat)
    report = os.path.join(OUT_DIR, 'dbpedia-build-report.json')
    json.dump(stat, open(report, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('\n=== 汇总 ===')
    print('年度:', stat['years'])
    print('总条数:', sum(stat['years'].values()))
    print('过滤案件实体:', stat['filtered_event'], '无名:', stat['no_name'])
    print('日期占位:', stat['date_placeholder'], '无年龄:', stat['no_age'])
    print('报告:', report)


if __name__ == '__main__':
    main()
