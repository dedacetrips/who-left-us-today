#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""修正梁杰财（Jacky Jie Cai Liang）记录。

原记录问题：
1. 中文名被音译为「贾克克伊·吉厄·卡伊·利安格」，正确为「梁杰财」
2. 死因误写「因病」，实为地铁遇袭致头部钝力创伤（法医裁定他杀）
3. 中文 bio/讣告混英文，来源仅 dead-people.com

基于人民网、中国网、北青网、中国侨网等权威中文报道重写。
"""
import json, shutil, datetime

BASE = '/workspace/memento-web'
RID = '20261204-killing-of-jacky-jie-cai-liang'

NAME_CN = '梁杰财'
NAME_EN = 'Jacky Jie Cai Liang'
SOURCE = '人民网 / 中国网 / 北青网 / 中国侨网（2026-12-09）'
CAUSE = '头部钝力创伤（他杀）'

SUMMARY_CN = ('旅美华人厨师梁杰财（Jacky Jie Cai Liang）来自中国广东，2026 年 11 月 25 日在'
              '纽约布鲁克林地铁站遭数名青少年围殴，12 月 4 日因伤重不治，享年 42 岁。')

BIO_CN = (
 '梁杰财（Jacky Jie Cai Liang），旅美华人厨师，来自中国广东，生前在纽约布鲁克林从事厨师工作，享年 42 岁。\n\n'
 '2026 年 11 月 25 日感恩节前夜，梁杰财结束超过 11 小时的厨房工作，乘北行 D 线地铁回家途中，在汉密尔顿堡公园大道地铁站'
 '遭数名青少年围殴，倒地后头部受重伤，送医后一直未恢复意识。12 月 4 日，他在布鲁克林迈蒙尼德医疗中心被宣告死亡。'
 '纽约市法医裁定其死因为头部钝力创伤，死亡方式为他杀。涉案三名嫌疑人年龄分别为 12 岁、15 岁和 17 岁，检方已提起谋杀未遂、'
 '袭击等指控，并寻求追加谋杀罪指控。\n\n'
 '梁杰财原已购买 12 月 3 日回中国的机票，75 岁的母亲和 11 岁的儿子在广东恩平等他回家。12 月 5 日，数千名民众在布鲁克林集会并'
 '徒步穿过布鲁克林大桥，悼念梁杰财并要求伸张正义、加强公共安全。谷爱凌、刘亦菲、杨紫琼、王嘉尔、周杰伦、吴彦祖、林书豪等'
 '各界人士先后发声或捐款。美国华人联盟发起「全美梁杰财纪念日」，全美多地于 12 月 12 日举行悼念与抗议集会。'
)

SUMMARY_EN = ('Liang Jie Cai (Jacky Jie Cai Liang), a 42-year-old Chinese-born chef in New York City, '
              'died on December 4, 2026, from head injuries sustained in an assault at a Brooklyn subway station '
              'on November 25. The medical examiner ruled his death a homicide.')

BIO_EN = (
 'Jacky Jie Cai Liang, a 42-year-old Chinese-born chef living in New York City, died on December 4, 2026, '
 'at Maimonides Medical Center in Brooklyn from blunt-force head trauma sustained nine days earlier.\n\n'
 'On the night of November 25, after a shift of more than 11 hours, Liang was riding the northbound D train home '
 'when a group of teenagers knocked off his cap. He was followed onto the platform at Fort Hamilton Parkway station '
 'and beaten, sustaining fatal head injuries. The New York City medical examiner ruled the death a homicide. '
 'Three suspects, aged 12, 15 and 17, were charged with attempted murder and assault, with prosecutors seeking '
 'murder charges.\n\n'
 'Liang had bought a plane ticket to return to China on December 3; his 75-year-old mother and 11-year-old son '
 'were waiting for him in Enping, Guangdong. On December 5, thousands marched across the Brooklyn Bridge to '
 'mourn him and demand justice and safer public transit. Public figures including Eileen Gu, Liu Yifei, '
 'Michelle Yeoh, Jay Chou and Jeremy Lin spoke out or donated. A national day of remembrance was organized '
 'for December 12.'
)

FACTS_CN = ['职业：华人厨师', '籍贯：中国广东', '死因：头部钝力创伤（他杀）', '事发地：纽约布鲁克林地铁站']
FACTS_EN = ['Occupation: Chinese-born chef', 'Origin: Guangdong, China',
            'Cause of death: blunt-force head trauma (homicide)', 'Location: Brooklyn subway station, New York']


def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js', 'data/deaths.js', 'data/deaths-preview.js',
              'data/deaths-rest.js', 'data/obits.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-liang-{ts}')

    # ---- archive ----
    p = f'{BASE}/archive-data/2026.js'
    t = open(p, encoding='utf-8').read()
    arr, _ = json.JSONDecoder().raw_decode(t[t.index('['):])
    r = next(x for x in arr if x['id'] == RID)
    updates = dict(name=NAME_CN, nameOrig=NAME_EN, identity='旅美华人厨师',
                   identityCN='旅美华人厨师', identityEn='Chinese-born chef',
                   summaryCN=SUMMARY_CN, summary=SUMMARY_EN, bio=BIO_CN, bioEn=BIO_EN,
                   facts=FACTS_CN, factsEn=FACTS_EN, causeOfDeath=CAUSE,
                   causeCategory='他杀', source=SOURCE, verified=True)
    r.update(updates)
    open(p, 'w', encoding='utf-8').write(
        '// 2026 年逝世人物（12-06/07/08 增量更新；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n')

    # ---- deaths.js / 分片 ----
    p = f'{BASE}/data/deaths.js'
    t = open(p, encoding='utf-8').read()
    d, _ = json.JSONDecoder().raw_decode(t[t.index('{'):])
    ci = {c: i for i, c in enumerate(d['cols'])}
    row = next(x for x in d['rows'] if x[0] == RID)
    row[ci['name']] = NAME_CN
    row[ci['nameOrig']] = NAME_EN
    row[ci['identity']] = '旅美华人厨师'
    row[ci['summary']] = SUMMARY_CN          # 首页 summary 为中文
    row[ci['bio']] = BIO_CN
    row[ci['facts']] = FACTS_CN
    row[ci['source']] = SOURCE
    row[ci['causeOfDeath']] = CAUSE
    row[ci['causeCategory']] = '他杀'
    row[ci['identityEn']] = 'Chinese-born chef'
    row[ci['summaryEn']] = SUMMARY_EN
    row[ci['bioEn']] = BIO_EN
    row[ci['factsEn']] = FACTS_EN
    open(p, 'w', encoding='utf-8').write(
        'window.DEATHS_DATA = ' + json.dumps(d, ensure_ascii=False, separators=(',',':')) + ';\n')
    cols = d['cols']
    pv, rest = d['rows'][:50], d['rows'][50:]
    open(f'{BASE}/data/deaths-preview.js', 'w', encoding='utf-8').write(
        'window.DEATHS_PREVIEW = ' + json.dumps(
            {'cols': cols, 'rows': pv, 'meta': {'total': len(d['rows']), 'count': len(pv)}},
            ensure_ascii=False, separators=(',',':')) + ';\n')
    open(f'{BASE}/data/deaths-rest.js', 'w', encoding='utf-8').write(
        'window.DEATHS_REST = ' + json.dumps({'cols': cols, 'rows': rest},
            ensure_ascii=False, separators=(',',':')) + ';\n')

    # ---- obits ----
    p = f'{BASE}/data/obits.js'
    t = open(p, encoding='utf-8').read()
    od, _ = json.JSONDecoder().raw_decode(t[t.index('{'):])
    od[RID] = {'level': '媒体讣告', 'source': SOURCE, 'textCN': BIO_CN,
               'textEn': BIO_EN, 'text': BIO_CN}
    open(p, 'w', encoding='utf-8').write(
        'window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',',':')) + ';\n')

    print('梁杰财记录已修正：译名/死因/来源/中英双语字段/讣告')


if __name__ == '__main__':
    main()
