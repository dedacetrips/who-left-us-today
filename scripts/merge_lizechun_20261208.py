#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录中国工程院院士、气象学家李泽椿（2026-12-07 逝世）。

数据源：中央气象台/中国气象局官方讣告、光明网、科技日报、腾讯新闻（2026-12-07～08）
"""
import json, sys, shutil, datetime
BASE='/workspace/memento-web'

RID='20261207-li-ze-chun'
REC=dict(
 id=RID, date='2026-12-07', name='李泽椿', nameOrig='Li Zechun', country='中国', age=92,
 fields=['科技'],
 identity='中国工程院院士、气象学家，中国数值天气预报业务主要奠基人',
 summaryCN='中国数值天气预报业务的主要奠基人，牵头建成国内首个短期数值预报业务系统、中期数值预报业务系统与台风暴雨数值预报业务系统。',
 summary='A founding figure of China\'s numerical weather prediction, he built the country\'s first short-range, medium-range and typhoon/rainstorm numerical forecast systems.',
 bio='李泽椿（Li Zechun），中国工程院院士、著名气象学家，中国数值天气预报业务的主要奠基人，于 2026 年 12 月 7 日上午 8 时 49 分在北京因病逝世，享年 92 岁。\n\n他 1935 年 6 月 1 日生于江苏省南京市，1951 年 7 月参军，先后在中国人民解放军西南军区、西北军区和北京气象学校工作与学习。1956 年入读北京大学物理系，1966 年 2 月从北京大学地球物理学系研究生毕业。1985 年至 1996 年任国家气象中心（中央气象台）主任（台长）、党组书记，1995 年当选中国工程院院士，2024 年当选中国气象学会首批会士。\n\n七十多年来，他牵头建成国内首个短期数值预报业务系统，实现中国天气预报由定性向定量发展；又牵头建成中期数值预报业务系统，使中国较早步入国际上少数几个能制作中期数值预报的国家行列，并建立台风与暴雨数值预报业务系统，推进并行计算在数值预报中的应用。 他在台风暴雨等极端灾害性天气研究、中尺度气象学、气象防灾减灾战略研究、气候资源评估等方面成就卓越，获国家科学技术进步奖、何梁何利基金科学与技术进步奖等，培育了大批气象领域人才。',
 bioEn='Li Zechun, an academician of the Chinese Academy of Engineering and a prominent meteorologist, died in Beijing on December 7, 2026, aged 92. He is widely regarded as a founding figure of numerical weather prediction in China.\n\nBorn on June 1, 1935 in Nanjing, Jiangsu Province, he joined the army in 1951 and studied physics and geophysics at Peking University. He served as director of the National Meteorological Centre (Central Meteorological Observatory) from 1985 to 1996, was elected an academician of the Chinese Academy of Engineering in 1995, and became a fellow of the Chinese Meteorological Society in 2024.\n\nOver seven decades he led the building of China\'s first short-range numerical forecast system, its medium-range system, and typhoon and rainstorm forecast systems, and championed parallel computing in weather prediction. He received the National Science and Technology Progress Award and the Ho Leung Ho Lee Foundation Prize, and trained many meteorologists.',
 facts=['1935 年 6 月 1 日生于江苏省南京市，1951 年 7 月参军',
        '1956 年入读北京大学物理系，1966 年北京大学地球物理学系研究生毕业',
        '1985—1996 年任国家气象中心（中央气象台）主任（台长）、党组书记',
        '1995 年当选中国工程院院士，2024 年当选中国气象学会首批会士',
        '牵头建成国内首个短期数值预报业务系统、中期数值预报业务系统及台风与暴雨数值预报业务系统',
        '获国家科学技术进步奖、何梁何利基金科学与技术进步奖等，培育大批气象人才'],
 factsEn=['Born June 1, 1935 in Nanjing, Jiangsu; joined the army in July 1951',
          'Studied physics and geophysics at Peking University, 1956–1966',
          'Director of the National Meteorological Centre (Central Meteorological Observatory), 1985–1996',
          'Elected academician of the Chinese Academy of Engineering in 1995; fellow of the Chinese Meteorological Society in 2024',
          'Built China\'s first short-range and medium-range numerical forecast systems and typhoon/rainstorm systems',
          'Received the National Science and Technology Progress Award and the Ho Leung Ho Lee Foundation Prize'],
 identityCN='中国工程院院士、气象学家',
 identityEn='Chinese meteorologist, academician of the Chinese Academy of Engineering',
 obit=True, portrait=None, source='中央气象台讣告 / 中国气象局 / 光明网 / 科技日报（2026-12-07～08）',
 region='中国', verified=True, causeOfDeath='因病', causeCategory='疾病', wikipedia='',
)

OBIT_CN='''中国共产党优秀党员、中国工程院院士、国家气象中心（中央气象台）原主任（台长）、正高级工程师、中国气象学会会士李泽椿同志，因病医治无效，于 2026 年 12 月 7 日上午 8 时 49 分在北京逝世，享年 92 岁。

李泽椿院士 1935 年 6 月 1 日出生于江苏省南京市，1951 年 7 月参军，先后在中国人民解放军西南军区、西北军区和北京气象学校工作和学习。1956 年 8 月入读北京大学物理系，1966 年 2 月从北京大学地球物理学系研究生毕业，1987 年 10 月获评正高级工程师。1985 年至 1996 年任国家气象中心（中央气象台）主任（台长）、党组书记，1995 年当选中国工程院院士，2024 年当选中国气象学会首批会士。他还长期担任国务院应急办专家组成员、国家减灾委专家组委员、中国气象局科技委委员等学术职务。

李泽椿院士是我国著名气象学家，中国数值天气预报业务的主要奠基人。七十多年来，他坚持以党和国家需求为己任，在天气预报科研和业务一线不懈追求。他牵头建成国内首个短期数值预报业务系统，实现了我国天气预报业务由定性向定量发展；牵头建成中期数值预报业务系统，使我国较早步入国际上少数几个能制作中期数值预报的国家行列；牵头建立台风与暴雨数值预报业务系统，提高了我国台风、暴雨的监测与预测能力；牵头推进并行计算在我国数值预报业务中的应用，大大提高了预报预测水平。此外，他在台风暴雨等极端灾害性天气研究、中尺度气象学、气象防灾减灾战略研究、气候资源评估、气象业务工程建设等方面成就卓越，获得多项国家重要奖励，培育了大批气象领域杰出人才。

李泽椿院士一生保持共产党员的政治本色，始终恪守"党和国家需要，就要尽心尽力"的坚定信念，他胸襟宏阔、虚怀若谷、务实笃行、甘为人梯，将毕生心血奉献给了我国气象事业发展。'''

OBIT_EN='''Li Zechun, an academician of the Chinese Academy of Engineering and former director of the National Meteorological Centre (Central Meteorological Observatory), died in Beijing on the morning of December 7, 2026, after an illness. He was 92.

Born on June 1, 1935 in Nanjing, Jiangsu Province, he joined the army in 1951 and later studied physics and geophysics at Peking University. He served as director of the National Meteorological Centre from 1985 to 1996, was elected an academician of the Chinese Academy of Engineering in 1995, and became a fellow of the Chinese Meteorological Society in 2024.

He is regarded as a founding figure of numerical weather prediction in China. He led the construction of the country's first short-range numerical forecast system, its medium-range system, and typhoon and rainstorm forecast systems, and advanced the use of parallel computing in operational forecasting. He received numerous national awards and trained generations of meteorologists.'''

def main():
    ts=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js','data/obits.js','archive-data/archive-index.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-lizechun-{ts}')

    # archive
    at=open(f'{BASE}/archive-data/2026.js',encoding='utf-8').read()
    arr,_=json.JSONDecoder().raw_decode(at[at.index('['):])
    if any(r['id']==RID for r in arr): print('已存在，跳过');return
    arr.insert(0,REC); arr.sort(key=lambda r:str(r.get('date') or ''),reverse=True)
    open(f'{BASE}/archive-data/2026.js','w',encoding='utf-8').write(
        '// 2026 年逝世人物（李泽椿院士补录；按日期降序）\nwindow.ARCHIVE_2026 = '+json.dumps(arr,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'archive: {len(arr)}')

    # deaths.js
    dt=open(f'{BASE}/data/deaths.js',encoding='utf-8').read()
    dd,_=json.JSONDecoder().raw_decode(dt[dt.index('{'):])
    cols=dd['cols'];ci={c:i for i,c in enumerate(cols)}
    row=[RID,REC['date'],REC['name'],REC['nameOrig'],REC['country'],REC['age'],REC['fields'],
         REC['identity'],REC['summaryCN'],REC['bio'],REC['facts'],None,None,REC['source'],REC['region'],True,
         REC['causeOfDeath'],REC['causeCategory'],REC['wikipedia'],REC['identityEn'],REC['summary'],REC['bioEn'],REC['factsEn']]
    dd['rows'].insert(0,row); dd['rows'].sort(key=lambda r:str(r[ci['date']] or ''),reverse=True)
    open(f'{BASE}/data/deaths.js','w',encoding='utf-8').write('window.DEATHS_DATA = '+json.dumps(dd,ensure_ascii=False,separators=(',',':'))+';\n')
    pv,rest=dd['rows'][:50],dd['rows'][50:]
    open(f'{BASE}/data/deaths-preview.js','w',encoding='utf-8').write(
        'window.DEATHS_PREVIEW = '+json.dumps({'cols':cols,'rows':pv,'meta':{'total':len(dd['rows']),'count':len(pv)}},ensure_ascii=False,separators=(',',':'))+';\n')
    open(f'{BASE}/data/deaths-rest.js','w',encoding='utf-8').write(
        'window.DEATHS_REST = '+json.dumps({'cols':cols,'rows':rest},ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'deaths: {len(dd["rows"])} preview={len(pv)} rest={len(rest)}')

    # obits
    ot=open(f'{BASE}/data/obits.js',encoding='utf-8').read()
    od,_=json.JSONDecoder().raw_decode(ot[ot.index('{'):])
    od[RID]={'level':'官方讣告·媒体节选','source':REC['source'],'textCN':OBIT_CN.strip(),'textEn':OBIT_EN.strip(),'text':OBIT_CN.strip()}
    open(f'{BASE}/data/obits.js','w',encoding='utf-8').write('window.OBITS_DATA = '+json.dumps(od,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'obits: {len(od)}')

    # index
    itxt=open(f'{BASE}/archive-data/archive-index.js',encoding='utf-8').read()
    idx,_=json.JSONDecoder().raw_decode(itxt[itxt.index('{'):])
    y=next(y for y in idx['years'] if y['year']=='2026')
    idx['total']+=1; y['count']+=1
    y['fields']['科技']=y['fields'].get('科技',0)+1
    y['topCountries']['中国']=y['topCountries'].get('中国',0)+1
    open(f'{BASE}/archive-data/archive-index.js','w',encoding='utf-8').write('window.ARCHIVE_INDEX = '+json.dumps(idx,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'index: 2026={y["count"]} total={idx["total"]}')

if __name__=='__main__':
    main()
