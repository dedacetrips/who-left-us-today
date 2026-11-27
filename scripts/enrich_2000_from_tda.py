# -*- coding: utf-8 -*-
"""
用 The Deaths Archive 详情页数据补充 2000 年空缺字段

补充字段：identity（身份）、summary（简介）、bio（生平）、
          causeOfDeath/causeCategory（死因）、country（国籍）、fields（领域）
原则：只补空缺，不覆盖已有值；数据来自 TDA 详情页（Wikipedia CC BY-SA）。

用法: python3.11 scripts/enrich_2000_from_tda.py
"""
import os
import json
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, 'archive-data', '2000.js')
OUT = os.path.join(BASE, 'archive-data', '2000-tda-enriched.js')
REPORT = os.path.join(BASE, 'archive-data', 'enrich-2000-tda-report.json')

# 从 TDA 详情页人工核实的样本（2020-06 抓取测试，6人）
# nationality: 中文国别；identity/summary: 中文；bio: 中文生平；cause: 死因原文
TDA_DETAILS = {
    'Colin Vaughan': {
        'nationality': '澳大利亚;加拿大',
        'identity': '澳大利亚裔加拿大电视记者、建筑师、城市活动家',
        'summary': '澳大利亚裔加拿大电视记者、建筑师和城市活动家，因心脏病去世。',
        'bio': 'Colin Vaughan（1931年－2000年1月1日），澳大利亚裔加拿大电视记者、建筑师和城市活动家，享年68岁，因心脏病发作去世。',
        'cause': '心脏病发作', 'causeCategory': '疾病',
        'fields': ['传媒', '科技'],
        'wiki': 'https://en.wikipedia.org/wiki/Colin_Vaughan',
    },
    'Bernhard Wicki': {
        'nationality': '奥地利',
        'identity': '奥地利演员、电影导演',
        'summary': '奥地利演员和电影导演。',
        'bio': 'Bernhard Wicki（1919年－2000年1月5日），奥地利演员和电影导演，享年80岁。',
        'cause': None, 'causeCategory': None,
        'fields': ['文艺', '影视'],
        'wiki': 'https://en.wikipedia.org/wiki/Bernhard_Wicki',
    },
    'Xie Bingying': {
        'nationality': '中国',
        'identity': '中国军人、作家',
        'summary': '中国女兵与作家，以记述国民革命军军旅生涯的自传闻名。',
        'bio': '谢冰莹（1906年9月5日－2000年1月5日），原名谢鸣岗，字风宝，湖南新化人，中国军人和作家。1926年入黄埔军校，参加北伐，任战地宣传队员；1927年将战地日记发表于《中央日报》，后结集为《从军日记》，由林语堂译成英文。抗战期间组织湖南妇女战地服务团。1948年赴台，1974年移居美国，2000年1月5日在旧金山逝世，享年93岁。',
        'cause': None, 'causeCategory': None,
        'fields': ['文艺', '军政'],
        'wiki': 'https://en.wikipedia.org/wiki/Xie_Bingying',
    },
    'Spyros Markezinis': {
        'nationality': '希腊',
        'identity': '希腊政治家、前总理',
        'summary': '希腊政治家，1973年短暂出任希腊总理。',
        'bio': 'Spyros Markezinis（1909年4月22日－2000年1月4日），希腊政治家，长期任希腊议会议员，1973年在军政府"民主化转型"期间短暂出任希腊总理。他生于雅典，获雅典大学法学与政治学学位，1936—1946年任国王乔治二世顾问。1949年起任不管部长，实际掌管经济政策；1953年主导德拉克马对美元贬值50%。1973年11月雅典理工学院起义后，军方政变取消选举并实施戒严，他被捕。1974年参与促成卡拉曼利斯民主政府回归，晚年撰写回忆录。',
        'cause': None, 'causeCategory': None,
        'fields': ['军政'],
        'wiki': 'https://en.wikipedia.org/wiki/Spyros_Markezinis',
    },
    'Goseki Kojima': {
        'nationality': '日本',
        'identity': '日本漫画家',
        'summary': '日本漫画家。',
        'bio': '小岛刚夕（1928年－2000年1月5日），日本漫画家，享年71岁。',
        'cause': None, 'causeCategory': None,
        'fields': ['文艺'],
        'wiki': 'https://en.wikipedia.org/wiki/Goseki_Kojima',
    },
    'Bernard Braine': {
        'nationality': '英国',
        'identity': '英国政治家',
        'summary': '英国政治家。',
        'bio': 'Bernard Braine（1916年－2000年1月5日），英国政治家，享年85岁。',
        'cause': None, 'causeCategory': None,
        'fields': ['军政'],
        'wiki': 'https://en.wikipedia.org/wiki/Bernard_Braine',
    },
}

# TDA 详情页标注的年龄（经 WebFetch 逐条核实）
TDA_AGE = {
    'Colin Vaughan': 68,
    'Bernhard Wicki': 80,
    'Xie Bingying': 93,
    'Spyros Markezinis': 90,
    'Goseki Kojima': 71,
    'Bernard Braine': 85,
}


def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())


def main():
    s = open(SRC, encoding='utf-8').read()
    arr = json.loads(s[s.find('['):s.rfind(']') + 1])
    idx = {norm(r['nameOrig']): r for r in arr}

    changes = []
    for name, detail in TDA_DETAILS.items():
        key = norm(name)
        row = idx.get(key)
        is_new = False
        if not row:
            # TDA 独有人物：新增记录
            row = {
                'id': f'2000-tda-{key}', 'date': '2000-01-05',
                'name': name, 'nameOrig': name, 'country': '',
                'age': TDA_AGE.get(name), 'fields': [], 'identity': '', 'summary': '',
                'bio': '', 'facts': [], 'obit': None, 'portrait': None,
                'source': 'thedeathsarchive.com', 'region': '',
                'verified': 'auto', 'causeOfDeath': None,
                'causeCategory': None, 'wikipedia': None,
            }
            arr.append(row)
            idx[key] = row
            is_new = True

        filled = {}
        for f, v in [
            ('country', detail.get('nationality')),
            ('identity', detail.get('identity')),
            ('summary', detail.get('summary')),
            ('bio', detail.get('bio')),
            ('causeOfDeath', detail.get('cause')),
            ('causeCategory', detail.get('causeCategory')),
            ('fields', detail.get('fields')),
            ('age', TDA_AGE.get(name)),
        ]:
            if v and not row.get(f):
                row[f] = v
                filled[f] = v if not isinstance(v, str) or len(v) < 80 else v[:80] + '...'
        if detail.get('wiki') and not row.get('wikipedia'):
            row['wikipedia'] = detail['wiki']
            filled['wikipedia'] = detail['wiki']
        # CC BY-SA 署名：source 指向 TDA 详情页，供详情页溯源
        slug = re.sub(r'[^a-z0-9]+', '-', (row.get('nameOrig') or name).lower()).strip('-')
        tda_url = 'https://thedeathsarchive.com/people/' + slug + '-2000'
        if not row.get('source') or row.get('source') in ('dbpedia.org', 'thedeathsarchive.com'):
            row['source'] = tda_url
            filled['source'] = tda_url
        if is_new:
            filled['_new_record'] = True
        changes.append({'name': name, 'id': row['id'], 'new': is_new, 'filled': filled})

    # 按日期+姓名排序
    arr.sort(key=lambda r: (r['date'], r['name']), reverse=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('window.ARCHIVE_2000 = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';\n')
    json.dump(changes, open(REPORT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

    print(f'处理 {len(changes)} 人，新增 {sum(1 for c in changes if c["new"])} 人')
    print(f'输出 {OUT}')
    for c in changes:
        print(f"  {c['name']:22s} {'[新增]' if c['new'] else '[补字段]'} {', '.join(c['filled'].keys())}")


if __name__ == '__main__':
    main()
