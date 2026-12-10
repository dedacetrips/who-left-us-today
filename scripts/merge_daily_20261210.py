#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-09 / 12-10 新过世人物与讣告。

两个数据源：
1) dead-people.com 12-09/10 归档 18 条；
2) 国内及近两天发布讣告的热点人物 5 条：
   樊亚平（兰州大学教授）、周彤（清华大学教授）、黄裳裳（阜阳师大教授）、
   马驰（原沈阳军区空军政委）、北村总一朗（日本《大搜查线》演员）。

生成中英双语字段（中文 bio 纯中文）+ 讣告，写入全站数据并按日期降序重建分片。
"""
import json, re, sys, shutil, datetime

BASE = '/workspace/memento-web'
DETAILS = json.load(open('/tmp/dp_1210_details.json', encoding='utf-8'))

# ---------- dead-people 18 条手工校订表 ----------
META = {
 # ---- 12-10 ----
 'ian-robertson-rugby-union-born-1945': dict(name_cn='伊恩·罗伯逊', name_en='Ian Robertson', country='苏格兰', age=81,
   occ_cn=['橄榄球运动员'], fields=['体育'], occ_en='Scottish rugby union player',
   summary_en='Scottish rugby union player who represented Scotland.'),
 'laljit-singh-bhullar': dict(name_cn='拉尔吉特·辛格·布拉尔', name_en='Laljit Singh Bhullar', country='印度', age=None,
   occ_cn=['政治人物'], fields=['军政'], occ_en='Indian politician, Punjab MLA and former minister',
   summary_en='Indian politician, member of the Punjab Legislative Assembly and former state minister.', cause='自杀'),
 # ---- 12-09 ----
 'v-mullaivendhan': dict(name_cn='V·穆莱文丹', name_en='V. Mullaivendhan', country='印度', age=81,
   occ_cn=['政治人物'], fields=['军政'], occ_en='Indian politician, member of the Tamil Nadu Legislative Assembly',
   summary_en='Indian politician and member of the Tamil Nadu Legislative Assembly.'),
 'eder-pacheco': dict(name_cn='埃德尔·帕切科', name_en='Eder Pacheco', country='巴西', age=49,
   occ_cn=['足球运动员','教练'], fields=['体育'], occ_en='Brazilian footballer and manager',
   summary_en='Brazilian footballer and manager.'),
 'ginette-kolinka': dict(name_cn='吉内特·科林卡', name_en='Ginette Kolinka', country='法国', age=101,
   occ_cn=['作家','大屠杀幸存者'], fields=['文艺'], occ_en='French writer and Auschwitz-Birkenau survivor',
   summary_en='French writer and Auschwitz-Birkenau survivor who spent decades bearing witness to the Holocaust.'),
 'cesar-trelles': dict(name_cn='塞萨尔·特雷莱斯', name_en='César Trelles', country='秘鲁', age=90,
   occ_cn=['牙科医生','政治人物'], fields=['其他'], occ_en='Peruvian dental surgeon and politician',
   summary_en='Peruvian dental surgeon and politician.'),
 'peter-mcdougall': dict(name_cn='彼得·麦克杜格尔', name_en='Peter McDougall', country='英国', age=79,
   occ_cn=['编剧'], fields=['文艺'], occ_en='Scottish television playwright',
   summary_en='Scottish television playwright.'),
 'dominique-von-burg': dict(name_cn='多米尼克·冯·堡', name_en='Dominique von Burg', country='瑞士', age=80,
   occ_cn=['记者'], fields=['文艺'], occ_en='Swiss journalist',
   summary_en='Swiss journalist.'),
 'jeroen-overbeek': dict(name_cn='耶鲁恩·奥弗贝克', name_en='Jeroen Overbeek', country='荷兰', age=60,
   occ_cn=['新闻主播','记者'], fields=['文艺'], occ_en='Dutch news presenter and journalist',
   summary_en='Dutch news presenter, best known as an anchor of NOS Journaal.', cause='癌症'),
 'marcos-abrahao': dict(name_cn='马科斯·阿布拉昂', name_en='Marcos Abrahão', country='巴西', age=64,
   occ_cn=['政治人物','市长'], fields=['军政'], occ_en='Brazilian politician and mayor of Rio Bonito',
   summary_en='Brazilian politician and mayor of Rio Bonito, a former military police officer.', cause='枪击'),
 'michael-lord': dict(name_cn='迈克尔·洛德', name_en='Michael Lord', country='英国', age=88,
   occ_cn=['政治人物'], fields=['军政'], occ_en='British politician, former Member of Parliament',
   summary_en='British politician and former Member of Parliament.'),
 'yoshikatsu-nakayama': dict(name_cn='中山义胜', name_en='Yoshikatsu Nakayama', country='日本', age=81,
   occ_cn=['政治人物'], fields=['军政'], occ_en='Japanese politician',
   summary_en='Japanese politician.', cause='心力衰竭'),
 'b-s-saroja': dict(name_cn='B·S·萨罗贾', name_en='B. S. Saroja', country='印度', age=97,
   occ_cn=['演员'], fields=['文艺'], occ_en='Indian film actress',
   summary_en='Indian film actress.'),
 'bishan-lal-saini': dict(name_cn='比尚·拉尔·赛尼', name_en='Bishan Lal Saini', country='印度', age=70,
   occ_cn=['政治人物'], fields=['军政'], occ_en='Indian politician from Haryana',
   summary_en='Indian politician from Haryana.'),
 'rossella-izzo': dict(name_cn='罗塞拉·伊佐', name_en='Rossella Izzo', country='意大利', age=73,
   occ_cn=['配音演员','导演','编剧'], fields=['文艺'], occ_en='Italian voice actress, film director and screenwriter',
   summary_en='Italian voice actress and dubbing director, the Italian voice of Meryl Streep.', cause='跌倒并发症'),
 'piyal-de-silva': dict(name_cn='皮亚尔·德席尔瓦', name_en='Piyal De Silva', country='斯里兰卡', age=None,
   occ_cn=['海军将领'], fields=['军政'], occ_en='Sri Lankan naval officer, former Commander of the Navy',
   summary_en='Sri Lankan naval officer who served as Commander of the Sri Lanka Navy.'),
 'felix-perera': dict(name_cn='费利克斯·佩雷拉', name_en='Felix Perera', country='斯里兰卡', age=81,
   occ_cn=['政治人物','部长'], fields=['军政'], occ_en='Sri Lankan politician and former minister',
   summary_en='Sri Lankan politician and former government minister.'),
 'ted-williams-american-football-coach': dict(name_cn='泰德·威廉姆斯', name_en='Ted Williams', country='美国', age=83,
   occ_cn=['橄榄球教练'], fields=['体育'], occ_en='American football coach',
   summary_en='American football coach.'),
}

# ---------- 国内及近两天发布讣告的热点人物 5 条 ----------
DOMESTIC = [
 dict(id='20261210-fan-yaping', date='2026-12-10', name='樊亚平', nameOrig='Fan Yaping', country='中国', age=57,
   fields=['学术'], identity='中国、新闻传播学者、教授', identityCN='中国、新闻传播学者、教授',
   identityEn='Chinese journalism and communication scholar, professor at Lanzhou University',
   summary='Chinese journalism scholar and professor at Lanzhou University, a leading researcher on journalist Fan Changjiang.',
   summaryCN='知名新闻传播学者、兰州大学新闻与传播学院教授樊亚平于 2026 年 12 月 10 日在兰州逝世，享年 57 岁，是国内范长江研究领域的代表性学者。',
   bio='樊亚平（1969 年 3 月—2026 年 12 月 10 日），男，汉族，甘肃正宁人，中共党员，知名新闻传播学者，兰州大学新闻与传播学院教授、博士生导师，兰州大学萃英学者。2026 年 12 月 10 日凌晨 3 时，因病医治无效在兰州逝世，享年 57 岁。\n\n樊亚平 1991 年毕业于兰州大学中文系，后在该校新闻与传播学院攻读硕士、在中国人民大学新闻学院获新闻学博士学位，并进入复旦大学新闻学院从事博士后研究。2001 年 4 月入职兰州大学，历任讲师、副教授、教授，2017 年遴选为博士生导师，曾任新闻传播学一级学科负责人、学位评定分委员会主席、院学术委员会主任。2009 年赴美国依阿华大学访学一年，2017 年赴台湾政治大学交流。\n\n他一生深耕新闻传播教育与新闻史学研究，主攻马克思主义新闻理论、中国共产党新闻思想史、新闻从业者心态史与职业化史、范长江研究，被学界誉为全国范长江研究领域最好的学者之一。发表学术论文 90 余篇，出版独著 3 部、参编 2 部。代表作《中国新闻从业者职业认同研究（1815—1927）》被方汉奇评价为「一部早期新闻从业者的心灵史」，《中国新闻从业者职业心态史（1912—1949）》被吴廷俊誉为「一部别样的中国近现代新闻史」。他作为特邀专家参与编写《马克思主义新闻观十二讲》，2009 年被确定为「甘肃省领军人才」。\n\n他从教二十余载，以身立教、诲人不倦，被师生称为「拼命三郎」，培养了大批新闻传播人才。遵照家属意愿，丧事从简，12 月 12 日在兰州市殡仪馆举行告别仪式。',
   bioEn='Fan Yaping (March 1969 – December 10, 2026) was a Chinese journalism and communication scholar, professor and doctoral supervisor at Lanzhou University, and a leading researcher on the journalist Fan Changjiang. He died in Lanzhou at age 57 after a prolonged illness. He published over 90 academic papers and three monographs.',
   facts=['职业：新闻传播学者、大学教授', '任职：兰州大学新闻与传播学院', '死因：因病', '代表领域：范长江研究、新闻从业者心态史'],
   factsEn=['Chinese journalism scholar and university professor', 'Professor at Lanzhou University', 'Leading researcher on Fan Changjiang'],
   source='兰州大学讣告 / 澎湃新闻 / 传媒茶话会（2026-12-10）', causeOfDeath='因病', wikipedia=''),

 dict(id='20261114-zhou-tong', date='2026-11-14', name='周彤', nameOrig='Zhou Tong', country='中国', age=62,
   fields=['科技'], identity='中国、控制理论专家、教授', identityCN='中国、控制理论专家、教授',
   identityEn='Chinese control theory expert and professor at Tsinghua University',
   summary='Chinese control theorist and professor at Tsinghua University, IEEE Fellow and recipient of the National Science Fund for Distinguished Young Scholars.',
   summaryCN='国家杰青、清华大学自动化系教授周彤因突发意外于 2026 年 11 月 14 日逝世，终年 62 岁，长期从事鲁棒控制与系统辨识研究。',
   bio='周彤（1964 年 10 月—2026 年 11 月 14 日），男，汉族，中共党员，湖南新宁人，清华大学自动化系教授、博士生导师，国家杰出青年科学基金获得者。因突发意外，于 2026 年 11 月 14 日逝世，终年 62 岁。清华大学自动化系于 12 月 8 日发布讣告。\n\n周彤 1984 年 7 月毕业于成都电讯工程学院自动控制专业，1988 年获电子科技大学硕士学位，1991 年获日本金泽大学电气与电子工程硕士学位，1994 年获日本大阪大学产业机械专业工学博士学位，后在北京航空航天大学从事博士后研究，1997 年至 1999 年任日本东京工业大学助理教授。1999 年 7 月调入清华大学自动化系，2000 年 8 月晋升教授，2001 年获批博士生导师，长期担任自动化系学术委员会主席。\n\n他长期从事鲁棒控制与滤波、面向控制的系统辨识、网络化系统建模与控制、磁悬浮技术、基因调控网络建模与分析等研究，获教育部提名国家科学技术奖自然科学奖一等奖、中国自动化学会自然科学奖一等奖。曾担任 IEEE Transactions on Automatic Control 与 Automatica 副主编，是电气电子工程师学会会士、中国自动化学会会士。遵照家属意愿，后事从简。',
   bioEn='Zhou Tong (October 1964 – November 14, 2026) was a Chinese control theorist and professor at Tsinghua University, an IEEE Fellow and recipient of the National Science Fund for Distinguished Young Scholars. He died in an accident at age 62. His research covered robust control, system identification and networked control systems.',
   facts=['职业：控制理论专家、大学教授', '任职：清华大学自动化系', '死因：突发意外', '荣誉：国家杰青、IEEE Fellow'],
   factsEn=['Chinese control theorist and university professor', 'Professor at Tsinghua University', 'IEEE Fellow'],
   source='清华大学自动化系讣告 / 澎湃新闻（2026-12-08）', causeOfDeath='突发意外', wikipedia=''),

 dict(id='20261209-huang-changshang', date='2026-12-09', name='黄裳裳', nameOrig='Huang Changshang', country='中国', age=82,
   fields=['学术'], identity='中国、文学教授、全国人大代表', identityCN='中国、文学教授、全国人大代表',
   identityEn='Chinese literature professor and former National People’s Congress deputy',
   summary='Chinese literature professor at Fuyang Normal University and former National People’s Congress deputy, who died at age 82.',
   summaryCN='阜阳师范大学文学院退休教授、第十届全国人大代表黄裳裳因病于 2026 年 12 月 9 日在阜阳逝世，享年 82 岁。',
   bio='黄裳裳（1944 年 9 月—2026 年 12 月 9 日），女，安徽合肥人，生于湖北五峰县，无党派人士，阜阳师范大学文学院退休教授、原阜阳师范学院中文系教授，第八届、第九届、第十届安徽省人大代表，第十届全国人大代表。因病于 2026 年 12 月 9 日凌晨 4 时在阜阳逝世，享年 82 岁。\n\n黄裳裳 1966 年毕业于合肥师范学院中文系，1967 年 5 月分配至颍上县第二中学任教，1978 年 7 月调入阜阳师范学院中文系任教，1997 年获评教授职称。从教数十年，她治学严谨、追求卓越，恪尽职守、勤勉务实，心系集体、率先垂范，展现了心系国家与人民、矢志教育事业的崇高品格。遗体告别仪式于 12 月 11 日在阜阳市殡仪馆举行。',
   bioEn='Huang Changshang (September 1944 – December 9, 2026) was a Chinese literature professor at Fuyang Normal University and a deputy to the tenth National People’s Congress. She died in Fuyang at age 82 after an illness.',
   facts=['职业：文学教授', '任职：阜阳师范大学文学院', '死因：因病', '职务：第十届全国人大代表'],
   factsEn=['Chinese literature professor', 'Professor at Fuyang Normal University', 'Deputy to the National People’s Congress'],
   source='阜阳师范大学文学院讣告 / 颍州晚报（2026-12-09）', causeOfDeath='因病', wikipedia=''),

 dict(id='20261121-ma-chi', date='2026-11-21', name='马驰', nameOrig='Ma Chi', country='中国', age=94,
   fields=['军政'], identity='中国、军方将领', identityCN='中国、军方将领',
   identityEn='Chinese military officer, former political commissar of the Shenyang Military Region Air Force',
   summary='Chinese military officer, former political commissar of the Shenyang Military Region Air Force, who died at age 94.',
   summaryCN='副大军区职离休干部、原沈阳军区空军政治委员马驰因病于 2026 年 11 月 21 日在沈阳逝世，享年 94 岁。',
   bio='马驰，副大军区职离休干部、原沈阳军区空军政治委员。据新华社 2026 年 12 月 10 日消息，马驰同志因病医治无效，于 2026 年 11 月 21 日在沈阳逝世，享年 94 岁。',
   bioEn='Ma Chi was a Chinese military officer and former political commissar of the Shenyang Military Region Air Force. According to Xinhua, he died in Shenyang on November 21, 2026, at age 94 after an illness.',
   facts=['职业：军方将领', '职务：原沈阳军区空军政治委员', '死因：因病', '享年：94 岁'],
   factsEn=['Chinese military officer', 'Former political commissar of the Shenyang Military Region Air Force'],
   source='新华社 / 澎湃新闻（2026-12-10）', causeOfDeath='因病', wikipedia=''),

 dict(id='20261125-kitamura-soichiro', date='2026-11-25', name='北村总一朗', nameOrig='Kitamura Sōichirō', country='日本', age=91,
   fields=['文艺'], identity='日本、演员', identityCN='日本、演员',
   identityEn='Japanese actor, best known for the television series "Dai Sōsa Sen" (The Great Search)',
   summary='Japanese actor best known for playing police chief Kanda in the hit TV series "Dai Sōsa Sen" (The Great Search).',
   summaryCN='日本资深演员北村总一朗因胰腺癌于 2026 年 11 月 25 日在家中逝世，享年 91 岁，因在日剧《大搜查线》中饰演神田署长广为人知。',
   bio='北村总一朗（Kitamura Sōichirō），日本资深演员。因胰腺癌于 2026 年 11 月 25 日在家中逝世，享年 91 岁。12 月 9 日，与他结婚 39 年的妻子、演员矶边万沙子通过事务所及官方博客正式发布讣闻，称已遵照遗愿由近亲低调举行葬礼与告别式。\n\n北村总一朗大学毕业后投身演艺事业，长期隶属剧团昴，以舞台剧演出为主，同时活跃于电视剧、电影及综艺节目。1997 年因在富士电视台经典日剧《大搜查线》中饰演湾岸警察署署长神田总一朗，以略带迷糊、幽默逗趣的表演深入人心，成为其代表性角色。他还参演北野武执导的电影《Outrage》，晚年跨足舞台剧导演。\n\n他一生饱受病痛折磨，曾罹患前列腺癌、心律不整、肝癌复发、急性胰腺炎及喉头癌，2023 年又发现胰腺肿瘤，却始终没有放弃工作。2025 年 5 月仍在抗病期间亲自执导舞台剧《普通的生活 长崎篇》，2026 年 9 月上映的电影《大搜查线 N.E.W.》成为其遗作。妻子在讣闻中公开了他 80 岁时写下、生前未曾发表的长文《伞寿的忏悔》，回顾半生与疾病共处的心路历程。',
   bioEn='Kitamura Sōichirō was a Japanese veteran actor best known for playing police chief Kanda in the 1997 hit TV series "Dai Sōsa Sen" (The Great Search). He died of pancreatic cancer at home on November 25, 2026, at age 91. His wife announced the news on December 9.',
   facts=['职业：演员', '代表角色：《大搜查线》神田总一朗署长', '死因：胰腺癌', '享年：91 岁'],
   factsEn=['Japanese actor', 'Known for "Dai Sōsa Sen" (The Great Search)', 'Died of pancreatic cancer'],
   source='中时新闻网 / 所属事务所讣闻（2026-12-09）', causeOfDeath='胰腺癌', wikipedia=''),

 dict(id='20261208-xu-runsan', date='2026-12-08', name='许润三', nameOrig='Xu Runsan', country='中国', age=100,
   fields=['医学'], identity='中国、中医妇科专家、国医大师', identityCN='中国、中医妇科专家、国医大师',
   identityEn='Chinese gynecologist of traditional Chinese medicine, master of national medicine',
   summary='Chinese gynecologist of traditional Chinese medicine and one of the third batch of National Medical Masters, who died at age 100.',
   summaryCN='第三届国医大师、著名中医妇科专家许润三因病于 2026 年 12 月 8 日在北京逝世，享年 100 岁，为中日友好医院中医妇科创建者。',
   bio='许润三（1926 年 10 月—2026 年 12 月 8 日），江苏阜宁人，第三届国医大师、首都国医名师、著名中医妇科专家，中日友好医院中医妇科创建者、原主任、主任医师，全国老中医药专家学术经验继承工作指导老师，享受国务院政府特殊津贴专家。因病于 2026 年 12 月 8 日 8 时 57 分在北京逝世，享年 100 岁。\n\n许润三 1944 年师从苏北名医崔省三先生，从医近八十载。1984 年调入中日友好医院，创建中医妇科并任科室主任。他以《伤寒论》四逆散加味治疗输卵管阻塞性不孕症，形成系统诊疗方案，1987 年获国家中医药管理局科技进步二等奖。2017 年获第三届「国医大师」称号，2022 年获「最美医生」称号。\n\n先生医风朴实，处方药少、价廉、效佳，年近百岁仍坚持出诊，一生以济世救人为念，桃李遍于杏林。他的逝世是中医妇科界与中医药事业的重大损失。送别仪式于 12 月 14 日在昌平殡仪馆举行。',
   bioEn='Xu Runsan (October 1926 – December 8, 2026) was a renowned Chinese gynecologist of traditional Chinese medicine, one of the third batch of National Medical Masters, and founder of the TCM gynecology department at China-Japan Friendship Hospital. He died in Beijing at age 100 after an illness.',
   facts=['职业：中医妇科专家、国医大师', '任职：中日友好医院中医妇科创建者', '死因：因病', '享年：100 岁'],
   factsEn=['Chinese TCM gynecologist and National Medical Master', 'Founder of TCM gynecology at China-Japan Friendship Hospital'],
   source='中国中医药报 / 国医大师许润三工作室讣告（2026-12-09）', causeOfDeath='因病', wikipedia=''),

 dict(id='20261208-zheng-rongda', date='2026-12-08', name='郑荣达', nameOrig='Zheng Rongda', country='中国', age=90,
   fields=['文艺'], identity='中国、音乐史学家、乐律学家', identityCN='中国、音乐史学家、乐律学家',
   identityEn='Chinese music historian, temperaments scholar and music educator',
   summary='Chinese music historian and temperaments scholar at Wuhan Conservatory of Music, who died at age 90.',
   summaryCN='著名中国音乐史学家、乐律学家郑荣达因病于 2026 年 12 月 8 日在广州逝世，享年 90 岁，曾研制中国首台数字式电子节拍机。',
   bio='郑荣达，著名中国音乐史学家、乐律学家、音乐教育家，武汉音乐学院音乐学系教授。因病于 2026 年 12 月 8 日 10 时 34 分在广州逝世，享年 90 岁。\n\n郑荣达曾任中国律学学会会长、中国声学学会湖北分会常务理事，毕生致力于中国音乐史、乐律学、音乐考古学、音乐声学、和声学、乐器学的教学与研究，曾获湖北省「有突出贡献专家」称号，并享受湖北省政府专项津贴。他研制的中国首台数字式电子节拍机荣获湖北省科技成果奖；论文《结合音的新概念》获湖北省自然科学成果优秀论文奖；作为文化部科研项目「中国乐律学史」课题组成员，负责「朱载堉异径管律」的研究与制作；多次受邀参与复制曾侯乙编钟等出土古乐器的鉴定与评估工作。\n\n他著有《声律乐调别论》，发表《试探先秦双音编钟的设计构想》《曾侯乙「复制编钟」的音律定位研究》等重要学术成果，融合乐律学、声学、数学、考古学，构建「实证数据」「理论推导」「实践验证」的三重论证体系，填补传统乐律学与现代声学结合的空白。2005 年至 2023 年发起并参与「东亚乐律学会」的学术交流活动，推动乐律学理论教学由经验型传授转向跨学科实证研究。遵照遗愿及家属意愿，丧事从简。',
   bioEn='Zheng Rongda was a prominent Chinese music historian, temperaments scholar and music educator at Wuhan Conservatory of Music. He died in Guangzhou on December 8, 2026, at age 90. He developed China’s first digital electronic metronome and served as president of the Chinese Temperaments Society.',
   facts=['职业：音乐史学家、乐律学家', '任职：武汉音乐学院教授', '死因：因病', '成就：研制中国首台数字式电子节拍机'],
   factsEn=['Chinese music historian and temperaments scholar', 'Professor at Wuhan Conservatory of Music', 'Developed China’s first digital electronic metronome'],
   source='武汉音乐学院讣告 / 极目新闻（2026-12-08）', causeOfDeath='因病', wikipedia=''),

 dict(id='20261207-peng-chengyi', date='2026-12-07', name='彭成一', nameOrig='Peng Chengyi', country='中国', age=108,
   fields=['科技'], identity='中国、航空发动机专家', identityCN='中国、航空发动机专家',
   identityEn='Chinese aeronautical engine expert, pioneer of China’s aero-engine industry',
   summary='Chinese aeronautical engine expert and pioneer of China’s aero-engine industry, who died at age 108.',
   summaryCN='我国航空发动机事业开拓者、冲压发动机技术引领者彭成一于 2026 年 12 月 7 日在南京逝世，享年 108 岁，为南京航空航天大学动力学院教授。',
   bio='彭成一（1919 年—2026 年 12 月 7 日），江苏溧阳人，中国共产党党员，我国航空发动机事业的开拓者、著名航空发动机专家，冲压发动机技术的引领者，南京航空航天大学动力学院教授。于 2026 年 12 月 7 日凌晨 1 时 15 分在南京逝世，享年 108 岁。\n\n彭成一 1942 年毕业于西南联合大学航空工程系，1945 年作为派往英国学习航空喷气发动机技术的 13 名留学生之一，赴罗尔斯·罗伊斯发动机制造公司进修两年，1947 年回国。1952 年参与筹建南京航空工业专科学校（南京航空航天大学前身），成为建校初期最早的一批教员之一，历任发动机系主任、院学术委员会副主任。\n\n他是南航航空发动机专业的创建者，把报废的歼六飞机发动机改装成连续工作的 5000 马力气源，在全国航空类高校中率先建成发动机实验室，主持建成大型连续式气源装置和吸气式超声速风洞，建成国内高校首座小型高超声速风洞。二十世纪六十年代与其他教授合作研制超音速冲压发动机取得成功，受到钱学森高度评价，并在钱学森建议下创办南航冲压发动机专业。他主持完成「空天飞机动力系统研究」「高超声速进气道」等国家高技术研究课题，培养出一批我国进气道技术领域的顶尖专家，1992 年获部颁「突出贡献的老专家」称号。',
   bioEn='Peng Chengyi (1919 – December 7, 2026) was a pioneering Chinese aeronautical engine expert and a leader in ramjet technology, professor at Nanjing University of Aeronautics and Astronautics. He died in Nanjing at age 108. A graduate of Southwest Associated University, he helped found China’s aero-engine education and research.',
   facts=['职业：航空发动机专家、大学教授', '任职：南京航空航天大学动力学院', '死因：因病', '享年：108 岁'],
   factsEn=['Chinese aeronautical engine expert and university professor', 'Professor at Nanjing University of Aeronautics and Astronautics', 'Pioneer of China’s aero-engine industry'],
   source='南京航空航天大学讣告 / 香港新闻网（2026-12-09）', causeOfDeath='因病', wikipedia=''),
]

CN_DATE = re.compile(r'(\d{4})-(\d{2})-(\d{2})')
def cn_date(date):
    m = CN_DATE.match(str(date or ''))
    return f'{m.group(1)} 年 {int(m.group(2))} 月 {int(m.group(3))} 日' if m else '2026 年'

MONTHS = {'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,'July':7,
          'August':8,'September':9,'October':10,'November':11,'December':12}
def parse_date(paras):
    for p in paras[:2]:
        m = re.search(r'died on ((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+2026)', p, re.I)
        if m:
            dm = re.search(r'(\w+)\s+(\d{1,2}),?\s+2026', m.group(1), re.I)
            if dm and dm.group(1).capitalize() in MONTHS:
                return f'2026-{MONTHS[dm.group(1).capitalize()]:02d}-{int(dm.group(2)):02d}'
    return ''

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
    for f in ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
              'data/obits.js','archive-data/archive-index.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-daily1210-{ts}')

    records = []
    # ---- dead-people 18 条 ----
    for d in DETAILS:
        s = d['slug']
        if s not in META:
            print('  跳过未校订条目:', s)
            continue
        meta = META[s]
        date = parse_date(d['paras'])
        name_cn = meta['name_cn']; name_en = meta['name_en']
        age, country = meta['age'], meta['country']
        occ_cn, fields = meta['occ_cn'], meta['fields']
        ident = country + '、'.join(occ_cn[:2])
        date_cn = cn_date(date)
        cause = meta.get('cause', '')
        head = f'{name_cn}（{name_en}），{country}{"、".join(occ_cn[:2])}，于 {date_cn} 逝世' + (f'，享年 {age} 岁' if age else '') + '。'
        bio_cn = head + ('\n\n据公开资料，死因为' + cause + '。' if cause else '')
        sum_cn = head
        bio_en = ' '.join(d['paras'][:8])[:1200]
        facts_cn = ['职业：' + '、'.join(occ_cn[:2])] + ([f'死因：{cause}'] if cause else [])
        src = f'dead-people.com（{date}）'
        rec = make_rec(id=f'{date.replace("-","")}-{s}', date=date, name=name_cn, nameOrig=name_en,
            country=country, age=age, fields=fields, identity=ident, identityCN=ident,
            identityEn=meta['occ_en'], summary=meta['summary_en'], summaryCN=sum_cn,
            bio=bio_cn, bioEn=bio_en, facts=facts_cn, factsEn=[meta['summary_en']],
            source=src, causeOfDeath=cause, wikipedia=d['url'])
        records.append(rec)
    # ---- 国内及近两天讣告 5 条 ----
    for d in DOMESTIC:
        records.append(make_rec(**d))

    print(f'构建 {len(records)} 条:', [(r['date'], r['name']) for r in records])

    # ---- archive ----
    at = open(f'{BASE}/archive-data/2026.js', encoding='utf-8').read()
    arr, _ = json.JSONDecoder().raw_decode(at[at.index('['):])
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    open(f'{BASE}/archive-data/2026.js', 'w', encoding='utf-8').write(
        '// 2026 年逝世人物（12-09/10 增量更新；按日期降序）\n'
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
    dom_ids = {d['id'] for d in DOMESTIC}
    for r in add:
        cn = r['bio']
        en = r['summary'] + '\n\n' + r['bioEn'][:900]
        is_dom = r['id'] in dom_ids
        level = '媒体讣告' if is_dom else '资料汇编·媒体节选'
        od[r['id']] = {'level':level, 'source':r['source'], 'textCN':cn.strip(), 'textEn':en.strip(), 'text':cn.strip()}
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
