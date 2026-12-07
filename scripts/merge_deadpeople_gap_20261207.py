#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""将 dead-people 缺口 196 条人物写入全站数据。

数据源：archive-data/dp_missing_parsed_20261207.json（已按 /tmp/dp_missing_final.json 过滤）
写入：
  archive-data/2026.js        （档案全表，summary=英文 / summaryCN=中文）
  data/deaths.js              （首页全表，summary=中文 / summaryEn=英文）
  data/deaths-preview.js      （首屏前 50）
  data/deaths-rest.js         （后台分片）
  archive-data/archive-index.js（统计）
  data/obits.js               （讣告库）

字段中英约定见项目历史；本脚本遵循 merge_jiang_yiwei_20261206.py 的写法。
"""
import json, re, sys, shutil, datetime
sys.path.insert(0, '/workspace/memento-web/scripts')
from transliterate import transliterate

BASE = '/workspace/memento-web'
FINAL = json.load(open('/tmp/dp_missing_final.json', encoding='utf-8'))
FINAL_SLUGS = {x['slug'] for x in FINAL}
PARSED = [x for x in json.load(open(f'{BASE}/archive-data/dp_missing_parsed_20261207.json', encoding='utf-8'))
          if x['slug'] in FINAL_SLUGS]

# 领域映射：dead-people 解析领域 -> 站点领域
FIELD_MAP = {'文艺': '文艺', '体育': '体育', '政治': '军政', '科技': '科技',
             '商业': '商业', '其他': '其他'}

# 国家中文 -> 英文（identity 用）
NAT_EN = {'美国':'American','英国':'British','法国':'French','德国':'German','意大利':'Italian',
 '印度':'Indian','俄罗斯':'Russian','加拿大':'Canadian','澳大利亚':'Australian','日本':'Japanese',
 '中国':'Chinese','西班牙':'Spanish','葡萄牙':'Portuguese','荷兰':'Dutch','瑞士':'Swiss',
 '瑞典':'Swedish','挪威':'Norwegian','丹麦':'Danish','芬兰':'Finnish','波兰':'Polish',
 '奥地利':'Austrian','比利时':'Belgian','希腊':'Greek','爱尔兰':'Irish','新西兰':'New Zealand',
 '巴西':'Brazilian','阿根廷':'Argentinian','墨西哥':'Mexican','南非':'South African',
 '韩国':'South Korean','朝鲜':'North Korean','以色列':'Israeli','土耳其':'Turkish',
 '埃及':'Egyptian','尼日利亚':'Nigerian','肯尼亚':'Kenyan','乌克兰':'Ukrainian',
 '匈牙利':'Hungarian','捷克':'Czech','斯洛伐克':'Slovak','罗马尼亚':'Romanian','保加利亚':'Bulgarian',
 '塞尔维亚':'Serbian','克罗地亚':'Croatian','斯洛文尼亚':'Slovenian','波黑':'Bosnian',
 '智利':'Chilean','秘鲁':'Peruvian','哥伦比亚':'Colombian','委内瑞拉':'Venezuelan',
 '乌拉圭':'Uruguayan','古巴':'Cuban','牙买加':'Jamaican','泰国':'Thai','越南':'Vietnamese',
 '菲律宾':'Filipino','印度尼西亚':'Indonesian','马来西亚':'Malaysian','新加坡':'Singaporean',
 '巴基斯坦':'Pakistani','孟加拉国':'Bangladeshi','斯里兰卡':'Sri Lankan','尼泊尔':'Nepalese',
 '伊朗':'Iranian','伊拉克':'Iraqi','沙特':'Saudi','阿联酋':'Emirati','也门':'Yemeni',
 '黎巴嫩':'Lebanese','叙利亚':'Syrian','约旦':'Jordanian','科威特':'Kuwaiti',
 '卡塔尔':'Qatari','阿曼':'Omani','突尼斯':'Tunisian','摩洛哥':'Moroccan','阿尔及利亚':'Algerian',
 '苏丹':'Sudanese','埃塞俄比亚':'Ethiopian','坦桑尼亚':'Tanzanian','乌干达':'Ugandan',
 '加纳':'Ghanaian','塞内加尔':'Senegalese','赞比亚':'Zambian','津巴布韦':'Zimbabwean',
 '哈萨克斯坦':'Kazakh','乌兹别克斯坦':'Uzbek','格鲁吉亚':'Georgian','亚美尼亚':'Armenian',
 '阿塞拜疆':'Azerbaijani','立陶宛':'Lithuanian','拉脱维亚':'Latvian','爱沙尼亚':'Estonian',
 '冰岛':'Icelandic','卢森堡':'Luxembourgish','马耳他':'Maltese','塞浦路斯':'Cypriot',
 '斐济':'Fijian','巴布亚新几内亚':'Papua New Guinean','蒙古':'Mongolian','缅甸':'Burmese',
 '危地马拉':'Guatemalan','多米尼加':'Dominican','巴拿马':'Panamanian','哥斯达黎加':'Costa Rican',
 '洪都拉斯':'Honduran','萨尔瓦多':'Salvadoran','玻利维亚':'Bolivian','厄瓜多尔':'Ecuadorian',
 '巴拉圭':'Paraguayan','牙买加':'Jamaican','海地':'Haitian','牙买加':'Jamaican',
}

def nat_en(cn):
    if not cn: return ''
    # 处理多国别 "美国;英国"
    parts = [p.strip() for p in re.split(r'[;；/]', cn) if p.strip()]
    return '/'.join(NAT_EN.get(p, p) for p in parts)

MONTHS = {'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,'July':7,
          'August':8,'September':9,'October':10,'November':11,'December':12}

def infer_date(x):
    """从正文补全缺失的死亡日期（形如 died on May 1, 2026 / died June 1, 2026）。"""
    if x.get('date'): return x['date']
    text = ' '.join(x.get('paras', []))
    m = re.search(r'(?:died|dead|passed away)\s+(?:on\s+)?((?:January|February|March|April|May|June|'
                  r'July|August|September|October|November|December)\s+\d{1,2},?\s+2026)', text, re.I)
    if m:
        dm = re.search(r'(\w+)\s+(\d{1,2}),?\s+2026', m.group(1), re.I)
        if dm and dm.group(1).capitalize() in MONTHS:
            mo = MONTHS[dm.group(1).capitalize()]
            return f'2026-{mo:02d}-{int(dm.group(2)):02d}'
    # 兜底：正文出现 (1946-2026) 或 died ... 2026，用 12-31 但标记
    return ''

def clean_name_en(s):
    """清理 name_en 头衔与年龄噪音。"""
    s = re.sub(r'^(?:Sir|Baron|Lord|Lady|Dame|Count|Countess|Dr\.?|Rev\.?|Professor|Prof\.?|General|Colonel|Captain|Admiral)\s+', '', str(s), flags=re.I)
    s = re.sub(r'\s*,?\s*(?:died|dead|death|aged|at age|passed away).*$', '', s, flags=re.I)
    return s.strip(' ,.:;')

def make_id(date, slug):
    d = (date or '').replace('-', '')[:8] or '20260101'
    return f'{d}-{slug}'

def para_text(paras, maxlen):
    """拼接 paras 为一段文本，截断到 maxlen。"""
    t = ' '.join(p.strip() for p in paras if p and p.strip())
    t = re.sub(r'\s+', ' ', t)
    if len(t) > maxlen:
        cut = t[:maxlen]
        p = cut.rfind('. ')
        return (cut[:p+1] if p > maxlen*0.6 else cut).strip()
    return t

def build_summary_en(x):
    """英文摘要：优先选含 known for / best known / served / was a ... 的描述句。"""
    paras = x.get('paras', [])
    name = clean_name_en(x.get('name_en') or '')
    candidates = []
    for p in paras:
        s = p.strip()
        low = s.lower()
        if 'cause of death' in low or 'place of death' in low or 'employer:' in low:
            continue
        if not (35 < len(s) < 300):
            continue
        score = 0
        if re.search(r'\b(best known|known for|renowned|celebrated|notable)\b', low): score += 5
        if re.search(r'\b(served|founded|co-founded|authored|published|won|received|starred|led|headed)\b', low): score += 3
        if re.match(r'^(He|She|They)\s+(was|were)\s+(an?|the)\b', s): score += 2
        if re.match(r'^' + re.escape(name) + r',', s): score += 2
        if re.match(r'^Born\b', s): score -= 3
        if re.match(r'^He was \d+\.', s): score -= 2
        candidates.append((score, s))
    if candidates:
        best = max(candidates, key=lambda c: c[0])
        s = best[1]
        # 限定长度
        if len(s) > 280:
            s = s[:277].rsplit('. ', 1)[0] + '.'
        return s if s.endswith('.') else s + '.'
    return para_text(paras, 180)

def build_bio_en(x):
    return para_text(x.get('paras', []), 1400)

def build_facts_en(x):
    """从 paras 提取要点句（最多 6 条）。"""
    out = []
    kv = x.get('kv', {}) or {}
    born = kv.get('Born', '')
    if born and len(born) < 120:
        out.append('Born ' + re.sub(r'^\(', '', born).strip())
    for p in x.get('paras', []):
        s = p.strip()
        if 30 < len(s) < 240 and re.match(r'^(He|She|They|The|\w+ was|\w+ were|\w+ became|\w+ joined|\w+ founded|\w+ co-founded|\w+ served|\w+ won|\w+ received|\w+ authored|\w+ published|\w+ starred)', s):
            if s not in out:
                out.append(s if s.endswith('.') else s + '.')
        if len(out) >= 6: break
    if not out:
        out.append(para_text(x.get('paras', []), 200))
    return out[:6]

def build_summary_cn(x, name_cn, occ_cn, age, date):
    """中文摘要：基于职业与死讯的简洁概括。"""
    d = cn_date(date)
    country = x.get('country_cn') or ''
    occ = '、'.join(occ_cn[:2]) if occ_cn else '公众人物'
    age_s = f'，享年 {age} 岁' if age else ''
    return f'{country}{occ} {name_cn}于 {d} 逝世{age_s}。'

def cn_date(date):
    d = (date or '').replace('-', '年', 1)
    return re.sub(r'-(\d+)$', r'月\1日', d) if '-' in d else d

def extract_born_cn(x):
    """从 Born 字段提取中文出生日期/地点。"""
    born = (x.get('kv', {}) or {}).get('Born', '')
    if not born: return ''
    born = re.sub(r'^\(', '', born).strip()
    # (1943-10-06)October 6, 1943Bern. -> 取日期部分
    m = re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s*\d{4}', born)
    if m:
        ds = m.group(0).replace(',', '')
        dm = re.search(r'(\w+)\s+(\d{1,2})\s+(\d{4})', ds)
        if dm and dm.group(1) in MONTHS:
            return f'{dm.group(3)} 年 {MONTHS[dm.group(1)]} 月 {dm.group(2)} 日'
    m2 = re.search(r'(\d{4})-(\d{2})-(\d{2})', born)
    if m2:
        return f'{m2.group(1)} 年 {int(m2.group(2))} 月 {int(m2.group(3))} 日'
    return ''

def build_bio_cn(x, name_cn, name_en, occ_cn, age, date, summary_cn):
    """中文生平：中文概述 + 出生信息 + 职业 + 卒讯；英文原名与关键句附后保留信息。"""
    d = cn_date(date)
    country = x.get('country_cn') or ''
    occ = '、'.join(occ_cn[:3]) if occ_cn else '公众人物'
    parts = [f'{name_cn}（{name_en}），{country}{occ}，于 {d} 逝世' + (f'，享年 {age} 岁' if age else '') + '。']
    born = extract_born_cn(x)
    if born:
        parts.append(f'{name_cn}生于 {born}。')
    # 摘要英文原句作为信息补充（带中文引导）
    sum_en = build_summary_en(x)
    if sum_en and sum_en not in parts:
        parts.append('相关生平：' + sum_en)
    return '\n\n'.join(parts)

def build_facts_cn(x, facts_en, occ_cn):
    """中文要点：优先职业/出生/卒年，其余保留英文原句。"""
    out = []
    if occ_cn: out.append('职业：' + '、'.join(occ_cn[:3]))
    kv = x.get('kv', {}) or {}
    born = kv.get('Born', '')
    if born and len(born) < 120:
        out.append('出生：' + re.sub(r'^\(', '', born).strip())
    for f in facts_en:
        if f not in out and len(f) < 160:
            out.append(f)
        if len(out) >= 6: break
    return out[:6]

def build_identity_cn(x, occ_cn):
    country = x.get('country_cn') or ''
    return country + ('、'.join(occ_cn[:3]) if occ_cn else '公众人物')

def build_identity_en(x, occ_en):
    country = nat_en(x.get('country_cn', ''))
    occ = occ_en or 'public figure'
    return (country + ' ' + occ).strip() if country else occ

def build_obit(x, name_cn, name_en, country, occ_cn, age, date, summary_en, bio_en):
    """讣告：level/source/textCN/textEn/text。"""
    d = cn_date(date)
    occ = '、'.join(occ_cn[:2]) if occ_cn else '公众人物'
    age_s = f'，享年 {age} 岁' if age else ''
    cn = (f'{name_cn}（{name_en}），{country}{occ}，于 {d} 逝世{age_s}。\n\n'
          + summary_en + '\n\n' + bio_en[:600])
    en = (f'{name_en}, a {nat_en(country) or ""} {x.get("occupations_en","public figure")}, died on {date}'
          + (f', aged {age}' if age else '') + '.\n\n' + summary_en + '\n\n' + bio_en[:900])
    return {
        'level': '资料汇编·媒体节选',
        'source': f'dead-people.com（{date}）',
        'textCN': cn.strip(),
        'textEn': en.strip(),
        'text': cn.strip(),
    }

def main():
    print(f'待写入 {len(PARSED)} 条')
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
              'archive-data/archive-index.js','data/obits.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-dpgap-{ts}')

    # ---- 构建新记录 ----
    archive_new, home_new, obits_new = [], [], []
    for x in PARSED:
        slug = x['slug']
        name_en = clean_name_en(x.get('name_en') or slug.replace('-', ' '))
        name_cn = transliterate(name_en)
        date = infer_date(x)
        x['date'] = date  # 供下游 build_* 使用
        age = x.get('age')
        country = x.get('country_cn') or ''
        occ_cn = x.get('occupations_cn') or []
        occ_en = re.sub(r'[.。]+$', '', str(x.get('occupations_en') or '')).strip()
        fields = [FIELD_MAP.get(f, f) for f in x.get('fields', [])] or ['其他']
        ident_cn = build_identity_cn(x, occ_cn)
        ident_en = build_identity_en(x, occ_en)
        sum_en = build_summary_en(x)
        bio_en = build_bio_en(x)
        facts_en = build_facts_en(x)
        sum_cn = build_summary_cn(x, name_cn, occ_cn, age, date)
        bio_cn = build_bio_cn(x, name_cn, name_en, occ_cn, age, date, sum_cn)
        facts_cn = build_facts_cn(x, facts_en, occ_cn)
        rid = make_id(date, slug)
        src = f'dead-people.com（{date}）'
        cause = x.get('cause_cn') or ''
        cause = '' if cause in ('未公开', 'Unknown', '') else cause

        # archive 记录：summary=英文 / summaryCN=中文
        archive_new.append({
            'id': rid, 'date': date, 'name': name_cn, 'nameOrig': name_en,
            'country': country, 'age': age, 'fields': fields,
            'identity': ident_cn, 'summaryCN': sum_cn, 'summary': sum_en,
            'bio': bio_cn, 'bioEn': bio_en, 'facts': facts_cn, 'factsEn': facts_en,
            'obit': True, 'portrait': None, 'source': src, 'region': country,
            'verified': True, 'causeOfDeath': cause, 'causeCategory': '',
            'wikipedia': x.get('url', ''), 'identityCN': ident_cn, 'identityEn': ident_en,
        })
        # 首页行：summary=中文 / summaryEn=英文
        home_new.append([
            rid, date, name_cn, name_en, country, age, fields, ident_cn, sum_cn,
            bio_cn, fact_cn_join(facts_cn), None, None, src, country, True,
            cause, '', x.get('url', ''), ident_en, sum_en, bio_en, fact_cn_join(facts_en),
        ])
        obits_new.append((rid, build_obit(x, name_cn, name_en, country, occ_cn, age, date, sum_en, bio_en)))

    # ---- 写 archive 2026 ----
    at = open(f'{BASE}/archive-data/2026.js', encoding='utf-8').read()
    arr, end = json.JSONDecoder().raw_decode(at[at.index('['):])
    existing = {r['id'] for r in arr}
    add_a = [r for r in archive_new if r['id'] not in existing]
    arr = add_a + arr  # 新记录置顶
    with open(f'{BASE}/archive-data/2026.js', 'w', encoding='utf-8') as f:
        f.write('// 2026 年逝世人物（dead-people 缺口批量补录 ' + ts + '；summary 英文化 + summaryCN 中文简介）\n')
        f.write('window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'archive 2026: {len(arr)} (+{len(add_a)})')

    # ---- 写 deaths.js（全表）----
    dt = open(f'{BASE}/data/deaths.js', encoding='utf-8').read()
    dd, _ = json.JSONDecoder().raw_decode(dt[dt.index('{'):])
    cols = dd['cols']
    existing_h = {r[0] for r in dd['rows']}
    add_h = [r for r in home_new if r[0] not in existing_h]
    dd['rows'] = add_h + dd['rows']
    with open(f'{BASE}/data/deaths.js', 'w', encoding='utf-8') as f:
        f.write('window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'deaths.js: {len(dd["rows"])} (+{len(add_h)})')

    # ---- 重建 preview / rest ----
    split_deaths(dd, cols)

    # ---- 写 obits ----
    ot = open(f'{BASE}/data/obits.js', encoding='utf-8').read()
    od, _ = json.JSONDecoder().raw_decode(ot[ot.index('{'):])
    add_o = 0
    for rid, ob in obits_new:
        if rid not in od:
            od[rid] = ob; add_o += 1
    with open(f'{BASE}/data/obits.js', 'w', encoding='utf-8') as f:
        f.write('window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'obits: {len(od)} (+{add_o})')

    # ---- 更新 index ----
    update_index(len(add_h), add_a)

    # ---- 校验 ----
    verify()

def fact_cn_join(items):
    return items if isinstance(items, list) else []

def split_deaths(dd, cols):
    rows = dd['rows']
    preview = rows[:50]
    rest = rows[50:]
    pv_js = 'window.DEATHS_PREVIEW = ' + json.dumps(
        {'cols': cols, 'rows': preview, 'meta': {'total': len(rows), 'count': len(preview)}},
        ensure_ascii=False, separators=(',', ':')) + ';\n'
    rs_js = 'window.DEATHS_REST = ' + json.dumps(
        {'cols': cols, 'rows': rest}, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(f'{BASE}/data/deaths-preview.js', 'w', encoding='utf-8').write(pv_js)
    open(f'{BASE}/data/deaths-rest.js', 'w', encoding='utf-8').write(rs_js)
    print(f'preview={len(preview)} rest={len(rest)} total={len(rows)}')

def update_index(add_n, add_rows):
    p = f'{BASE}/archive-data/archive-index.js'
    t = open(p, encoding='utf-8').read()
    idx, _ = json.JSONDecoder().raw_decode(t[t.index('{'):])
    idx['total'] = idx.get('total', 0) + add_n
    y = next(y for y in idx['years'] if y['year'] == '2026')
    y['count'] += add_n
    for r in add_rows:
        for fld in r.get('fields', []):
            y['fields'][fld] = y['fields'].get(fld, 0) + 1
        c = r.get('country') or ''
        if c and 'topCountries' in y:
            y['topCountries'][c] = y['topCountries'].get(c, 0) + 1
    open(p, 'w', encoding='utf-8').write('window.ARCHIVE_INDEX = ' + json.dumps(idx, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(f'index 2026 count={y["count"]} total={idx["total"]}')

def verify():
    dt = open(f'{BASE}/data/deaths.js', encoding='utf-8').read()
    dd, _ = json.JSONDecoder().raw_decode(dt[dt.index('{'):])
    pv = open(f'{BASE}/data/deaths-preview.js', encoding='utf-8').read()
    pd, _ = json.JSONDecoder().raw_decode(pv[pv.index('{'):])
    rs = open(f'{BASE}/data/deaths-rest.js', encoding='utf-8').read()
    rd, _ = json.JSONDecoder().raw_decode(rs[rs.index('{'):])
    print(f'校验 preview({len(pd["rows"])}) + rest({len(rd["rows"])}) = {len(pd["rows"])+len(rd["rows"])} / 全表 {len(dd["rows"])}')
    ids = [r[0] for r in dd['rows']]
    print('全表 id 唯一:', len(ids) == len(set(ids)))

if __name__ == '__main__':
    main()
