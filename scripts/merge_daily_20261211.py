#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-10 / 12-11 新过世人物与近两日讣告。

数据源：
1) dead-people.com 12-10/11 人物详情页 17 条（剔除动物、罪犯、重复 slug）；
2) 国内高校/媒体近两日讣告 4 条：张铨、张青荣、钱文鲁、张忠。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')
DETAILS_PATH = Path('/root/.codebuddy/artifact/2f8a7d30-9c21-4f0b-1d7d-d7f7e664a000/dp_1211_details.json')
DETAILS = json.loads(DETAILS_PATH.read_text(encoding='utf-8'))

META = {
 'nina-alovert': dict(date='2026-12-11', name_cn='妮娜·阿洛弗特', name_en='Nina Alovert', country='美国', age=91,
   occ_cn=['芭蕾摄影师','作家'], fields=['文艺'], occ_en='Russian-born American ballet photographer, writer and theatre critic',
   summary_en='Russian-born American ballet photographer, writer and theatre critic for Dance Magazine and Ballet Review.',
   extra_cn='生于圣彼得堡，毕业于列宁格勒大学历史系，1977 年移居美国后长期为《舞蹈杂志》和《芭蕾评论》撰稿并拍摄芭蕾影像。'),
 'michael-utting': dict(date='2026-12-11', name_cn='迈克尔·乌廷', name_en='Michael Utting', country='新西兰', age=56,
   occ_cn=['足球运动员'], fields=['体育'], occ_en='New Zealand footballer who played as a goalkeeper',
   summary_en='New Zealand footballer who played as a goalkeeper and represented New Zealand internationally.',
   extra_cn='他出自惠灵顿，曾效力超级体育联和 Football Kingz，并代表新西兰国家队出场；球员生涯中长期受到酗酒问题困扰。'),
 'norm-goss-jr': dict(date='2026-12-11', name_cn='小诺姆·戈斯', name_en='Norm Goss Jr.', country='澳大利亚', age=75,
   occ_cn=['澳式足球运动员'], fields=['体育'], occ_en='Australian rules footballer for Port Melbourne, South Melbourne and Hawthorn',
   summary_en='Australian rules footballer who played for Port Melbourne, South Melbourne and Hawthorn.',
   cause='跌倒并发症', extra_cn='他先后效力波特墨尔本、南墨尔本和霍桑，1974 年获南墨尔本俱乐部最佳球员奖并以 37 球成为队内最佳射手。'),
 'ranbir-singh-suri-baron-suri': dict(name_cn='兰比尔·辛格·苏里', name_en='Ranbir Singh Suri, Baron Suri', country='英国', age=91,
   date='2026-12-10', occ_cn=['商人','终身贵族'], fields=['军政'], occ_en='British businessman and Conservative life peer',
   summary_en='British businessman and Conservative life peer who served in the House of Lords from 2014 to 2026.',
   extra_cn='他出生于拉瓦尔品第，曾任英国锡克教委员会秘书长，2014 年获封苏里男爵，并在上议院任职至逝世。'),
 'don-mclean': dict(name_cn='唐·麦克莱恩', name_en='Don McLean', country='美国', age=81, date='2026-12-10',
   occ_cn=['创作歌手'], fields=['文艺'], occ_en='American singer-songwriter',
   summary_en='American singer-songwriter best known for "American Pie" and "Vincent".',
   cause='心脏骤停', extra_cn='他以 1971 年的《American Pie》闻名，另有《Vincent》等代表作，2004 年入选词曲作者名人堂。'),
 'sarah-chihaya': dict(name_cn='莎拉·千早', name_en='Sarah Chihaya', country='美国', age=44, date='2026-12-10',
   occ_cn=['作家','教授','文学评论家'], fields=['文艺','学术'], occ_en='Canadian-American writer, professor and literary critic',
   summary_en='Canadian-American writer, professor and literary critic, author of the memoir Bibliophobia.',
   cause='辅助自杀', extra_cn='她毕业于耶鲁大学，合著《The Ferrante Letters》，2025 年出版回忆录《Bibliophobia》，该书入围 2026 年普利策奖。'),
 'park-won-tak': dict(name_cn='朴元宅', name_en='Park Won-tak', country='韩国', age=90, date='2026-12-10',
   occ_cn=['政治人物','学者'], fields=['军政'], occ_en='South Korean politician and academic, member of the National Assembly',
   summary_en='South Korean politician and academic who served as a member of the National Assembly.', extra_cn=''),
 'abdelwahab-abdallah': dict(name_cn='阿卜杜勒瓦哈卜·阿卜杜拉', name_en='Abdelwahab Abdallah', country='突尼斯', age=86, date='2026-12-10',
   occ_cn=['政治人物','外交官'], fields=['军政'], occ_en='Tunisian politician and diplomat, former foreign minister',
   summary_en='Tunisian politician and diplomat who served as foreign minister.', extra_cn=''),
 'eamonn-holmes': dict(name_cn='伊蒙·霍姆斯', name_en='Eamonn Holmes', country='英国', age=67, date='2026-12-10',
   occ_cn=['电视主持人','记者'], fields=['传媒'], occ_en='Northern Irish television presenter and journalist',
   summary_en='Northern Irish television presenter and journalist.', extra_cn=''),
 'georges-lech': dict(name_cn='乔治·勒克', name_en='Georges Lech', country='法国', age=81, date='2026-12-10',
   occ_cn=['足球运动员'], fields=['体育'], occ_en='French footballer and forward',
   summary_en='French footballer who played as a forward for Lens, Reims and the national team.', extra_cn='他司职前锋，曾效力朗斯、兰斯并代表法国国家队出赛。'),
 'ivar-braut': dict(name_cn='伊瓦尔·布劳特', name_en='Ivar Braut', country='挪威', age=70, date='2026-12-10',
   occ_cn=['神学家','主教'], fields=['宗教'], occ_en='Norwegian theologian and bishop of the Diocese of Stavanger',
   summary_en='Norwegian theologian and former bishop of the Diocese of Stavanger.',
   extra_cn='他 1981 年受洗为牧师，2017 年至 2019 年担任斯塔万格教区主教。'),
 'luca-cumani': dict(name_cn='卢卡·库马尼', name_en='Luca Cumani', country='意大利', age=77, date='2026-12-10',
   occ_cn=['赛马驯马师','育马者'], fields=['体育'], occ_en='Italian thoroughbred racehorse trainer and breeder',
   summary_en='Italian thoroughbred racehorse trainer and breeder, winner of seven Classic races.',
   extra_cn='他出身赛马世家，1976 年起在英国纽马基特 Bedford House 马厩驯马至 2019 年，训练出 Kahyasi、High-Rise 两匹德比冠军。'),
 'josef-rihak': dict(name_cn='约瑟夫·日哈克', name_en='Josef Řihák', country='捷克', age=67, date='2026-12-10',
   occ_cn=['政治人物','兽医'], fields=['军政'], occ_en='Czech politician, senator and veterinarian',
   summary_en='Czech politician, senator, former mayor of Příbram and governor of the Central Bohemian Region.', extra_cn=''),
 'afanasijs-kuzmins': dict(name_cn='阿法纳西伊斯·库兹明斯', name_en='Afanasijs Kuzmins', country='拉脱维亚', age=79, date='2026-12-10',
   occ_cn=['射击运动员'], fields=['体育'], occ_en='Latvian sport shooter',
   summary_en='Latvian sport shooter, Olympic champion in 25-metre rapid-fire pistol in 1988.',
   extra_cn='他代表苏联获 1988 年汉城奥运会 25 米手枪速射金牌，1992 年巴塞罗那奥运会代表拉脱维亚获银牌。'),
 'christopher-curry-businessman': dict(name_cn='克里斯托弗·柯里', name_en='Christopher Curry', country='英国', age=80, date='2026-12-10',
   occ_cn=['商人','企业家'], fields=['商业'], occ_en='British businessman and co-founder of Acorn Computers',
   summary_en='British businessman who co-founded Acorn Computers.',
   extra_cn='他曾在 Sinclair Radionics 任职十三年，后与 Hermann Hauser、Andy Hopper 共同创办 Acorn Computers。'),
 'michael-j-obuchowski': dict(name_cn='迈克尔·J·奥布霍夫斯基', name_en='Michael J. Obuchowski', country='美国', age=74, date='2026-12-10',
   occ_cn=['政治人物'], fields=['军政'], occ_en='American politician and former Speaker of the Vermont House of Representatives',
   summary_en='American politician who served as Speaker of the Vermont House of Representatives from 1995 to 2001.',
   extra_cn='他 1972 年当选佛蒙特州众议院议员，1995 年至 2001 年任议长，2011 年转任州建筑与总务专员。'),
 'robert-singleton-activist': dict(name_cn='罗伯特·辛格尔顿', name_en='Robert Singleton', country='美国', age=90, date='2026-12-10',
   occ_cn=['民权活动家'], fields=['社科'], occ_en='American civil rights activist and participant in the Freedom Rides',
   summary_en='American civil rights activist who took part in the 1961 Freedom Rides.',
   extra_cn='他在 UCLA 求学期间参与民权运动，1961 年与妻子海伦参加密西西比自由乘车运动，后在 UCLA 与洛约拉玛丽蒙特大学教授经济学。'),
}

DOMESTIC = [
 dict(id='20261211-zhang-quan', date='2026-12-11', name='张铨', nameOrig='Zhang Quan', country='中国', age=62, fields=['文艺'], identity='中国、花鸟画家、美术教育家、教授', identityCN='中国、花鸟画家、美术教育家、教授', identityEn='Chinese flower-and-bird painter, art educator and professor at the China Academy of Art', summary='Chinese flower-and-bird painter and art educator, professor at the China Academy of Art, who died at age 62.', summaryCN='著名花鸟画家、美术教育家、中国美术学院教授张铨因病于 2026 年 12 月 11 日在杭州逝世，享年 62 岁。', bio='张铨（1964 年—2026 年 12 月 11 日），江苏苏州人，著名花鸟画家、美术教育家，中国美术学院中国画学院教授、博士生导师、花鸟画系主任，「哲匠奖」获得者，民革党员。2026 年 12 月 11 日 00 时 52 分，因病医治无效在浙江杭州去世，享年 62 岁。\n\n张铨 1982 年毕业于苏州工艺美术学校绘画专业并留校任教，1988 年考入中国美术学院中国画系花鸟专业，1992 年毕业后进入苏州国画院，1995 年任专职画师，2004 年调入中国美术学院任教。他长期从事花鸟画创作与教学，作品继承中国传统花鸟画精髓，并在技法与意境上有所创新，形成个人艺术风格。\n\n他担任中国美术家协会会员、浙江省民革逸仙书画院常务副院长等职务，培养了大量花鸟画人才。中国美术学院中国画学院发布讣告，对其逝世表示沉痛悼念。', bioEn='Zhang Quan (1964 – December 11, 2026) was a renowned Chinese flower-and-bird painter and art educator, professor and doctoral supervisor at the China Academy of Art, and head of its flower-and-bird painting department. He died in Hangzhou at age 62 after an illness.', facts=['职业：花鸟画家、美术教育家', '任职：中国美术学院中国画学院教授', '死因：因病', '享年：62 岁'], factsEn=['Chinese flower-and-bird painter and art educator', 'Professor at the China Academy of Art', 'Died after an illness'], source='中国美术学院中国画学院讣告 / 界面新闻 / 腾讯新闻（2026-12-11）', causeOfDeath='因病', wikipedia=''),
 dict(id='20261210-zhang-qingrong', date='2026-12-10', name='张青荣', nameOrig='Zhang Qingrong', country='中国', age=94, fields=['学术'], identity='中国、哲学教授、欧洲哲学史学者', identityCN='中国、哲学教授、欧洲哲学史学者', identityEn='Chinese philosophy professor and scholar of European philosophy at Nankai University', summary='Chinese philosophy professor and scholar of European philosophy at Nankai University, who died at age 94.', summaryCN='南开大学哲学院退休教师张青荣教授因病于 2026 年 12 月 10 日在天津逝世，享年 94 岁，长期深耕欧洲哲学史研究与教学。', bio='张青荣（曾用笔名张庆荣，1934 年 12 月 1 日—2026 年 12 月 10 日），河北曲阳人，南开大学哲学院退休教授。因病于 2026 年 12 月 10 日在天津逝世，享年 94 岁。\n\n张青荣 1956 年毕业于天津市第一女子中学，同年考入中国人民大学哲学系，1961 年毕业后分配到南开大学任教。1962 年、1963 年连续两年赴北京大学哲学系，跟随贺麟教授、熊伟教授进修欧洲哲学史。返校后长期在西方哲学教研室任教，承担欧洲哲学史的教学与科研工作，深耕 17、18 世纪英法哲学研究，改革开放后培养欧洲哲学史方向研究生十余名。\n\n她与冒从虎、王勤田合著的《欧洲哲学通史（上下册）》于 1985 年由南开大学出版社出版，是上世纪 80 年代国内较早面世的欧洲哲学史专著，获国家教委优秀教材二等奖，多次重印，至今仍是多所高校哲学专业教学及考研的重要参考书。', bioEn='Zhang Qingrong (December 1, 1934 – December 10, 2026) was a Chinese philosophy professor at Nankai University and a scholar of European philosophy. She died in Tianjin at age 94 after an illness. Her co-authored History of European Philosophy was a widely used textbook in China.', facts=['职业：哲学教授、欧洲哲学史学者', '任职：南开大学哲学院', '死因：因病', '代表作：《欧洲哲学通史》'], factsEn=['Chinese philosophy professor', 'Professor at Nankai University', 'Scholar of European philosophy'], source='南开大学哲学院讣告 / 津云 / 今日头条（2026-12-11）', causeOfDeath='因病', wikipedia=''),
 dict(id='20261210-qian-wenlu', date='2026-12-10', name='钱文鲁', nameOrig='Qian Wenlu', country='中国', age=94, fields=['学术'], identity='中国、大学行政管理者、上海外国语大学原副校长', identityCN='中国、大学行政管理者、上海外国语大学原副校长', identityEn='Chinese university administrator and former vice president of Shanghai International Studies University', summary='Chinese university administrator and former vice president of Shanghai International Studies University, who died at age 94.', summaryCN='上海外国语大学原副校长钱文鲁因病于 2026 年 12 月 10 日在上海逝世，享年 94 岁，曾捐出 20 万元个人积蓄支持学校教育事业。', bio='钱文鲁（1933 年—2026 年 12 月 10 日），上海外国语大学原副校长。因病医治无效，于 2026 年 12 月 10 日凌晨 3 时在上海逝世，享年 94 岁。遵照本人生前遗愿，丧事一切从简。\n\n钱文鲁 1960 年毕业于上海外国语学院英语外贸系。1960 年至 1987 年，在上海外国语学院外贸外语系任辅导员、党支部书记；1988 年至 1993 年任上海外国语大学副校长。\n\n2018 年 10 月，钱文鲁将个人积蓄 20 万元捐赠给上海外国语大学教育发展基金会，用于支持学校教育事业发展。上海外国语大学离退休工作处发布讣告，对其逝世表示沉痛悼念。', bioEn='Qian Wenlu (1933 – December 10, 2026) was a Chinese university administrator and former vice president of Shanghai International Studies University. He died in Shanghai at age 94 after an illness. In 2018 he donated 200,000 yuan to the university education development foundation.', facts=['职业：大学行政管理者', '职务：上海外国语大学原副校长', '死因：因病', '公益：捐赠 20 万元支持教育'], factsEn=['Chinese university administrator', 'Former vice president of Shanghai International Studies University', 'Donated 200,000 yuan to support education'], source='上海外国语大学离退休工作处 / 澎湃新闻（2026-12-11）', causeOfDeath='因病', wikipedia=''),
 dict(id='20261207-zhang-zhong', date='2026-12-07', name='张忠', nameOrig='Zhang Zhong', country='中国', age=58, fields=['科技','学术'], identity='中国、力学教授、纳米复合材料专家', identityCN='中国、力学教授、纳米复合材料专家', identityEn='Chinese mechanics professor and expert on nanocomposite materials at the University of Science and Technology of China', summary='Chinese mechanics professor and nanocomposite materials expert at the University of Science and Technology of China, who died at age 58.', summaryCN='中国科学技术大学近代力学系教授、纳米复合材料专家张忠因突发疾病于 2026 年 12 月 7 日在外学术交流期间逝世，享年 58 岁。', bio='张忠（1968 年—2026 年 12 月 7 日），中国科学技术大学工程科学学院近代力学系教授、博士生导师，中国复合材料学会第二届监事会监事。因突发疾病，于 2026 年 12 月 7 日在外学术交流期间不幸逝世，享年 58 岁。遗体告别仪式于 12 月 11 日在厦门举行。\n\n张忠先后在中国科学技术大学近代力学系获得固体力学学士、硕士和博士学位，1997 年至 1998 年在德国卡尔斯鲁厄研究中心和英国卢瑟福实验室联合培养，2000 年成为德国洪堡学者，2001 年获德国 Sofja Kovalevskaja Award 青年科学家奖。2005 年回国后，曾任国家纳米科学中心纳米系统与多级次制造重点实验室主任；2022 年起任中国科学技术大学讲席教授。\n\n他长期致力于纳米复合材料力学及结构功能一体化纳米复合材料应用研究，在界面力学行为、多尺度结构设计与性能调控等方面取得系统性成果，推动纳米复合防污闪涂层材料和纳米复合超黑材料实现工程化应用。曾获国家杰出青年科学基金资助，入选国家百千万人才工程，享受国务院政府特殊津贴。', bioEn='Zhang Zhong (1968 – December 7, 2026) was a Chinese mechanics professor and nanocomposite materials expert at the University of Science and Technology of China. He died while on an academic exchange at age 58. His research focused on nanocomposite mechanics and structural-functional integrated materials.', facts=['职业：力学教授、纳米复合材料专家', '任职：中国科学技术大学近代力学系', '死因：突发疾病', '荣誉：国家杰青、国务院政府特殊津贴'], factsEn=['Chinese mechanics professor and nanocomposite materials expert', 'Professor at the University of Science and Technology of China', 'Died suddenly while on academic exchange'], source='中国科学技术大学工程科学学院讣告 / 百度百科（2026-12-11）', causeOfDeath='突发疾病', wikipedia=''),
]

CN_DATE = re.compile(r'(\d{4})-(\d{2})-(\d{2})')
def cn_date(date):
    m = CN_DATE.match(str(date or ''))
    return f'{m.group(1)} 年 {int(m.group(2))} 月 {int(m.group(3))} 日' if m else '2026 年'

def bio_en_from_detail(slug):
    txt = DETAILS.get(slug, {}).get('text', '')
    start = txt.find('key obituary facts')
    end = txt.find('Verified from source:')
    if start < 0:
        return ''
    part = txt[start:end if end > start else start + 5000]
    part = re.sub(r'\s+', ' ', part).strip()
    return part[:1400]

def make_rec(**kw):
    base = dict(obit=True, portrait=None, region=kw.get('country'), verified=True,
                causeCategory='', fields=kw.get('fields'), identity=kw.get('identity'),
                identityCN=kw.get('identityCN'), identityEn=kw.get('identityEn'),
                summary=kw.get('summary'), summaryCN=kw.get('summaryCN'),
                bio=kw.get('bio'), bioEn=kw.get('bioEn'), facts=kw.get('facts'),
                factsEn=kw.get('factsEn'), source=kw.get('source'),
                causeOfDeath=kw.get('causeOfDeath',''), wikipedia=kw.get('wikipedia',''))
    base.update(kw)
    return base

def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    files = ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
             'data/obits.js','archive-data/archive-index.js']
    for f in files:
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-daily1211-' + ts))

    records = []
    for slug, meta in META.items():
        date = meta['date']; name_cn = meta['name_cn']; name_en = meta['name_en']
        age = meta['age']; country = meta['country']; occ = meta['occ_cn']; fields = meta['fields']
        cause = meta.get('cause', '')
        ident = country + '、' + '、'.join(occ[:2])
        date_cn = cn_date(date)
        head = f'{name_cn}（{name_en}），{ident}，于 {date_cn} 逝世' + (f'，享年 {age} 岁' if age else '') + '。'
        extra = meta.get('extra_cn', '')
        bio_cn = head + ('\n\n' + extra if extra else '')
        if cause:
            bio_cn += '\n\n据公开资料，死因为' + cause + '。'
        facts = ['职业：' + '、'.join(occ[:2])]
        if cause:
            facts.append('死因：' + cause)
        url = DETAILS.get(slug, {}).get('url', f'https://www.dead-people.com/{slug}')
        records.append(make_rec(
            id=f'{date.replace("-","")}-{slug}', date=date, name=name_cn, nameOrig=name_en,
            country=country, age=age, fields=fields, identity=ident, identityCN=ident,
            identityEn=meta['occ_en'], summary=meta['summary_en'], summaryCN=head,
            bio=bio_cn, bioEn=bio_en_from_detail(slug), facts=facts, factsEn=[meta['summary_en']],
            source=f'dead-people.com（{date}）', causeOfDeath=cause, wikipedia=url))
    for d in DOMESTIC:
        records.append(make_rec(**d))

    print('构建', len(records), '条:', [(r['date'], r['name']) for r in records])

    at = (BASE/'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    assert len(add) == len(records), '有重复 id'
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE/'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-10/11 增量更新；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('archive', len(arr), '+', len(add))

    dt = (BASE/'data/deaths.js').read_text(encoding='utf-8')
    dd = json.loads(re.search(r'window\.DEATHS_DATA\s*=\s*(\{.*\})\s*;?\s*$', dt, re.S).group(1))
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
    (BASE/'data/deaths.js').write_text('window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    pv, rest = dd['rows'][:50], dd['rows'][50:]
    (BASE/'data/deaths-preview.js').write_text('window.DEATHS_PREVIEW = ' + json.dumps({'cols':cols,'rows':pv,'meta':{'total':len(dd['rows']),'count':len(pv)}}, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    (BASE/'data/deaths-rest.js').write_text('window.DEATHS_REST = ' + json.dumps({'cols':cols,'rows':rest}, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('deaths', len(dd['rows']), '+', len(home), 'preview', len(pv), 'rest', len(rest))

    ot = (BASE/'data/obits.js').read_text(encoding='utf-8')
    od = json.loads(re.search(r'window\.OBITS_DATA\s*=\s*(\{.*\})\s*;?\s*$', ot, re.S).group(1))
    dom_ids = {d['id'] for d in DOMESTIC}
    for r in add:
        cn = r['bio'].strip()
        en = (r['summary'] + '\n\n' + r['bioEn'][:900]).strip()
        level = '媒体讣告' if r['id'] in dom_ids else '资料汇编·媒体节选'
        od[r['id']] = {'level':level, 'source':r['source'], 'textCN':cn, 'textEn':en, 'text':cn}
    (BASE/'data/obits.js').write_text('window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('obits', len(od), '+', len(add))

    itxt = (BASE/'archive-data/archive-index.js').read_text(encoding='utf-8')
    idx = json.loads(re.search(r'window\.ARCHIVE_INDEX\s*=\s*(\{.*\})\s*;?\s*$', itxt, re.S).group(1))
    y = next(y for y in idx['years'] if y['year'] == '2026')
    idx['total'] += len(add); y['count'] += len(add)
    for r in add:
        for fld in r['fields']:
            y['fields'][fld] = y['fields'].get(fld, 0) + 1
        c = r['country']
        if c:
            y['topCountries'][c] = y['topCountries'].get(c, 0) + 1
    y['dateMax'] = max(y['dateMax'], max(r['date'] for r in add))
    (BASE/'archive-data/archive-index.js').write_text('window.ARCHIVE_INDEX = ' + json.dumps(idx, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('index', y['count'], idx['total'], y['dateMax'])

if __name__ == '__main__':
    main()
