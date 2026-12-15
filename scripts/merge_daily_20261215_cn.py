#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录中文网络 2026-12-15 前后发布讣告的过世人物，并修正拉奥尼死因。

新增人物（7 位）：
1) 徐一华 — 12-15 逝世，天准科技创始人（当天多家中文媒体报道）；
2) 赵早儿 — 12-15 家人发布讣告，10-31 意外离世，26 岁短剧演员（热搜）；
3) 李扶中 — 12-15 秦之声发布消息，12-10 逝世，秦腔表演艺术家；
4) 近藤和久 — 12-15 KADOKAWA《高达ACE》发布讣闻，12-11 逝世，日本高达漫画家；
5) 钱新民 — 12-15 山东大学新闻网讣告，12-13 逝世，微生物学家；
6) 戴闺柱 — 近日中华医学会心血管病学分会讣告，12-13 逝世，心血管病学专家；
7) 阿拉·维索茨卡 — 12-14 逝世，乌克兰国家歌剧院芭蕾舞演员（中文媒体报道）。

死因修正：拉奥尼·梅图克蒂雷（20261214-raoni-metuktire）补充确切死因
“消化系统癌症”（巴西媒体/参考消息 12-15 报道），原记为“死因未公开”。

已确认汤晓鸥为逝世三周年纪念、李梅杰斯/黄琦等本站已收录，不重复补录。
敏感人物剔除：无。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 dict(id='20261215-xu-yihua', date='2026-12-15', name='徐一华', nameOrig='Xu Yihua', country='中国', age=48,
   fields=['商业','科技'], identity='中国企业家、天准科技创始人', identityCN='中国企业家、天准科技创始人',
   identityEn='Chinese entrepreneur and founder of TZTEK (Suzhou Tiansun Technology)',
   summary='Chinese entrepreneur and founder of machine-vision company TZTEK, who died at age 48.',
   summaryCN='天准科技创始人、实际控制人徐一华于 2026 年 12 月 15 日在上海因病逝世，享年 48 岁。',
   bio='徐一华（1978 年 9 月—2026 年 12 月 15 日），浙江人，中国企业家，天准科技（688003.SH）创始人、实际控制人、原董事长，高级工程师，博士学历，享受国务院政府特殊津贴专家。\n\n他 16 岁考入北京理工大学计算机专业，硕士毕业后进入微软亚洲研究院任助理研究员，并成为北理工首位获得“微软学者奖学金”的博士。2005 年 12 月，他创立北京天准科技有限责任公司，2009 年迁至苏州成立苏州天准科技股份有限公司，2019 年成为科创板首批上市企业。他秉持实业报国理念，带领公司深耕“AI+工业”，聚焦半导体芯片、算力设施、智能终端与机器人领域，为我国机器视觉产业发展和技术进步作出贡献。他多次向母校捐资助教，2025 年捐资设立美道基金推动科教事业。2026 年 1 月辞去总经理职务、10 月辞去董事长等职。2026 年 12 月 15 日，他因病医治无效在上海逝世。',
   bioEn='Xu Yihua (September 1978 – December 15, 2026) was a Chinese entrepreneur and founder of TZTEK (688003.SH), a leading machine-vision and industrial AI equipment company. A PhD graduate of Beijing Institute of Technology and a former researcher at Microsoft Research Asia, he founded TZTEK in 2005 and led it to a STAR Market listing in 2019. He died in Shanghai after an illness at age 48.',
   facts=['职业：企业家、天准科技创始人', '身份：科创板首批上市企业创办人', '荣誉：国务院政府特殊津贴专家', '死因：因病'],
   factsEn=['Chinese entrepreneur', 'Founder of TZTEK', 'STAR Market listed company founder', 'Died after an illness'],
   source='天准科技公告 / 中证网 / 澎湃新闻（2026-12-15）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://www.cs.com.cn/ssgs/01/2026/12/15/detail_2026121510059459.html', level='媒体讣告'),

 dict(id='20261031-zhao-zaoer', date='2026-10-31', name='赵早儿', nameOrig='Zhao Zaoer', country='中国', age=26,
   fields=['影视'], identity='中国短剧演员', identityCN='中国短剧演员',
   identityEn='Chinese short-drama actress',
   summary='Chinese short-drama actress who died in an accident at age 26, announced by her family on December 15.',
   summaryCN='西安籍短剧演员赵早儿于 2026 年 10 月 31 日在外地因意外离世，年仅 26 岁，家人于 12 月 15 日发布讣告。',
   bio='赵早儿（2000 年 5 月 31 日—2026 年 10 月 31 日），出生于陕西西安，毕业于中国传媒大学 2019 级表演本科，中国短剧演员。\n\n她早期参演过《这个狄公子有点皮》，以及《新生》（饰王雪）、《白日梦与她》（饰田楚）等长剧，后转向短剧赛道，产量极高，与多位男演员合作古装、穿越、重生、年代等题材作品。红果短剧显示她拥有 14.8 万粉丝、3301 万赞，共有 64 部短剧作品，其中 2 部达成 10 亿播放，今年有 19 部主演短剧上线。2026 年 12 月 15 日，家人发布讣告，确认她已于 10 月 31 日在外地因意外不幸离世，终年 26 岁，但未透露具体死因。“赵早儿离世”当日冲上热搜，追思告别仪式于 12 月 16 日在西安举行。',
   bioEn='Zhao Zaoer (May 31, 2000 – October 31, 2026) was a Chinese short-drama actress from Xi’an and a 2019 undergraduate of the Communication University of China. She appeared in longer dramas such as A New Life and later starred in dozens of short dramas, with 64 works and 14.8 million likes on the Hongguo platform. Her family announced on December 15 that she had died in an accident on October 31, aged 26.',
   facts=['职业：短剧演员', '毕业院校：中国传媒大学', '作品：64 部短剧、今年 19 部主演上线', '死因：意外（具体未透露）'],
   factsEn=['Chinese short-drama actress', 'Graduate of the Communication University of China', 'Starred in dozens of short dramas', 'Died in an accident at age 26'],
   source='家人讣告 / 大皖新闻 / 澎湃新闻（2026-12-15）', causeOfDeath='意外（具体未透露）', causeCategory='意外', wikipedia='https://www.thepaper.cn/newsDetail_forward_34703557', level='媒体讣告'),

 dict(id='20261210-li-fuzhong', date='2026-12-10', name='李扶中', nameOrig='Li Fuzhong', country='中国', age=80,
   fields=['文艺'], identity='中国秦腔表演艺术家、二级演员', identityCN='中国秦腔表演艺术家、二级演员',
   identityEn='Chinese Qinqiang opera performer and second-class actor',
   summary='Chinese Qinqiang opera artist and second-class actor, who died at age 80.',
   summaryCN='著名秦腔表演艺术家、二级演员李扶中于 2026 年 12 月 10 日逝世，享年 80 岁，消息于 12 月 15 日由“秦之声”发布。',
   bio='李扶中（1947 年—2026 年 12 月 10 日），陕西扶风人，二级演员，著名秦腔表演艺术家。生前系中国戏剧家协会会员、陕西省戏剧家协会会员、宝鸡市戏剧家协会理事、宝鸡市陈仓区戏剧工作者协会主席、宝鸡县八届政协委员、宝鸡市十届人大代表等。\n\n他 1958 年起先后学艺于扶风县戏剧训练班、兴平红旗剧校，主工文武须生，师承西府名家杨晓华、晋新安、沈勤学，并得乔新贤、贠宗翰等名家教诲，继承西府秦腔苍凉质朴的艺术特质，形成唱腔苍劲有力、慷慨悲壮的独特风格。先后就职于青海省海南藏族自治州秦剧团、陕西省长武县剧团、宝鸡县剧团，曾任长武县剧团团长、宝鸡县剧团团长、书记。代表作有《出棠邑》《闯宫抱斗》《金沙滩》《下河东》《杀庙》《杀驿》《哭祖庙》等，曾获 1993 年陕西省秦腔流派唱腔大赛一等奖、1999 年陕西省“百佳演员”称号。',
   bioEn='Li Fuzhong (1947 – December 10, 2026) was a renowned Chinese Qinqiang opera artist and second-class actor from Fufeng, Shaanxi. Specializing in the wen-wu xusheng role, he inherited the rugged Xifu Qinqiang style and served as head of several county troupes. His representative works include Chu Tangyi, Chuangong Budou and Xia Hedong. He died at age 80.',
   facts=['职业：秦腔表演艺术家、二级演员', '行当：文武须生', '代表作：《闯宫抱斗》《下河东》', '荣誉：陕西省“百佳演员”'],
   factsEn=['Chinese Qinqiang opera artist', 'Specialized in wen-wu xusheng roles', 'Known for Chuangong Budou and Xia Hedong', 'Died at age 80'],
   source='秦之声 / 腾讯新闻（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://so.html5.qq.com/page/real/search_news?docid=70000021_9356b2086ad36852', level='媒体讣告'),

 dict(id='20261211-kondo-kazuhisa', date='2026-12-11', name='近藤和久', nameOrig='近藤和久 / Kazuhisa Kondo', country='日本', age=67,
   fields=['文艺'], identity='日本漫画家、机械设计师', identityCN='日本漫画家、机械设计师',
   identityEn='Japanese manga artist and mechanical designer known for Gundam UC series',
   summary='Japanese manga artist known for decades of Gundam Universal Century works, who died at age 67.',
   summaryCN='日本高达漫画家、机械设计师近藤和久于 2026 年 12 月 11 日逝世，享年 67 岁，讣闻由 KADOKAWA《高达 ACE》于 12 月 15 日发布。',
   bio='近藤和久（1959 年 4 月 2 日—2026 年 12 月 11 日），出生于日本爱知县丰田市，漫画家、机械设计师。1984 年以短篇《THE MACHINE》获 Comic BomBom 新人赏大赏，同年正式出道，11 月起《MS 战记》在 Comic BomBom 连载，首次把高达写成“士兵的记录”。\n\n此后四十年他几乎只画宇宙世纪（UC）系列，代表作包括《机动战士 Z 高达》漫画版、《吉翁的再兴》系列、《机动战士高达 0079》（全 12 卷）、《新吉翁的再兴》《吉翁的再兴 Remnant One》《MS 战记 REBOOT》《Operation: Troy》《ANAHEIM RECORD》等。他以浓厚的军事写实画风和对兵器的重武装改修著称，被称为“近藤版 MS”，其中“ゲー・ドライ”（近藤版卡碧尼）等机体已被 ROBOT 魂等商品化。生前最后一部连载《机动战士高达 0079 Episode Luna II》于 2024 年 1 月结束。2026 年 12 月 15 日，KADOKAWA《高达 ACE》编辑部发布讣闻；他逝世当日恰逢其 1993 年作品集《GO AHEAD》超复刻纪念展在大宫开幕。',
   bioEn='Kazuhisa Kondo (April 2, 1959 – December 11, 2026) was a Japanese manga artist and mechanical designer born in Toyota, Aichi. Debuting in 1984, he spent four decades drawing Gundam Universal Century series, known for his heavily realistic military style and redesigned mobile suits. His works include Mobile Suit Gundam 0079, The Revival of Zeon and MS Senki REBOOT. KADOKAWA announced his death on December 15.',
   facts=['职业：漫画家、机械设计师', '领域：高达宇宙世纪（UC）系列', '代表作：《吉翁的再兴》《机动战士高达 0079》', '享年：67 岁'],
   factsEn=['Japanese manga artist and mechanical designer', 'Four decades of Gundam UC works', 'Known for The Revival of Zeon and Mobile Suit Gundam 0079', 'Died at age 67'],
   source='KADOKAWA《高达ACE》讣告 / 腾讯新闻（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://news.qq.com/rain/a/20261215A0FVXB00', level='官方发布·媒体节选'),

 dict(id='20261213-qian-xinmin', date='2026-12-13', name='钱新民', nameOrig='Qian Xinmin', country='中国', age=89,
   fields=['科技','学术'], identity='中国微生物学家、山东大学教授', identityCN='中国微生物学家、山东大学教授',
   identityEn='Chinese microbiologist and professor at Shandong University',
   summary='Chinese microbiologist and pioneer of photoautotrophic microorganism research in China, who died at age 89.',
   summaryCN='著名微生物学家、山东大学微生物技术研究院退休教授钱新民于 2026 年 12 月 13 日在济南逝世，享年 89 岁。',
   bio='钱新民（1937 年 1 月—2026 年 12 月 13 日），中国共产党党员，著名微生物学家，山东大学微生物技术研究院退休教授，我国光能自养微生物研究的早期开拓者之一。他 1959 年 8 月参加工作，2003 年 9 月退休。\n\n作为老一辈微生物学科带头人，他推动微生物技术国家重点实验室获批筹建并奠定关键基础，曾任该实验室首任主任（1995—1997），先后担任山东大学教务长、微生物研究所所长、微生物系主任、生命科学学院首任院长、教育部生物学教学指导委员会委员、中国微生物学会副理事长、山东微生物学会理事长等职，曾获“全国劳动模范”称号。他为国家培养了一大批微生物学专业人才。2026 年 12 月 13 日 19 时 42 分，他因病医治无效在济南逝世。',
   bioEn='Qian Xinmin (January 1937 – December 13, 2026) was a renowned Chinese microbiologist and retired professor at Shandong University, an early pioneer of photoautotrophic microorganism research in China. He was the first director of the State Key Laboratory of Microbial Technology and served in senior academic posts including dean of the School of Life Sciences. He died in Jinan after an illness at age 89.',
   facts=['职业：微生物学家、教授', '任职：山东大学微生物技术研究院', '职务：微生物技术国家重点实验室首任主任', '荣誉：全国劳动模范'],
   factsEn=['Chinese microbiologist and professor', 'Shandong University', 'First director of the State Key Laboratory of Microbial Technology', 'National Model Worker'],
   source='山东大学新闻网讣告（2026-12-15）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://www.view.sdu.edu.cn/info/1003/215610.htm', level='媒体讣告'),

 dict(id='20261213-dai-guizhu', date='2026-12-13', name='戴闺柱', nameOrig='Dai Guizhu', country='中国', age=94,
   fields=['医药'], identity='中国心血管病学专家、教授', identityCN='中国心血管病学专家、教授',
   identityEn='Chinese cardiologist and professor at Union Hospital, Huazhong University of Science and Technology',
   summary='Chinese cardiologist who wrote the first Chinese guideline for heart failure prevention and treatment, who died at age 94.',
   summaryCN='著名心血管病学专家、华中科技大学同济医学院附属协和医院原心内科主任戴闺柱教授于 2026 年 12 月 13 日逝世，享年 94 岁。',
   bio='戴闺柱（1932 年 11 月—2026 年 12 月 13 日），出生于上海，我国著名心血管病学专家，华中科技大学同济医学院附属协和医院原心血管内科主任、心血管研究所副所长，中华医学会心血管病学分会第二届委员会委员、第三至五届常务委员。\n\n她 1955 年毕业于武汉医学院医疗系，1957 年起在协和医院工作，1980 年赴瑞典、美国留学，是获得美国国际医学基金会奖学金的第一位中国学者。她长期致力于心力衰竭、冠心病和高血压的研究与防治，执笔编写了第一版中国心衰防治指南，组织并领导“高血压最佳治疗研究”“中国心脏研究-1（CCS-1）”等重大科研项目。曾获 1997 年卫生部科技进步三等奖、1998 年卫生部科技进步一等奖、2001 年国家科技进步奖二等奖，并荣获中国高血压防治突出贡献奖、中华医学会心血管病学分会鲐背荣誉。据中华医学会心血管病学分会讣告，她因病医治无效于 2026 年 12 月 13 日逝世。',
   bioEn='Dai Guizhu (November 1932 – December 13, 2026) was a renowned Chinese cardiologist and former director of cardiology at Union Hospital, Huazhong University of Science and Technology. She authored the first Chinese guideline for heart failure prevention and treatment and led major national research projects on hypertension and coronary heart disease. She won the National Science and Technology Progress Award (second class) and died at age 94.',
   facts=['职业：心血管病学专家、教授', '任职：华中科技大学协和医院原心内科主任', '贡献：执笔首版中国心衰防治指南', '荣誉：国家科技进步奖二等奖'],
   factsEn=['Chinese cardiologist and professor', 'Former cardiology director at Union Hospital', 'Authored first Chinese heart failure guideline', 'Won National Science and Technology Progress Award'],
   source='中华医学会心血管病学分会讣告 / 澎湃新闻（2026-12-15）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://www.thepaper.cn/newsDetail_forward_34702278', level='媒体讣告'),

 dict(id='20261214-visotska-alla', date='2026-12-14', name='阿拉·维索茨卡', nameOrig='Alla Visotska', country='乌克兰', age=62,
   fields=['文艺'], identity='乌克兰芭蕾舞演员、导演', identityCN='乌克兰芭蕾舞演员、导演',
   identityEn='Ukrainian ballerina and director at the National Opera of Ukraine',
   summary='Ukrainian ballerina and director at the National Opera of Ukraine, who died after a long illness at age 62.',
   summaryCN='乌克兰国家歌剧院前芭蕾舞演员、导演、乌克兰文化功勋工作者阿拉·维索茨卡于 2026 年 12 月 14 日在长期患病后去世，享年 62 岁。',
   bio='阿拉·维索茨卡（1964 年 1 月 24 日—2026 年 12 月 14 日），出生于巴克拉诺夫-波塔波夫的芭蕾世家，乌克兰国家歌剧院前芭蕾舞演员、导演、乌克兰文化功勋工作者。\n\n她 1982 年毕业于基辅国立舞蹈学院，此后在塔拉斯·舍甫琴科乌克兰国家歌剧院舞台表演 20 余年，演出剧目涵盖古典与现代剧目中的特色角色。退休后她留在剧院担任导演，不仅确保演出顺利进行，还在演员登台前给予支持，将生命中的大部分时光奉献给剧院。据乌克兰国家歌剧院新闻处，她在长期患病后去世，享年 62 岁。',
   bioEn='Alla Visotska (January 24, 1964 – December 14, 2026) was a Ukrainian ballerina and director at the Taras Shevchenko National Opera of Ukraine. A graduate of the Kyiv State Choreographic Institute, she performed for over 20 years and later worked as a director at the theatre. She died after a long illness at age 62.',
   facts=['职业：芭蕾舞演员、导演', '任职：乌克兰国家歌剧院', '荣誉：乌克兰文化功勋工作者', '死因：长期患病'],
   factsEn=['Ukrainian ballerina and director', 'National Opera of Ukraine', 'Merited Culture Worker of Ukraine', 'Died after a long illness'],
   source='乌克兰国家歌剧院新闻处 / UA.NEWS 中文（2026-12-14）', causeOfDeath='长期患病', causeCategory='疾病', wikipedia='https://ua.news/cn/culture/pomerla-kolishnia-artistka-baletu-natsionalnoyi-operi-alla-visotska', level='资料汇编·媒体节选'),
]

# 拉奥尼死因修正（参考消息/巴西媒体 12-15 报道：消化系统癌症，9 月起居家姑息治疗）
RAONI_ID = '20261214-raoni-metuktire'
RAONI_FIX = dict(
    causeOfDeath='消化系统癌症',
    causeCategory='疾病',
    bio_old_tail='死因未公开。',
    bio_new_tail='据巴西媒体 12 月 15 日报道，他患有消化系统癌症，自 2026 年 9 月起接受居家姑息治疗，由家人与医疗团队陪伴。',
)

def make_rec(p):
    base = dict(obit=True, portrait=None, region=p.get('country'), verified=True,
                causeCategory=p.get('causeCategory',''), fields=p.get('fields'),
                identity=p.get('identity'), identityCN=p.get('identityCN'),
                identityEn=p.get('identityEn'), summary=p.get('summary'),
                summaryCN=p.get('summaryCN'), bio=p.get('bio'), bioEn=p.get('bioEn'),
                facts=p.get('facts'), factsEn=p.get('factsEn'), source=p.get('source'),
                causeOfDeath=p.get('causeOfDeath',''), wikipedia=p.get('wikipedia',''))
    base.update({k:v for k,v in p.items() if k != 'level'})
    return base

def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    files = ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
             'data/obits.js','archive-data/archive-index.js']
    for f in files:
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-cn1215-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    print('构建', len(records), '条:', [(r['date'], r['name']) for r in records])

    # ---- archive ----
    at = (BASE/'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    assert len(add) == len(records), '存在重复 id，请检查候选人物'
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    for r in arr:
        if r['id'] == RAONI_ID:
            r['causeOfDeath'] = RAONI_FIX['causeOfDeath']
            r['causeCategory'] = RAONI_FIX['causeCategory']
            if r['bio'].rstrip().endswith(RAONI_FIX['bio_old_tail']):
                r['bio'] = r['bio'].rstrip()[:-len(RAONI_FIX['bio_old_tail'])] + RAONI_FIX['bio_new_tail']
            r['source'] = r.get('source','') + ' / 参考消息（2026-12-15）'
    (BASE/'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-15 中文网络讣告增量更新；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('archive', len(arr), '+', len(add))

    # ---- deaths ----
    dt = (BASE/'data/deaths.js').read_text(encoding='utf-8')
    dd = json.loads(re.search(r'window\.DEATHS_DATA\s*=\s*(\{.*\})\s*;?\s*$', dt, re.S).group(1))
    cols = dd['cols']; ci = {c:i for i,c in enumerate(cols)}
    home = []
    for r in add:
        home.append([r['id'], r['date'], r['name'], r['nameOrig'], r['country'], r['age'], r['fields'],
            r['identity'], r['summaryCN'], r['bio'], r['facts'], None, None, r['source'], r['region'], True,
            r['causeOfDeath'], r['causeCategory'], r['wikipedia'], r['identityEn'], r['summary'], r['bioEn'], r['factsEn']])
    exh = {row[0] for row in dd['rows']}
    home = [h for h in home if h[0] not in exh]
    dd['rows'] = home + dd['rows']
    dd['rows'].sort(key=lambda r: str(r[ci['date']] or ''), reverse=True)
    for row in dd['rows']:
        if row[0] == RAONI_ID:
            row[ci['causeOfDeath']] = RAONI_FIX['causeOfDeath']
            row[ci['causeCategory']] = RAONI_FIX['causeCategory']
            b = row[ci['bio']] or ''
            if b.rstrip().endswith(RAONI_FIX['bio_old_tail']):
                row[ci['bio']] = b.rstrip()[:-len(RAONI_FIX['bio_old_tail'])] + RAONI_FIX['bio_new_tail']
    (BASE/'data/deaths.js').write_text('window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('deaths', len(dd['rows']), '+', len(home))

    # ---- obits ----
    ot = (BASE/'data/obits.js').read_text(encoding='utf-8')
    od = json.loads(re.search(r'window\.OBITS_DATA\s*=\s*(\{.*\})\s*;?\s*$', ot, re.S).group(1))
    for p, r in zip(PEOPLE, records):
        if r['id'] in od:
            continue
        cn = r['bio'].strip()
        en = (r['bioEn'] or r['summary']).strip()
        od[r['id']] = {'level': p['level'], 'source': r['source'], 'textCN': cn, 'textEn': en, 'text': cn}
    if RAONI_ID in od:
        e = od[RAONI_ID]
        for k in ('textCN','text'):
            b = e.get(k,'') or ''
            if b.rstrip().endswith(RAONI_FIX['bio_old_tail']):
                e[k] = b.rstrip()[:-len(RAONI_FIX['bio_old_tail'])] + RAONI_FIX['bio_new_tail']
        e['source'] = e.get('source','') + ' / 参考消息（2026-12-15）'
    (BASE/'data/obits.js').write_text('window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('obits', len(od), '+', len(records))

    # ---- index ----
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

    # 统一走 canonical splitter：重建首屏/后台分片并刷新 SRI。
    import split_deaths
    split_deaths.main()

if __name__ == '__main__':
    main()
