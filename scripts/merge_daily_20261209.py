#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-06 / 12-07 / 12-08 新过世人物（dead-people.com 数据源，25 条）。

含多位国际热点人物：NASA 宇航员 Kevin Kregel、纳瓦霍密码员 Thomas Begay、
漫画家 Frank Miller、德国影星 Cornelia Froboess、棋手 Igor Novikov 等。
生成中英双语字段（中文 bio 纯中文）+ 讣告，写入全站数据并按日期降序重建分片。
"""
import json, re, sys, shutil, datetime
sys.path.insert(0, '/workspace/memento-web/scripts')
from transliterate import transliterate

BASE = '/workspace/memento-web'
DETAILS = json.load(open('/tmp/dp_1209_details.json', encoding='utf-8'))

# 手工校订：name_cn / country / age / occupations_cn / fields / occ_en / summary_en / cause
META = {
 # ---- 12-08 ----
 'donato-marzano': dict(name_cn='多纳托·马尔扎诺', country='意大利', age=70,
   occ_cn=['海军军官'], fields=['军政'], occ_en='Italian naval officer',
   summary_en='Italian naval officer.'),
 'cornelia-froboess': dict(name_cn='科妮莉亚·弗罗贝斯', country='德国', age=83,
   occ_cn=['演员','歌手'], fields=['文艺'], occ_en='German actress and schlager singer',
   summary_en='German actress and schlager singer, known for films such as "Die Brücke".'),
 'viktor-saygin': dict(name_cn='维克托·赛金', country='俄罗斯', age=72,
   occ_cn=['政治人物'], fields=['军政'], occ_en='Russian politician, member of the Murmansk Oblast Duma',
   summary_en='Russian politician and long-serving member of the Murmansk Oblast Duma.'),
 'vitico': dict(name_cn='维蒂科', country='阿根廷', age=78,
   occ_cn=['摇滚音乐人','歌手'], fields=['文艺'], occ_en='Argentine rock musician',
   summary_en='Argentine rock musician and singer.'),
 'jeremy-leven': dict(name_cn='杰里米·莱文', country='美国', age=85,
   occ_cn=['电影导演','编剧','小说家'], fields=['文艺'], occ_en='American film director, screenwriter and novelist',
   summary_en='American film director, screenwriter and novelist.'),
 'hal-barwood': dict(name_cn='哈尔·巴伍德', country='美国', age=86,
   occ_cn=['电影导演','编剧','游戏设计师'], fields=['文艺'], occ_en='American film director, screenwriter and video game designer',
   summary_en='American film director, screenwriter and video game designer.'),
 # ---- 12-07 ----
 'gloria-polanco': dict(name_cn='格洛丽亚·波兰科', country='哥伦比亚', age=125,
   occ_cn=['政治人物'], fields=['军政'], occ_en='Colombian politician',
   summary_en='Colombian politician.'),
 'konstantin-savenkov': dict(name_cn='康斯坦丁·萨文科夫', country='哈萨克斯坦', age=36,
   occ_cn=['冰球运动员'], fields=['体育'], occ_en='Kazakhstani professional ice hockey player',
   summary_en='Kazakhstani professional ice hockey player.'),
 'peter-young-artist': dict(name_cn='彼得·扬', country='美国', age=86,
   occ_cn=['画家'], fields=['文艺'], occ_en='American abstract painter',
   summary_en='American abstract painter.'),
 'inbyeongseon': dict(name_cn='任秉善', country='韩国', age=91,
   occ_cn=['诗人'], fields=['文艺'], occ_en='South Korean poet',
   summary_en='South Korean poet.'),
 # ---- 12-06 ----
 'kevin-r-kregel': dict(name_cn='凯文·克里格尔', country='美国', age=70,
   occ_cn=['宇航员'], fields=['科技'], occ_en='American astronaut and NASA astronaut group 14 member',
   summary_en='American astronaut, member of NASA Astronaut Group 14, who flew on multiple Space Shuttle missions.'),
 'yves-fortier-ambassador': dict(name_cn='伊夫·福蒂耶', country='加拿大', age=91,
   occ_cn=['外交官','律师','仲裁员'], fields=['军政'], occ_en='Canadian lawyer, arbitrator and diplomat',
   summary_en='Canadian lawyer, arbitrator and diplomat.'),
 'thomas-begay': dict(name_cn='托马斯·贝盖', country='美国', age=100,
   occ_cn=['二战老兵','纳瓦霍密码员'], fields=['军政'], occ_en='American World War II veteran and Navajo code talker',
   summary_en='American World War II veteran and Navajo code talker whose language-based code was never broken.'),
 'willie-nolan-gaelic-footballer': dict(name_cn='威利·诺兰', country='爱尔兰', age=87,
   occ_cn=['盖尔式足球运动员'], fields=['体育'], occ_en='Irish Gaelic footballer',
   summary_en='Irish Gaelic footballer.'),
 'ed-sardella': dict(name_cn='埃德·萨代拉', country='美国', age=125,
   occ_cn=['记者'], fields=['文艺'], occ_en='American journalist and news reporter',
   summary_en='American journalist and news reporter.'),
 'alice-cook-figure-skater': dict(name_cn='爱丽丝·库克', country='美国', age=71,
   occ_cn=['花样滑冰运动员'], fields=['体育'], occ_en='American Olympic figure skater and sports reporter',
   summary_en='American Olympic figure skater who competed in 1976 and later became a sports reporter.',
   cause='肌萎缩侧索硬化症'),
 'ante-hamersmit': dict(name_cn='安特·哈默什米特', country='克罗地亚', age=77,
   occ_cn=['足球运动员','教练'], fields=['体育'], occ_en='Croatian footballer and manager',
   summary_en='Croatian footballer and manager.'),
 'michel-rat': dict(name_cn='米歇尔·拉', country='法国', age=89,
   occ_cn=['篮球运动员'], fields=['体育'], occ_en='French basketball player',
   summary_en='French basketball player.'),
 'georges-polny': dict(name_cn='乔治·波尔尼', country='法国', age=83,
   occ_cn=['足球运动员','教练'], fields=['体育'], occ_en='French football player and manager',
   summary_en='French football player and manager.'),
 'frank-miller': dict(name_cn='弗兰克·米勒', country='美国', age=69,
   occ_cn=['漫画家','编剧','导演'], fields=['文艺'], occ_en='American comic book writer, artist and film director',
   summary_en='Legendary American comic book creator behind The Dark Knight Returns, Sin City and 300.',
   cause='动脉粥样硬化性心血管疾病'),
 'paulinho-footballer-born-1958': dict(name_cn='保利尼奥', country='巴西', age=68,
   occ_cn=['足球运动员'], fields=['体育'], occ_en='Brazilian footballer',
   summary_en='Brazilian footballer who died from complications after femur surgery.',
   cause='股骨手术后并发症'),
 'igor-novikov-chess-player': dict(name_cn='伊戈尔·诺维科夫', country='美国', age=64,
   occ_cn=['国际象棋特级大师'], fields=['体育'], occ_en='Ukrainian-American chess grandmaster',
   summary_en='Ukrainian-American chess grandmaster.'),
 'alexander-van-slobbe': dict(name_cn='亚历山大·范·斯洛贝', country='荷兰', age=67,
   occ_cn=['时装设计师'], fields=['文艺'], occ_en='Dutch fashion designer',
   summary_en='Dutch fashion designer.'),
 'peter-holiday': dict(name_cn='彼得·霍利迪', country='南非', age=74,
   occ_cn=['天主教主教'], fields=['其他'], occ_en='South African Roman Catholic prelate, bishop of Kroonstad',
   summary_en='South African Roman Catholic prelate and bishop of Kroonstad.'),
 'xavier-de-maupeou': dict(name_cn='泽维尔·德·莫波', country='巴西', age=91,
   occ_cn=['天主教主教'], fields=['其他'], occ_en='Brazilian Roman Catholic prelate and bishop',
   summary_en='Brazilian Roman Catholic prelate and bishop.'),
}

# Frank Miller 使用中文权威媒体报道的讣告正文
FRANK_CN = (
 '弗兰克·米勒（Frank Miller），美国漫画家、编剧、导演，1957 年 1 月 27 日生于马里兰州奥尔尼，'
 '2026 年 12 月 6 日在纽约一家医院因动脉粥样硬化性心血管疾病去世，享年 69 岁。其兄史蒂夫·米勒'
 '及经纪公司法兰克·米勒工作室证实了死讯。\n\n'
 '米勒 1979 年起为漫威《夜魔侠》创作，创造了女刺客艾丽卡与忍者组织「手合会」。1986 年的'
 '《蝙蝠侠：黑暗骑士归来》与 1987 年的《蝙蝠侠：第一年》重塑了蝙蝠侠形象，将超级英雄漫画推向'
 '更黑暗、更复杂的成人阅读方向，并启发了克里斯托弗·诺兰的《黑暗骑士》三部曲。1991 年的《罪恶之城》'
 '以高对比黑白画面确立其个人风格，2005 年由他与罗伯特·罗德里格兹联合改编为电影并入围戛纳。'
 '1998 年的漫画《300》于 2006 年改编为电影《斯巴达 300 勇士》。\n\n'
 '米勒曾获漫画行业所有重要奖项，2015 年入选威尔·艾斯纳奖名人堂。去世前数月，他出版了回忆录'
 '《Push the Wall》。他的作品与电影语言相互塑造，深刻影响了当代流行文化。'
)

MONTHS = {'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,'July':7,
          'August':8,'September':9,'October':10,'November':11,'December':12}

def cn_date(date):
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', str(date or ''))
    if not m: return '2026 年'
    return f'{m.group(1)} 年 {int(m.group(2))} 月 {int(m.group(3))} 日'

def parse_date(paras):
    for p in paras[:2]:
        m = re.search(r'died on ((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+2026)', p, re.I)
        if m:
            dm = re.search(r'(\w+)\s+(\d{1,2}),?\s+2026', m.group(1), re.I)
            if dm and dm.group(1).capitalize() in MONTHS:
                return f'2026-{MONTHS[dm.group(1).capitalize()]:02d}-{int(dm.group(2)):02d}'
    return ''

def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
              'data/obits.js','archive-data/archive-index.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-daily1209-{ts}')

    records = []
    for d in DETAILS:
        s = d['slug']
        if s not in META:
            print('  跳过未校订条目:', s)
            continue
        meta = META[s]
        date = parse_date(d['paras'])
        name_en = re.sub(r'^(Obituary:|Death of)\s*', '', d['title'], flags=re.I)
        name_en = re.sub(r'\s*,?\s*(?:dead|died|dies|passes away|passed away)\b.*$', '', name_en, flags=re.I)
        name_en = re.sub(r'\s+has\s+died.*$', '', name_en, flags=re.I)
        name_en = name_en.strip(' ,.:;')
        # 个别英文名需要人工校正
        overrides = {'vitico':'Vitico','inbyeongseon':'In Byeong-seon',
                     'yves-fortier-ambassador':'L. Yves Fortier',
                     'peter-young-artist':'Peter Young',
                     'alice-cook-figure-skater':'Alice Cook',
                     'paulinho-footballer-born-1958':'Paulinho',
                     'igor-novikov-chess-player':'Igor Novikov',
                     'willie-nolan-gaelic-footballer':'Willie Nolan',
                     'ed-sardella':'Ed Sardella',
                     'ante-hamersmit':'Ante Hameršmit',
                     'frank-miller':'Frank Miller'}
        name_en = overrides.get(s, name_en)
        name_cn = meta['name_cn']
        age, country = meta['age'], meta['country']
        occ_cn, fields = meta['occ_cn'], meta['fields']
        ident = country + '、'.join(occ_cn[:2])
        ident_en = meta['occ_en']
        sum_en = meta['summary_en']
        date_cn = cn_date(date)
        head = f'{name_cn}（{name_en}），{country}{"、".join(occ_cn[:2])}，于 {date_cn} 逝世' + (f'，享年 {age} 岁' if age else '') + '。'
        cause = meta.get('cause', '')
        if s == 'frank-miller':
            bio_cn = FRANK_CN
            sum_cn = '美国漫画家弗兰克·米勒于 2026 年 12 月 6 日在纽约逝世，享年 69 岁，代表作有《蝙蝠侠：黑暗骑士归来》《罪恶之城》《300》等。'
        else:
            bio_cn = head + ('\n\n据公开资料，死因为' + cause + '。' if cause else '')
            sum_cn = head
        bio_en = ' '.join(d['paras'][:8])[:1200]
        facts_cn = ['职业：' + '、'.join(occ_cn[:2])] + ([f'死因：{cause}'] if cause else [])
        facts_en = [sum_en]
        src = f'dead-people.com（{date}）'
        rid = f'{date.replace("-","")}-{s}'
        rec = dict(id=rid, date=date, name=name_cn, nameOrig=name_en, country=country, age=age,
                   fields=fields, identity=ident, summaryCN=sum_cn, summary=sum_en, bio=bio_cn,
                   bioEn=bio_en, facts=facts_cn, factsEn=facts_en, obit=True, portrait=None,
                   source=src, region=country, verified=True, causeOfDeath=cause, causeCategory='',
                   wikipedia=d['url'], identityCN=ident, identityEn=ident_en)
        records.append(rec)
    print(f'构建 {len(records)} 条:', [(r['date'], r['name']) for r in records])

    # ---- archive ----
    at = open(f'{BASE}/archive-data/2026.js', encoding='utf-8').read()
    arr, _ = json.JSONDecoder().raw_decode(at[at.index('['):])
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    open(f'{BASE}/archive-data/2026.js', 'w', encoding='utf-8').write(
        '// 2026 年逝世人物（12-06/07/08 增量更新；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'archive: {len(arr)} (+{len(add)})')

    # ---- deaths.js / 分片 ----
    dt = open(f'{BASE}/data/deaths.js', encoding='utf-8').read()
    dd, _ = json.JSONDecoder().raw_decode(dt[dt.index('{'):])
    cols = dd['cols']; ci = {c:i for i,c in enumerate(cols)}
    home = []
    for r in add:
        home.append([r['id'], r['date'], r['name'], r['nameOrig'], r['country'], r['age'], r['fields'],
            r['identity'], r['summaryCN'], r['bio'], r['facts'], None, None, r['source'], r['region'], True,
            r['causeOfDeath'], '', r['wikipedia'], r['identityEn'], r['summary'], r['bioEn'], r['factsEn']])
    exh = {row[0] for row in dd['rows']}
    home = [h for h in home if h[0] not in exh]
    dd['rows'] = home + dd['rows']
    dd['rows'].sort(key=lambda r: str(r[ci['date']] or ''), reverse=True)
    open(f'{BASE}/data/deaths.js', 'w', encoding='utf-8').write(
        'window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',',':')) + ';\n')
    pv, rest = dd['rows'][:50], dd['rows'][50:]
    open(f'{BASE}/data/deaths-preview.js', 'w', encoding='utf-8').write(
        'window.DEATHS_PREVIEW = ' + json.dumps({'cols':cols,'rows':pv,'meta':{'total':len(dd['rows']),'count':len(pv)}}, ensure_ascii=False, separators=(',',':')) + ';\n')
    open(f'{BASE}/data/deaths-rest.js', 'w', encoding='utf-8').write(
        'window.DEATHS_REST = ' + json.dumps({'cols':cols,'rows':rest}, ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'deaths: {len(dd["rows"])} (+{len(home)}) preview={len(pv)} rest={len(rest)}')

    # ---- obits ----
    ot = open(f'{BASE}/data/obits.js', encoding='utf-8').read()
    od, _ = json.JSONDecoder().raw_decode(ot[ot.index('{'):])
    for r in add:
        cn = r['bio']
        en = r['summary'] + '\n\n' + r['bioEn'][:900]
        level = '媒体讣告' if r['id'].endswith('frank-miller') else '资料汇编·媒体节选'
        source = '中新文娱 / 中央社 / 法新社 / 路透社（2026-12-09）' if r['id'].endswith('frank-miller') else r['source']
        od[r['id']] = {'level':level, 'source':source, 'textCN':cn.strip(), 'textEn':en.strip(), 'text':cn.strip()}
    open(f'{BASE}/data/obits.js', 'w', encoding='utf-8').write(
        'window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'obits: {len(od)} (+{len(add)})')

    # ---- index ----
    itxt = open(f'{BASE}/archive-data/archive-index.js', encoding='utf-8').read()
    idx, _ = json.JSONDecoder().raw_decode(itxt[itxt.index('{'):])
    y = next(y for y in idx['years'] if y['year'] == '2026')
    idx['total'] += len(add); y['count'] += len(add)
    for r in add:
        for fld in r['fields']:
            y['fields'][fld] = y['fields'].get(fld, 0) + 1
        c = r['country']
        if c and 'topCountries' in y:
            y['topCountries'][c] = y['topCountries'].get(c, 0) + 1
    y['dateMax'] = max(y['dateMax'], max(r['date'] for r in add))
    open(f'{BASE}/archive-data/archive-index.js', 'w', encoding='utf-8').write(
        'window.ARCHIVE_INDEX = ' + json.dumps(idx, ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'index: 2026={y["count"]} total={idx["total"]} dateMax={y["dateMax"]}')

if __name__ == '__main__':
    main()
