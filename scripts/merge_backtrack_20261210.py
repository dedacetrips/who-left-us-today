#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""两周窗口回溯补漏：2026-11-26 ~ 12-08 遗漏人物及讣告。

数据源：dead-people.com 11月/12月完整归档（多页），与本站全库姓名匹配后得 54 条缺口，
剔除 6 条已收录 slug 变体、6 条敏感人物（恐怖分子/连环杀手/杀人犯/武装分子），
实际补录 42 条。其中麻枝准（Key 社《CLANNAD》《AIR》编剧）用中文权威报道写讣告。
"""
import json, re, sys, shutil, datetime

BASE = '/workspace/memento-web'
DETAILS = json.load(open('/tmp/dp_backtrack_details.json', encoding='utf-8'))

# 敏感人物：恐怖分子/连环杀手/杀人犯/武装分子/黑帮 —— 按既往约定剔除
SENSITIVE = {'franco-freda','francis-heaulme','nafez-sabih','nidal-hasan',
             'ricardo-maldonado-gonzalez','jocangjo'}

# 手工校订表
META = {
 # ---- 12-08 ----
 'ed-schuyler-jr': dict(name_cn='小埃德·舒勒', country='美国', age=91, occ_cn=['体育记者'], fields=['文艺'], occ_en='American sports writer', summary_en='American sports writer.'),
 'billy-rohr': dict(name_cn='比利·罗尔', country='美国', age=81, occ_cn=['棒球运动员'], fields=['体育'], occ_en='American baseball player', summary_en='American baseball player.'),
 'john-magee-bishop': dict(name_cn='约翰·马吉', country='爱尔兰', age=90, occ_cn=['天主教主教'], fields=['其他'], occ_en='Irish Roman Catholic bishop', summary_en='Irish Roman Catholic bishop.'),
 'pavel-cernocky': dict(name_cn='帕维尔·切尔诺基', country='捷克', age=81, occ_cn=['音乐人','唱片骑师','记者'], fields=['文艺'], occ_en='Czech musician, disc jockey and journalist', summary_en='Czech musician, disc jockey and journalist.'),
 'hans-peter-stihl': dict(name_cn='汉斯·彼得·斯蒂尔', country='德国', age=94, occ_cn=['实业家'], fields=['其他'], occ_en='German industrialist, head of STIHL', summary_en='German industrialist who led the power-tool maker STIHL.'),
 'roger-roberts-baron-roberts-of-llandudno': dict(name_cn='罗杰·罗伯茨', country='英国', age=91, occ_cn=['政治人物','终身贵族'], fields=['军政'], occ_en='British politician and life peer', summary_en='British Liberal Democrat politician and life peer.'),
 'brian-wren': dict(name_cn='布莱恩·雷恩', country='英国', age=90, occ_cn=['赞美诗诗人','作家'], fields=['文艺'], occ_en='English hymn-poet and writer', summary_en='English hymn-poet and writer.'),
 'frank-simpson-politician': dict(name_cn='弗兰克·辛普森', country='美国', age=81, occ_cn=['政治人物'], fields=['军政'], occ_en='American politician', summary_en='American politician.'),
 'greg-dickerson': dict(name_cn='格雷格·迪克森', country='美国', age=55, occ_cn=['体育解说员'], fields=['文艺'], occ_en='American sportscaster', summary_en='American sportscaster.'),
 # ---- 12-07 ----
 'hny-mhn': dict(name_cn='哈尼·梅汉纳', country='埃及', age=79, occ_cn=['音乐人','作曲家'], fields=['文艺'], occ_en='Egyptian musician and composer', summary_en='Egyptian musician and composer.'),
 'clarence-acox-jr': dict(name_cn='小克拉伦斯·阿科克斯', country='美国', age=79, occ_cn=['爵士鼓手','乐队指挥'], fields=['文艺'], occ_en='American jazz drummer and band director', summary_en='American jazz drummer and band director.'),
 # ---- 12-06 ----
 'doug-moran': dict(name_cn='道格·莫兰', country='苏格兰', age=92, occ_cn=['足球运动员'], fields=['体育'], occ_en='Scottish footballer', summary_en='Scottish footballer.'),
 # ---- 12-05 ----
 'charles-calello': dict(name_cn='查尔斯·卡莱洛', country='美国', age=88, occ_cn=['编曲家','指挥','唱片制作人'], fields=['文艺'], occ_en='American arranger, conductor and record producer', summary_en='American arranger, conductor and record producer.'),
 'jean-marcel-bouguereau': dict(name_cn='让-马塞尔·布格罗', country='法国', age=80, occ_cn=['记者'], fields=['文艺'], occ_en='French journalist', summary_en='French journalist.'),
 'jean-michel-olivier': dict(name_cn='让-米歇尔·奥利维耶', country='瑞士', age=73, occ_cn=['作家'], fields=['文艺'], occ_en='Swiss writer', summary_en='Swiss writer.'),
 'paul-opsommer': dict(name_cn='保罗·奥普索默', country='美国', age=74, occ_cn=['政治人物'], fields=['军政'], occ_en='American politician', summary_en='American politician.'),
 'jean-pierre-brach': dict(name_cn='让-皮埃尔·布拉赫', country='法国', age=70, occ_cn=['历史学家','学者'], fields=['学术'], occ_en='French historian and academic', summary_en='French historian and academic.'),
 'philippe-joutard': dict(name_cn='菲利普·茹塔尔', country='法国', age=91, occ_cn=['历史学家','学者'], fields=['学术'], occ_en='French historian and scholar', summary_en='French historian and scholar.'),
 'mary-e-kramer': dict(name_cn='玛丽·E·克莱默', country='美国', age=91, occ_cn=['政治人物','外交官'], fields=['军政'], occ_en='American politician and diplomat', summary_en='American politician and diplomat.'),
 'donald-burdick': dict(name_cn='唐纳德·伯迪克', country='美国', age=92, occ_cn=['陆军上将'], fields=['军政'], occ_en='United States Army general', summary_en='United States Army general.'),
 'rafiq-al-natsheh': dict(name_cn='拉菲克·纳采赫', country='巴勒斯坦', age=91, occ_cn=['政治人物'], fields=['军政'], occ_en='Palestinian politician, former speaker of the Legislative Council', summary_en='Palestinian politician and former speaker of the Palestinian Legislative Council.'),
 'dominic-anthony-marconi': dict(name_cn='多米尼克·安东尼·马科尼', country='美国', age=99, occ_cn=['天主教主教'], fields=['其他'], occ_en='American Roman Catholic bishop', summary_en='American Roman Catholic bishop.'),
 'barry-moser': dict(name_cn='巴里·莫泽', country='美国', age=86, occ_cn=['版画家','插画家'], fields=['文艺'], occ_en='American printmaker and illustrator', summary_en='American printmaker and illustrator.'),
 # ---- 12-04 ----
 'michel-arcand': dict(name_cn='米歇尔·阿尔康', country='加拿大', age=76, occ_cn=['电影剪辑师'], fields=['文艺'], occ_en='Canadian film editor', summary_en='Canadian film editor.'),
 'christian-gautier': dict(name_cn='克里斯蒂安·戈捷', country='法国', age=77, occ_cn=['生物信息学家'], fields=['科技'], occ_en='French bioinformatician and scientist', summary_en='French bioinformatician and scientist.'),
 'steve-bullock-british-politician': dict(name_cn='史蒂夫·布洛克', country='英国', age=73, occ_cn=['政治人物'], fields=['军政'], occ_en='British politician, former Mayor of London', summary_en='British Labour politician and former Mayor of London.', cause='脑癌'),
 'frania-eisenbach-haverland': dict(name_cn='弗拉尼娅·艾森巴赫·哈弗兰', country='法国', age=100, occ_cn=['大屠杀幸存者','演讲人'], fields=['其他'], occ_en='French Holocaust survivor and speaker', summary_en='French Holocaust survivor and speaker who shared her testimony for decades.'),
 'hyman-wright': dict(name_cn='海曼·赖特', country='美国', age=74, occ_cn=['唱片制作人'], fields=['文艺'], occ_en='American record producer', summary_en='American record producer.'),
 'donald-kutyna': dict(name_cn='唐纳德·库蒂纳', country='美国', age=92, occ_cn=['空军上将'], fields=['军政'], occ_en='United States Air Force general', summary_en='United States Air Force general.'),
 # ---- 12-03 ----
 'sandy-cairncross': dict(name_cn='桑迪·凯恩克罗斯', country='英国', age=78, occ_cn=['流行病学家'], fields=['医学'], occ_en='British epidemiologist', summary_en='British epidemiologist.'),
 'melvin-a-eisenberg': dict(name_cn='梅尔文·艾森伯格', country='美国', age=92, occ_cn=['学者','法学教授'], fields=['学术'], occ_en='American academic and law professor', summary_en='American academic and law professor.'),
 'paul-horn-computer-scientist': dict(name_cn='保罗·霍恩', country='美国', age=80, occ_cn=['计算机科学家'], fields=['科技'], occ_en='American computer scientist', summary_en='American computer scientist.'),
 'paul-f-zukunft': dict(name_cn='保罗·祖科夫特', country='美国', age=71, occ_cn=['海岸警卫队上将'], fields=['军政'], occ_en='United States Coast Guard Admiral', summary_en='Commandant of the United States Coast Guard.'),
 'abu-abd-al-rahman-ibn-aqil-al-zahiri': dict(name_cn='伊本·阿基勒·扎希里', country='沙特阿拉伯', age=88, occ_cn=['学者','作家'], fields=['学术'], occ_en='Saudi scholar and polymath writer', summary_en='Saudi scholar and polymath who authored over 200 books on jurisprudence, philosophy and literature.'),
 'david-zaffiro': dict(name_cn='大卫·扎菲罗', country='美国', age=67, occ_cn=['吉他手','唱片制作人'], fields=['文艺'], occ_en='American guitarist and record producer', summary_en='American guitarist and record producer.'),
 'arthur-monty-m-ahalt': dict(name_cn='阿瑟·蒙蒂·阿哈尔特', country='美国', age=84, occ_cn=['法官'], fields=['军政'], occ_en='American jurist', summary_en='American jurist.'),
 # ---- 12-02 ----
 'andre-le-bozec': dict(name_cn='安德烈·勒布泽克', country='法国', age=92, occ_cn=['艺术收藏家'], fields=['文艺'], occ_en='French art collector', summary_en='French art collector.'),
 'john-batho': dict(name_cn='约翰·巴托', country='法国', age=87, occ_cn=['摄影师'], fields=['文艺'], occ_en='French photographer', summary_en='French photographer.'),
 'king-virgil-cheek': dict(name_cn='金·维吉尔·奇克', country='美国', age=89, occ_cn=['教育家','律师','作家'], fields=['学术'], occ_en='American educator, lawyer and author', summary_en='American educator, lawyer and author.'),
 # ---- 11-30 ----
 'jaroslava-sedlackova': dict(name_cn='雅罗斯拉娃·塞德拉奇科娃', country='捷克', age=80, occ_cn=['奥运体操运动员'], fields=['体育'], occ_en='Czech Olympic gymnast', summary_en='Czech Olympic gymnast.'),
 # ---- 11-28 ----
 'jun-maeda-p1660862': dict(name_cn='麻枝准', country='日本', age=51, occ_cn=['游戏编剧','作曲家','作词家'], fields=['文艺'], occ_en='Japanese visual novel writer, composer and lyricist', summary_en='Japanese writer and composer at Key, creator of CLANNAD, AIR and Angel Beats!', cause='咽癌'),
 # ---- 11-26 ----
 'nigel-starmer-smith': dict(name_cn='奈杰尔·斯塔默-史密斯', country='英国', age=81, occ_cn=['橄榄球运动员','解说员'], fields=['体育'], occ_en='English rugby union player and commentator', summary_en='English rugby union player and television commentator.'),
}

# 麻枝准中文讣告（基于 VISUAL ARTS/Key 官方讣告与中文媒体）
MAEDA_CN = (
 '麻枝准（Jun Maeda，本名前田纯），日本视觉小说编剧、作词家、作曲家，1975 年 1 月 3 日生于日本三重县，'
 '2026 年 11 月 28 日因咽癌逝世，终年 51 岁。其所属公司 VISUAL ARTS 与游戏品牌 Key 于 12 月 8 日发布讣告，'
 '称葬礼已按逝者及家属意愿由近亲低调举行，告别会日期另行公布。\n\n'
 '麻枝准毕业于中京大学心理学系，早年立志从事音乐行业，求职不顺后转向剧本创作。1999 年他与同事一同转入 '
 'VISUAL ARTS，共同创立游戏品牌 Key，主导创作了《Kanon》《AIR》《CLANNAD》《Little Busters!》等经典作品，'
 '奠定了 Key 社「催泪游戏」的品牌基调，被华语粉丝称为「大魔王」。《AIR》主题曲《鸟之诗》、《CLANNAD》'
 '片尾曲《团子大家族》等均由他作词作曲。\n\n'
 '2010 年起，他以《Angel Beats!》转型动画编剧，此后又创作了《Charlotte》《成神之日》等原创动画。'
 '2026 年 10 月，他公开确诊咽癌，在反复权衡后选择不进行积极治疗、以缓和治疗为主疗养，以保留体力专注创作。'
 '在生命最后阶段，他仍完成了手游《炽焰天穹》（绯染天空）第六章前篇的剧情与歌曲。他的作品陪伴了一代玩家的青春。'
)

NAME_EN_OVERRIDE = {
 'hny-mhn':'Hany Mehanna', 'roger-roberts-baron-roberts-of-llandudno':'Roger Roberts',
 'frank-simpson-politician':'Frank Simpson', 'steve-bullock-british-politician':'Steve Bullock',
 'abu-abd-al-rahman-ibn-aqil-al-zahiri':'Ibn Aqil al-Zahiri',
 'jun-maeda-p1660862':'Jun Maeda', 'paul-horn-computer-scientist':'Paul Horn',
 'john-magee-bishop':'John Magee', 'donald-kutyna':'Donald Kutyna',
}

MONTHS = {'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,'July':7,
          'August':8,'September':9,'October':10,'November':11,'December':12}
def cn_date(date):
    m=re.match(r'(\d{4})-(\d{2})-(\d{2})',str(date or ''))
    return f'{m.group(1)} 年 {int(m.group(2))} 月 {int(m.group(3))} 日' if m else '2026 年'
def parse_date(paras):
    for p in paras[:2]:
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
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-backtrack-{ts}')
    records=[]
    for d in DETAILS:
        s=d['slug']
        if s in SENSITIVE or s not in META:
            continue
        meta=META[s]
        date=parse_date(d['paras'])
        name_en=NAME_EN_OVERRIDE.get(s) or re.sub(r'^(Obituary:|Death of)\s*','',d['title'],flags=re.I)
        name_en=re.sub(r'\s*,?\s*(?:dead|died|dies|passes away|passed away)\b.*$','',name_en,flags=re.I)
        name_en=re.sub(r'\s+has\s+died.*$','',name_en,flags=re.I).strip(' ,.:;')
        name_cn=meta['name_cn']; age=meta['age']; country=meta['country']
        occ_cn=meta['occ_cn']; fields=meta['fields']; ident=country+'、'.join(occ_cn[:2])
        date_cn=cn_date(date); cause=meta.get('cause','')
        head=f'{name_cn}（{name_en}），{country}{"、".join(occ_cn[:2])}，于 {date_cn}逝世'+(f'，享年 {age} 岁' if age else '')+'。'
        is_maeda=(s=='jun-maeda-p1660862')
        bio_cn=MAEDA_CN if is_maeda else (head+('\n\n据公开资料，死因为'+cause+'。' if cause else ''))
        sum_cn=('日本视觉小说编剧麻枝准于 2026 年 11 月 28 日因咽癌逝世，终年 51 岁，代表作有《CLANNAD》《AIR》《Angel Beats!》。'
                if is_maeda else head)
        bio_en=' '.join(d['paras'][:8])[:1200]
        facts_cn=['职业：'+'、'.join(occ_cn[:2])]+([f'死因：{cause}'] if cause else [])
        src=('VISUAL ARTS / Key 官方讣告 / 荔枝新闻 / 香港01（2026-12-08）' if is_maeda else f'dead-people.com（{date}）')
        rec=dict(id=f'{date.replace("-","")}-{s}',date=date,name=name_cn,nameOrig=name_en,country=country,age=age,
            fields=fields,identity=ident,summaryCN=sum_cn,summary=meta['summary_en'],bio=bio_cn,bioEn=bio_en,
            facts=facts_cn,factsEn=[meta['summary_en']],obit=True,portrait=None,source=src,region=country,
            verified=True,causeOfDeath=cause,causeCategory='',wikipedia=d['url'],identityCN=ident,identityEn=meta['occ_en'])
        records.append(rec)
    print(f'构建 {len(records)} 条')
    for r in sorted(records,key=lambda x:(x['date'],x['name']),reverse=True):
        print(f"  {r['date']} {r['name']}")

    # archive
    at=open(f'{BASE}/archive-data/2026.js',encoding='utf-8').read()
    arr,_=json.JSONDecoder().raw_decode(at[at.index('['):])
    ex={r['id'] for r in arr}
    add=[r for r in records if r['id'] not in ex]
    arr=add+arr; arr.sort(key=lambda r:str(r.get('date') or ''),reverse=True)
    open(f'{BASE}/archive-data/2026.js','w',encoding='utf-8').write(
        '// 2026 年逝世人物（11-26~12-08 回溯补漏；按日期降序）\n'
        'window.ARCHIVE_2026 = '+json.dumps(arr,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'archive: {len(arr)} (+{len(add)})')

    # deaths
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
    dd['rows']=home+dd['rows']; dd['rows'].sort(key=lambda r:str(r[ci['date']] or ''),reverse=True)
    open(f'{BASE}/data/deaths.js','w',encoding='utf-8').write('window.DEATHS_DATA = '+json.dumps(dd,ensure_ascii=False,separators=(',',':'))+';\n')
    pv,rest=dd['rows'][:50],dd['rows'][50:]
    open(f'{BASE}/data/deaths-preview.js','w',encoding='utf-8').write('window.DEATHS_PREVIEW = '+json.dumps({'cols':cols,'rows':pv,'meta':{'total':len(dd['rows']),'count':len(pv)}},ensure_ascii=False,separators=(',',':'))+';\n')
    open(f'{BASE}/data/deaths-rest.js','w',encoding='utf-8').write('window.DEATHS_REST = '+json.dumps({'cols':cols,'rows':rest},ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'deaths: {len(dd["rows"])} (+{len(home)})')

    # obits
    ot=open(f'{BASE}/data/obits.js',encoding='utf-8').read()
    od,_=json.JSONDecoder().raw_decode(ot[ot.index('{'):])
    for r in add:
        cn=r['bio']; en=r['summary']+'\n\n'+r['bioEn'][:900]
        level='媒体讣告' if r['id'].endswith('jun-maeda-p1660862') else '资料汇编·媒体节选'
        od[r['id']]={'level':level,'source':r['source'],'textCN':cn.strip(),'textEn':en.strip(),'text':cn.strip()}
    open(f'{BASE}/data/obits.js','w',encoding='utf-8').write('window.OBITS_DATA = '+json.dumps(od,ensure_ascii=False,separators=(',',':'))+';\n')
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
    open(f'{BASE}/archive-data/archive-index.js','w',encoding='utf-8').write('window.ARCHIVE_INDEX = '+json.dumps(idx,ensure_ascii=False,separators=(',',':'))+';\n')
    print(f'index: 2026={y["count"]} total={idx["total"]}')

if __name__=='__main__':
    main()
