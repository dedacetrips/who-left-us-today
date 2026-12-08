#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-07 / 12-08 新过世人物（dead-people.com 数据源，9 条）。

生成中英双语字段（中文 bio 纯中文）+ 讣告，写入全站数据并按日期降序重建分片。
"""
import json, re, sys, shutil, datetime
sys.path.insert(0, '/workspace/memento-web/scripts')
from transliterate import transliterate

BASE = '/workspace/memento-web'
DETAILS = json.load(open('/tmp/dp_1207_details.json', encoding='utf-8'))

# 手工校订：name_cn / country / age / occupations_cn / fields / identity_en / summary_en / 备注
META = {
 'bekir-bozdag': dict(name_cn='贝基尔·博兹达', country='土耳其', age=61,
   occ_cn=['政治人物','律师'], fields=['军政'], occ_en='Turkish politician and lawyer',
   summary_en='Turkish politician and lawyer who served in senior government roles; died of cancer.',
   cause='癌症'),
 'oldrich-klimecky': dict(name_cn='奥尔德日赫·克利梅茨基', country='捷克', age=86,
   occ_cn=['企业家','企业高管'], fields=['商业'], occ_en='Czech entrepreneur and former coal company director',
   summary_en='Czech entrepreneur and former director of Mostecká uhelná společnost.'),
 'jefferson-camacho': dict(name_cn='杰斐逊·卡马乔', country='厄瓜多尔', age=78,
   occ_cn=['足球运动员'], fields=['体育'], occ_en='Ecuadorian footballer',
   summary_en='Ecuadorian footballer.'),
 'thando-mngomeni': dict(name_cn='坦多·姆戈梅尼', country='南非', age=43,
   occ_cn=['足球运动员'], fields=['体育'], occ_en='South African footballer',
   summary_en='South African footballer who died after being stabbed.', cause='刺伤'),
 'viktor-ryzhkin': dict(name_cn='维克托·雷日金', country='俄罗斯', age=89,
   occ_cn=['冰舞运动员','教练'], fields=['体育'], occ_en='Soviet ice dancer and coach',
   summary_en='Soviet ice dancer and coach.'),
 'micha-bar-am': dict(name_cn='米哈·巴尔-安', country='以色列', age=96,
   occ_cn=['摄影师','新闻摄影记者'], fields=['文艺'], occ_en='Israeli photographer and photojournalist',
   summary_en='Israeli photographer and photojournalist documenting Israeli society and landscape.'),
 'yvonne-lombard': dict(name_cn='伊冯娜·隆巴尔', country='瑞典', age=97,
   occ_cn=['演员'], fields=['文艺'], occ_en='Swedish actress',
   summary_en='Swedish film and stage actress.'),
 'paul-sabapathy': dict(name_cn='保罗·萨巴帕西', country='英国', age=None,
   occ_cn=['会计师'], fields=['商业'], occ_en='British accountant of Indian origin',
   summary_en='Retired British accountant of Indian origin.'),
 'cheung-yin-tung': dict(name_cn='张润通', country='中国香港', age=62,
   occ_cn=['政治人物'], fields=['军政'], occ_en='Hong Kong, China politician, member of the Yuen Long District Council',
   summary_en='Politician in Hong Kong, China; member of the Yuen Long District Council.'),
}

MONTHS={'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,'July':7,
        'August':8,'September':9,'October':10,'November':11,'December':12}

def cn_date(date):
    m=re.match(r'(\d{4})-(\d{2})-(\d{2})',str(date or ''))
    if not m: return '2026 年'
    return f'{m.group(1)} 年 {int(m.group(2))} 月 {int(m.group(3))} 日'

def parse_date(title, paras):
    for p in paras[:1]:
        m=re.search(r'died on ((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+2026)',p,re.I)
        if m:
            dm=re.search(r'(\w+)\s+(\d{1,2}),?\s+2026',m.group(1),re.I)
            if dm and dm.group(1).capitalize() in MONTHS:
                return f'2026-{MONTHS[dm.group(1).capitalize()]:02d}-{int(dm.group(2)):02d}'
    return ''

def main():
    ts=datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
              'data/obits.js','archive-data/archive-index.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-daily1208-{ts}')

    records=[]
    for d in DETAILS:
        s=d['slug']; meta=META[s]
        date=parse_date(d['title'],d['paras'])
        # 从标题提取干净英文名：去 Obituary:、去 ", dead at age..."、去尾部 "... has died/dies at age..."
        name_en=re.sub(r'^(Obituary:|Death of)\s*','',d['title'],flags=re.I)
        name_en=re.sub(r'\s*,?\s*(?:dead|died|dies|passes away|passed away)\b.*$','',name_en,flags=re.I)
        name_en=re.sub(r'\s+has\s+died.*$','',name_en,flags=re.I)
        name_en=name_en.strip(' ,.:;')
        name_en=meta.get('name_en',name_en)
        name_cn=meta['name_cn']
        age=meta['age']; country=meta['country']
        occ_cn=meta['occ_cn']; fields=meta['fields']
        ident_cn=country+'、'.join(occ_cn[:2]) if not country.endswith('香港') else '中国香港'+'、'.join(occ_cn[:2])
        ident_en=meta['occ_en']
        sum_en=meta['summary_en']
        date_cn=cn_date(date)
        head=f'{name_cn}（{name_en}），{country}{"、".join(occ_cn[:2])}，于 {date_cn} 逝世'+(f'，享年 {age} 岁' if age else '')+'。'
        cause=meta.get('cause','')
        bio_cn=head+('\n\n据公开资料，死因为'+cause+'。' if cause else '')
        sum_cn=head
        bio_en=' '.join(d['paras'][:8])[:1200]
        facts_cn=['职业：'+'、'.join(occ_cn[:2])]+([f'死因：{cause}'] if cause else [])
        facts_en=[sum_en]
        src=f'dead-people.com（{date}）'
        rid=f'{date.replace("-","")}-{s}'
        rec=dict(id=rid,date=date,name=name_cn,nameOrig=name_en,country=country,age=age,fields=fields,
                 identity=ident_cn,summaryCN=sum_cn,summary=sum_en,bio=bio_cn,bioEn=bio_en,
                 facts=facts_cn,factsEn=facts_en,obit=True,portrait=None,source=src,region=country,
                 verified=True,causeOfDeath=cause,causeCategory='',wikipedia=d['url'],
                 identityCN=ident_cn,identityEn=ident_en)
        records.append(rec)
    print(f'构建 {len(records)} 条:', [(r['date'],r['name']) for r in records])

    # archive
    at=open(f'{BASE}/archive-data/2026.js',encoding='utf-8').read()
    arr,_=json.JSONDecoder().raw_decode(at[at.index('['):])
    ex={r['id'] for r in arr}
    add=[r for r in records if r['id'] not in ex]
    arr=add+arr
    arr.sort(key=lambda r:str(r.get('date') or ''),reverse=True)
    open(f'{BASE}/archive-data/2026.js','w',encoding='utf-8').write(
        '// 2026 年逝世人物（12-07/08 增量更新；按日期降序）\n'
        'window.ARCHIVE_2026 = '+json.dumps(arr,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'archive: {len(arr)} (+{len(add)})')

    # deaths.js
    dt=open(f'{BASE}/data/deaths.js',encoding='utf-8').read()
    dd,_=json.JSONDecoder().raw_decode(dt[dt.index('{'):])
    cols=dd['cols']; ci={c:i for i,c in enumerate(cols)}
    home=[]
    for r in add:
        home.append([r['id'],r['date'],r['name'],r['nameOrig'],r['country'],r['age'],r['fields'],
            r['identity'],r['summaryCN'],r['bio'],r['facts'],None,None,r['source'],r['region'],True,
            r['causeOfDeath'],'',r['wikipedia'],r['identityEn'],r['summary'],r['bioEn'],r['factsEn']])
    exh={row[0] for row in dd['rows']}
    home=[h for h in home if h[0] not in exh]
    dd['rows']=home+dd['rows']
    dd['rows'].sort(key=lambda r:str(r[ci['date']] or ''),reverse=True)
    open(f'{BASE}/data/deaths.js','w',encoding='utf-8').write(
        'window.DEATHS_DATA = '+json.dumps(dd,ensure_ascii=False,separators=(',',':'))+';\n')
    pv,rest=dd['rows'][:50],dd['rows'][50:]
    open(f'{BASE}/data/deaths-preview.js','w',encoding='utf-8').write(
        'window.DEATHS_PREVIEW = '+json.dumps({'cols':cols,'rows':pv,'meta':{'total':len(dd['rows']),'count':len(pv)}},ensure_ascii=False,separators=(',',':'))+';\n')
    open(f'{BASE}/data/deaths-rest.js','w',encoding='utf-8').write(
        'window.DEATHS_REST = '+json.dumps({'cols':cols,'rows':rest},ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'deaths: {len(dd["rows"])} (+{len(home)}) preview={len(pv)} rest={len(rest)}')

    # obits
    ot=open(f'{BASE}/data/obits.js',encoding='utf-8').read()
    od,_=json.JSONDecoder().raw_decode(ot[ot.index('{'):])
    det_by_slug={d['slug']:d for d in DETAILS}
    for r in add:
        s=next(s for s in META if r['id'].endswith(s))
        # 讣告中文正文：人物概述 + 死因/生平要点（纯中文），英文段落放 textEn
        cn=r['bio']
        en=r['summary']+'\n\n'+r['bioEn'][:900]
        od[r['id']]={'level':'资料汇编·媒体节选','source':r['source'],'textCN':cn.strip(),'textEn':en.strip(),'text':cn.strip()}
    open(f'{BASE}/data/obits.js','w',encoding='utf-8').write(
        'window.OBITS_DATA = '+json.dumps(od,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'obits: {len(od)} (+{len(add)})')

    # index
    itxt=open(f'{BASE}/archive-data/archive-index.js',encoding='utf-8').read()
    idx,_=json.JSONDecoder().raw_decode(itxt[itxt.index('{'):])
    y=next(y for y in idx['years'] if y['year']=='2026')
    idx['total']+=len(add); y['count']+=len(add)
    for r in add:
        for fld in r['fields']: y['fields'][fld]=y['fields'].get(fld,0)+1
        c=r['country']
        if c and 'topCountries' in y: y['topCountries'][c]=y['topCountries'].get(c,0)+1
    y['dateMax']=max(y['dateMax'],max(r['date'] for r in add))
    open(f'{BASE}/archive-data/archive-index.js','w',encoding='utf-8').write(
        'window.ARCHIVE_INDEX = '+json.dumps(idx,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'index: 2026={y["count"]} total={idx["total"]} dateMax={y["dateMax"]}')

if __name__=='__main__':
    main()
