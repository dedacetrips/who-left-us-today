#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-22/23 遗漏的 17 位过世人物及讣告，并修复 deaths.js 的 obit 标记。

来源：dead-people.com 详情页（抓取于 2026-12-23）、中华书局官方讣告（经澎湃新闻/今日头条）、
      黑龙江省牡丹江市军队离退休干部休养所讣告（经澎湃新闻）、中新网/澎湃新闻伊斯特伍德报道。
三路去重（id / 中文名 / 英文名）确认 17 位均为本站新人物。

同期修复：历史补录脚本将 deaths.js 的 obit 列写成 None，导致 494 条有讣告正文的记录
在详情页不显示「阅读讣告原文」按钮。本脚本按 data/obits.js 有正文的 id 全集回写 obit=True，
再调用 split_deaths.main() 重建首屏/后台分片并自动刷新 SRI 清单。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ==================== 12-22 国际 ====================
 dict(id='20261222-clint-eastwood', date='2026-12-22', name='克林特·伊斯特伍德', nameOrig='Clint Eastwood', country='美国', age=96,
   fields=['影视','军政'], identity='美国演员、导演、制片人，两届奥斯卡最佳导演',
   identityCN='好莱坞传奇影人「东木先生」', identityEn='American actor and film director, two-time Oscar winner',
   summary='美国著名演员、导演，两度获奥斯卡最佳导演与最佳影片，于加州卡梅尔家中安详离世，享年96岁。',
   summaryCN='好莱坞传奇演员、导演克林特·伊斯特伍德于 2026 年 12 月 22 日在加州卡梅尔家中因自然原因安详离世，享年 96 岁。',
   bio='克林特·伊斯特伍德（Clint Eastwood，1930 年 5 月 31 日—2026 年 12 月 22 日），美国演员、导演、制片人，出生于旧金山，被中国影迷昵称为「东木先生」。\n\n其家族发言人苏茜·阿伦斯（Susie Arons）证实，他在加利福尼亚州卡梅尔的牧场家中因自然原因安详离世，葬礼安排不对外公开，家属建议以支持其长期投入的慈善事业代替送花。\n\n他早年以西部剧集《皮鞭》崭露头角，1960 年代因主演赛尔乔·莱昂内「镖客三部曲」中的「无名客」成为国际影星，1970—80 年代以《肮脏的哈里》系列塑造了影史经典的硬汉警探形象。转型导演后，凭《不可饶恕》（1992）与《百万美元宝贝》（2004）两度同时斩获奥斯卡最佳影片与最佳导演，其他代表作包括《廊桥遗梦》《神秘河》《硫磺岛来信》《美国狙击手》《萨利机长》等。1986 年他当选卡梅尔市市长，任期两年。2024 年执导的《二号陪审员》为其最后一部导演作品。',
   bioEn='Clint Eastwood (May 31, 1930 – December 22, 2026) was an American actor, director and producer. Family spokeswoman Susie Arons confirmed that he died peacefully of natural causes at his ranch in Carmel-by-the-Sea, California, at age 96; funeral arrangements were private.\n\nHe rose to fame in the Western TV series Rawhide and became an international star as the Man with No Name in Sergio Leone\'s Dollars Trilogy, later defining the antihero inspector in the Dirty Harry films. As a director he won two Academy Awards for Best Picture and Best Director for Unforgiven (1992) and Million Dollar Baby (2004). He also served as mayor of Carmel-by-the-Sea from 1986 to 1988. His final film as director was Juror No. 2 (2024).',
   facts=['职业：演员、导演、制片人','代表作：《镖客三部曲》《肮脏的哈里》《不可饶恕》《百万美元宝贝》','荣誉：两届奥斯卡最佳导演、最佳影片','曾任：加州卡梅尔市市长','享年：96 岁'],
   factsEn=['Actor, director and producer','Two-time Academy Award winner for Best Director and Best Picture','Former mayor of Carmel-by-the-Sea','Died at age 96'],
   source='中新网、澎湃新闻、Dead-People.com（2026-12-23）', causeOfDeath='自然原因', causeCategory='', wikipedia='https://www.dead-people.com/clint-eastwood', level='媒体报道·多方核实'),

 dict(id='20261222-alvin-plantinga', date='2026-12-22', name='阿尔文·普兰廷加', nameOrig='Alvin Plantinga', country='美国', age=94,
   fields=['社科','宗教'], identity='美国哲学家、神学家，归正认识论代表人物',
   identityCN='当代基督教哲学代表人物', identityEn='American philosopher and theologian',
   summary='美国著名哲学家、神学家，归正认识论与宗教哲学代表人物，享年94岁。',
   summaryCN='美国哲学家阿尔文·普兰廷加于 2026 年 12 月 22 日逝世，享年 94 岁。',
   bio='阿尔文·普兰廷加（Alvin Carl Plantinga，1932 年 11 月 15 日—2026 年 12 月 22 日），美国哲学家、神学家，出生于密歇根州安娜堡，是归正认识论（Reformed epistemology）的领军人物。\n\n他于耶鲁大学获哲学博士学位，1958 年起任教于韦恩州立大学，1963—1982 年任教于卡尔文学院，后任圣母大学约翰·A·奥布莱恩哲学讲席教授及卡尔文大学荣休教授，并与同仁共同创立基督教哲学家学会。其代表作包括《上帝与他心》《获保证的基督教信仰》（Warranted Christian Belief）等，曾获古根海姆奖学金、坦普顿奖与尼古拉斯·雷舍尔系统哲学奖。',
   bioEn='Alvin Carl Plantinga (November 15, 1932 – December 22, 2026) was an American philosopher and theologian, a leading figure in Reformed epistemology. He held emeritus appointments at the University of Notre Dame and Calvin University, co-founded the Society of Christian Philosophers, and received the Templeton Prize. His works include God and Other Minds and Warranted Christian Belief.',
   facts=['职业：哲学家、神学家','学派：归正认识论','任职：圣母大学、卡尔文大学','荣誉：坦普顿奖','享年：94 岁'],
   factsEn=['Philosopher and theologian','Reformed epistemology','Templeton Prize recipient','Died at age 94'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/alvin-plantinga', level='资料汇编·媒体节选'),

 dict(id='20261222-william-kennedy', date='2026-12-22', name='威廉·肯尼迪', nameOrig='William Kennedy', country='美国', age=98,
   fields=['文艺','传媒'], identity='美国作家、记者，普利策小说奖得主',
   identityCN='《铁草》作者、奥尔巴尼文学代表', identityEn='American writer and journalist, Pulitzer Prize winner',
   summary='美国作家、记者，1984年凭小说《铁草》获普利策小说奖，享年98岁。',
   summaryCN='美国作家、记者威廉·肯尼迪于 2026 年 12 月 22 日逝世，享年 98 岁。',
   bio='威廉·肯尼迪（William Joseph Kennedy，1928 年 1 月 16 日—2026 年 12 月 22 日），美国小说家、记者，出生于纽约州奥尔巴尼，长期以家乡奥尔巴尼为创作背景，写下以爱尔兰裔美国人费兰家族为核心的一系列小说。\n\n其 1983 年出版的小说《铁草》（Ironweed）于 1984 年获普利策小说奖，其他作品包括《墨水车》《莱格斯》《比利·费兰最伟大的比赛》《罗斯科》等。他还曾获麦克阿瑟天才奖、古根海姆奖学金与美国国家书评人协会奖，并在纽约州立大学奥尔巴尼分校任教。',
   bioEn='William Joseph Kennedy (January 16, 1928 – December 22, 2026) was an American writer and journalist born in Albany, New York. His 1983 novel Ironweed won the 1984 Pulitzer Prize for Fiction. He also received a MacArthur Fellowship and the National Book Critics Circle Award, and taught at the University at Albany.',
   facts=['职业：小说家、记者','代表作：《铁草》（Ironweed）','荣誉：1984 年普利策小说奖、麦克阿瑟奖','享年：98 岁'],
   factsEn=['Novelist and journalist','Pulitzer Prize for Fiction (1984)','MacArthur Fellow','Died at age 98'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/william-kennedy-author', level='资料汇编·媒体节选'),

 dict(id='20261222-bernard-bosquier', date='2026-12-22', name='贝尔纳·博斯基耶', nameOrig='Bernard Bosquier', country='法国', age=84,
   fields=['体育'], identity='法国足球运动员，圣埃蒂安与马赛名宿、1966年世界杯国脚',
   identityCN='法国足球名宿', identityEn='French footballer, 1966 World Cup defender',
   summary='法国后卫，曾效力圣埃蒂安、马赛并代表法国队出战1966年世界杯，享年84岁。',
   summaryCN='法国足球名宿贝尔纳·博斯基耶于 2026 年 12 月 22 日逝世，享年 84 岁。',
   bio='贝尔纳·博斯基耶（Bernard Bosquier，1942 年 6 月 19 日—2026 年 12 月 22 日），法国足球运动员，司职后卫，出生于托农莱班。\n\n他职业生涯始于奥莱奥林匹克，1961 年加盟索肖，后转投马赛并成为圣埃蒂安与马赛两队的传奇人物。1964 年 12 月 2 日完成法国国家队首秀，共出场 42 次打入 3 球，并入选 1966 年英格兰世界杯阵容、打满全部比赛。1973 年出版足球著作《Vive le football!》。',
   bioEn='Bernard Bosquier (June 19, 1942 – December 22, 2026) was a French defender associated with Saint-Étienne and Marseille. He won 42 caps for France, scored three goals, and played every match at the 1966 FIFA World Cup in England.',
   facts=['职业：足球运动员','位置：后卫','俱乐部：索肖、马赛、圣埃蒂安','国家队：42 场 3 球，1966 世界杯','享年：84 岁'],
   factsEn=['French international defender','1966 World Cup squad','42 caps for France','Died at age 84'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/bernard-bosquier', level='资料汇编·媒体节选'),

 dict(id='20261222-tragedy-khadafi', date='2026-12-22', name='特拉杰迪·卡达菲', nameOrig='Tragedy Khadafi', country='美国', age=55,
   fields=['文艺'], identity='美国说唱歌手、唱片制作人，Juice Crew 成员',
   identityCN='纽约皇后区嘻哈先驱', identityEn='American rapper and record producer',
   summary='美国说唱歌手、制作人，曾参与创立 Juice Crew 并提出「illmatic」一词，在亚特兰大逝世，享年55岁。',
   summaryCN='美国说唱歌手特拉杰迪·卡达菲于 2026 年 12 月 22 日在佐治亚州亚特兰大逝世，享年 55 岁。',
   bio='特拉杰迪·卡达菲（Tragedy Khadafi，本名 Percy Lee Chapman，1971 年 8 月—2026 年 12 月 22 日），美国说唱歌手、词曲作者与唱片制作人，成长于纽约皇后区皇后桥住宅区，1985 年入行。\n\n他早年与制作人 DJ Hot Day 组成 Super Kids，后成为 Marley Marl 旗下 Juice Crew 的年轻成员，与 Big Daddy Kane、Kool G Rap、MC Shan 并肩。1988 年他在 Marley Marl 的专辑《In Control, Volume 1》中首次使用「illmatic」一词，该词后来因 Nas 的同名专辑闻名。',
   bioEn='Tragedy Khadafi (born Percy Lee Chapman, 1971 – December 22, 2026) was an American rapper and record producer from Queensbridge, New York. A junior member of the Juice Crew, he is credited with coining the term "illmatic" in 1988. He died in Atlanta, Georgia, at age 55.',
   facts=['职业：说唱歌手、制作人','本名：Percy Lee Chapman','团体：Juice Crew、Black Market Militia','逝世地：美国亚特兰大','享年：55 岁'],
   factsEn=['Rapper and record producer','Member of the Juice Crew','Died in Atlanta at age 55'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/tragedy-khadafi', level='资料汇编·媒体节选'),

 dict(id='20261222-miloslav-vyborny', date='2026-12-22', name='米洛斯拉夫·维博尔尼', nameOrig='Miloslav Výborný', country='捷克', age=74,
   fields=['军政'], identity='捷克前国防部长、宪法法院法官',
   identityCN='捷克前国防部长', identityEn='Czech former Minister of Defence and Constitutional Court justice',
   summary='捷克政治家和法学家，曾任国防部长、宪法法院法官，参与宪法起草，享年74岁。',
   summaryCN='捷克前国防部长、宪法法院法官米洛斯拉夫·维博尔尼于 2026 年 12 月 22 日逝世，享年 74 岁。',
   bio='米洛斯拉夫·维博尔尼（Miloslav Výborný，1952 年 2 月 19 日—2026 年 12 月 22 日），捷克政治家、律师与法官，毕业于布拉格查理大学法学院，属基督教民主联盟—捷克斯洛伐克人民党（KDU-ČSL）。\n\n他 1993—2003 年任众议员，1996—1998 年任捷克国防部长，1998—2003 年任赫日马努夫梅斯泰茨市长，2003—2013 年任捷克宪法法院法官，并参与捷克宪法制定工作。',
   bioEn='Miloslav Výborný (February 19, 1952 – December 22, 2026) was a Czech politician, lawyer and judge. He served as Minister of Defence (1996–1998), mayor of Heřmanův Městec, and justice of the Constitutional Court of the Czech Republic (2003–2013).',
   facts=['职业：政治家、律师、法官','职务：捷克国防部长（1996—1998）','职务：宪法法院法官（2003—2013）','享年：74 岁'],
   factsEn=['Czech politician and judge','Minister of Defence 1996–1998','Constitutional Court justice 2003–2013','Died at age 74'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/miloslav-vyborny', level='资料汇编·媒体节选'),

 dict(id='20261222-allen-kukovich', date='2026-12-22', name='艾伦·库科维奇', nameOrig='Allen Kukovich', country='美国', age=79,
   fields=['军政'], identity='美国宾夕法尼亚州众议员、参议员',
   identityCN='宾州前州议员', identityEn='American politician, Pennsylvania state representative and senator',
   summary='美国宾夕法尼亚州前众议员、参议员及州民主党主席，享年79岁。',
   summaryCN='美国政治家艾伦·库科维奇于 2026 年 12 月 22 日逝世，享年 79 岁。',
   bio='艾伦·库科维奇（Allen Kukovich，1947 年 9 月—2026 年 12 月 22 日），美国政治家，出生于宾夕法尼亚州马诺，1969 年毕业于肯特州立大学，1973 年获杜肯大学法学学位，后在格林斯堡从事律师工作。\n\n他 1977—1996 年任宾夕法尼亚州众议员，1997—2004 年代表第 39 选区任州参议员，并于 2002 年 6 月至 2003 年 3 月兼任宾夕法尼亚州民主党州委员会主席。',
   bioEn='Allen Kukovich (1947 – December 22, 2026) was an American politician who served in the Pennsylvania House of Representatives (1977–1996) and Senate (1997–2004), and chaired the Pennsylvania Democratic State Committee (2002–2003).',
   facts=['职业：政治家、律师','职务：宾州众议员（1977—1996）','职务：宾州参议员（1997—2004）','享年：79 岁'],
   factsEn=['Pennsylvania state representative and senator','Chair of Pennsylvania Democratic State Committee','Died at age 79'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/allen-kukovich', level='资料汇编·媒体节选'),

 dict(id='20261222-eduard-krumpolc', date='2026-12-22', name='爱德华·克伦波尔茨', nameOrig='Eduard Krumpolc', country='捷克', age=83,
   fields=['宗教','社科'], identity='捷克罗马天主教神父、神学家、帕拉茨基大学教授',
   identityCN='捷克地下教会神学家', identityEn='Czech Roman Catholic priest, theologian and professor',
   summary='捷克天主教神父、神学家与教授，曾长期在地下教会秘密牧灵，享年83岁。',
   summaryCN='捷克神学家爱德华·克伦波尔茨于 2026 年 12 月 22 日逝世，享年 83 岁。',
   bio='爱德华·克伦波尔茨（Eduard Krumpolc，1943 年 9 月 15 日—2026 年 12 月 22 日），捷克罗马天主教神父、神学家、帕拉茨基大学教授，出生于凯约夫。\n\n他早年就读布尔诺理工大学电气工程专业，1961—1971 年间秘密研习神学（以小提琴课为掩护），1971 年 5 月 2 日由费利克斯·达维德克主教在布尔诺秘密晋铎。在共产主义时期无法公开履行神职，他一边任工程师，一边为青年与祭坛侍者提供牧灵服务，其中八人后来成为神父。他著有《人择原理》（2006）与《捷克基础神学史迹 1800—2010》（2011）等。',
   bioEn='Eduard Krumpolc (September 15, 1943 – December 22, 2026) was a Czech Roman Catholic priest, theologian and professor at Palacký University. Ordained secretly in 1971 under Communist rule, he worked as an electrical engineer while ministering to the clandestine Moravian church and later published works on fundamental theology.',
   facts=['职业：神父、神学家、大学教授','任职：帕拉茨基大学','经历：捷克地下教会秘密晋铎','享年：83 岁'],
   factsEn=['Czech priest and theologian','Professor at Palacký University','Secretly ordained in 1971','Died at age 83'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/eduard-krumpolc', level='资料汇编·媒体节选'),

 dict(id='20261222-david-kaminsky', date='2026-12-22', name='大卫·卡明斯基', nameOrig='David Kaminsky', country='以色列', age=88,
   fields=['体育'], identity='以色列篮球运动员、教练，国家队成员',
   identityCN='耶路撒冷篮球名宿', identityEn='Israeli basketball player and coach',
   summary='以色列篮球运动员与教练，曾效力耶路撒冷哈普尔等队并代表国家队，享年88岁。',
   summaryCN='以色列篮球名宿大卫·卡明斯基（דוד קמינסקי）于 2026 年 12 月 22 日逝世，享年 88 岁。',
   bio='大卫·卡明斯基（David Kaminsky，1938 年 1 月 8 日—2026 年 12 月 22 日），以色列篮球运动员与教练，出生于耶路撒冷，司职后卫，身高 1.83 米。\n\n他在以色列篮球超级联赛效力 14 个赛季，先后代表耶路撒冷哈普尔、特拉维夫哈普尔与耶路撒冷贝塔尔，并入选以色列国家队；退役后执教马卡比耶路撒冷、耶路撒冷哈普尔与贝塔尔耶路撒冷。1956 年曾服役于以色列国防军第四营，另长期担任公交司机。',
   bioEn='David Kaminsky (January 8, 1938 – December 22, 2026) was an Israeli basketball player and coach. A guard born in Jerusalem, he played 14 seasons in the Israel Basketball Premier League for Hapoel Jerusalem, Hapoel Tel Aviv and Beitar Jerusalem, represented Israel internationally, and later coached those clubs.',
   facts=['职业：篮球运动员、教练','位置：后卫','俱乐部：耶路撒冷哈普尔、特拉维夫哈普尔、贝塔尔','享年：88 岁'],
   factsEn=['Israeli basketball player and coach','14 seasons in the Israeli Premier League','Died at age 88'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/david-kaminsky', level='资料汇编·媒体节选'),

 dict(id='20261222-ali-hussein-abdallah', date='2026-12-22', name='阿里·侯赛因·阿卜杜拉', nameOrig='Ali Hussein Abdallah', country='黎巴嫩', age=75,
   fields=['军政','医药'], identity='黎巴嫩外科医生、前旅游部长与青年体育部长',
   identityCN='黎巴嫩前部长', identityEn='Lebanese surgeon and former government minister',
   summary='黎巴嫩外科医生、政治家，曾任旅游部长与青年体育部长，享年75岁。',
   summaryCN='黎巴嫩前部长、外科医生阿里·侯赛因·阿卜杜拉于 2026 年 12 月 22 日逝世，享年 75 岁。',
   bio='阿里·侯赛因·阿卜杜拉（Ali Hussein Abdallah，1951—2026 年 12 月 22 日），黎巴嫩外科医生、政治家，出生于黎巴嫩 Serraaine El Faouqa，隶属阿迈勒运动（Amal Movement）。\n\n他将医疗职业与公共事务结合，2003—2004 年任黎巴嫩旅游部长，2009—2011 年任青年与体育部长。',
   bioEn='Ali Hussein Abdallah (1951 – December 22, 2026) was a Lebanese surgeon and politician affiliated with the Amal Movement. He served as Minister of Tourism (2003–2004) and Minister of Youth and Sport (2009–2011).',
   facts=['职业：外科医生、政治家','政党：阿迈勒运动','职务：旅游部长（2003—2004）、青年体育部长（2009—2011）','享年：75 岁'],
   factsEn=['Lebanese surgeon and politician','Minister of Tourism and Minister of Youth and Sport','Died at age 75'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ali-hussein-abdallah', level='资料汇编·媒体节选'),

 dict(id='20261222-alberto-jose-poletti', date='2026-12-22', name='阿尔贝托·何塞·波莱蒂', nameOrig='Alberto José Poletti', country='阿根廷', age=80,
   fields=['体育'], identity='阿根廷足球运动员，拉普拉塔大学生队名宿门将',
   identityCN='阿根廷前国门', identityEn='Argentine football goalkeeper',
   summary='阿根廷门将，1967—1970年拉普拉塔大学生队夺冠主力，后效力飓风与奥林匹亚科斯，享年80岁。',
   summaryCN='阿根廷足球运动员阿尔贝托·何塞·波莱蒂于 2026 年 12 月 22 日在布宜诺斯艾利斯逝世，享年 80 岁。',
   bio='阿尔贝托·何塞·波莱蒂（Alberto José Poletti，1946 年 7 月 21 日—2026 年 12 月 22 日），阿根廷守门员，出生于布宜诺斯艾利斯。\n\n他 1965 年起步于拉普拉塔大学生队，是球队 1967—1970 年辉煌时期的主力门将；1969 年洲际杯因冲突被终身禁赛，后获特赦复出。1971 年转投飓风队，1972 年加盟希腊奥林匹亚科斯，1973 年因健康问题退役。',
   bioEn='Alberto José Poletti (July 21, 1946 – December 22, 2026) was an Argentine goalkeeper, best known as a member of Estudiantes de La Plata\'s successful 1967–1970 team. He later played for Huracán and Olympiacos before retiring in 1973.',
   facts=['职业：足球运动员','位置：守门员','俱乐部：拉普拉塔大学生、飓风、奥林匹亚科斯','逝世地：布宜诺斯艾利斯','享年：80 岁'],
   factsEn=['Argentine goalkeeper','Estudiantes de La Plata, Huracán, Olympiacos','Died in Buenos Aires at age 80'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/alberto-jose-poletti', level='资料汇编·媒体节选'),

 dict(id='20261222-abdolali-dastgheib', date='2026-12-22', name='阿卜杜拉利·达斯特盖布', nameOrig='Abdolali Dastgheib', country='伊朗', age=95,
   fields=['文艺'], identity='伊朗文学评论家、作家、翻译家',
   identityCN='伊朗著名文学批评家', identityEn='Iranian literary critic, writer and translator',
   summary='伊朗文学评论家、作家与翻译家，著书66部，享年95岁。',
   summaryCN='伊朗文学评论家阿卜杜拉利·达斯特盖布于 2026 年 12 月 22 日逝世，享年 95 岁。',
   bio='阿卜杜拉利·达斯特盖布（Abdolali Dastgheib，1931 年 11 月 7 日—2026 年 12 月 22 日），伊朗文学评论家、作家与翻译家，出生于设拉子一个教育世家。\n\n他 1948 年中学毕业后进入设拉子师范学校并任教三年，一生著书 66 部并发表大量文章，横跨文学批评、创作与翻译，长期关注伊朗及世界文学与乡村社会的不平等议题。',
   bioEn='Abdolali Dastgheib (November 7, 1931 – December 22, 2026) was an Iranian literary critic, writer and translator born in Shiraz. He authored 66 books and numerous articles on literary criticism, fiction and translation.',
   facts=['职业：文学评论家、作家、翻译家','出生地：伊朗设拉子','著作：66 部','享年：95 岁'],
   factsEn=['Iranian literary critic, writer and translator','Author of 66 books','Died at age 95'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/abdolali-dastgheib', level='资料汇编·媒体节选'),

 dict(id='20261222-david-eckersley', date='2026-12-22', name='大卫·埃克斯利', nameOrig='David Eckersley', country='英国', age=78,
   fields=['体育'], identity='英格兰橄榄球联盟球员，曾代表英格兰与大不列颠队',
   identityCN='英国橄榄球名宿', identityEn='English rugby league footballer',
   summary='英格兰橄榄球联盟球员，效力利、圣海伦斯、威德尼斯等队并代表英格兰与大不列颠，享年78岁。',
   summaryCN='英国橄榄球联盟球员大卫·埃克斯利于 2026 年 12 月 22 日逝世，享年 78 岁。',
   bio='大卫·埃克斯利（David Eckersley，1948 年 10 月 10 日—2026 年 12 月 22 日），英格兰橄榄球联盟（rugby league）球员，出生于兰开夏郡利，司职踢球全卫、中卫或 Stand-off。\n\n其俱乐部生涯横跨 1960—1980 年代，效力利、圣海伦斯、威德尼斯、克鲁拉-萨瑟兰鲨鱼与富勒姆等队，并代表英格兰与大不列颠出战国际比赛。2012 年时定居澳大利亚悉尼。',
   bioEn='David Eckersley (October 10, 1948 – December 22, 2026) was an English rugby league footballer who played for Leigh, St Helens, Widnes, Cronulla-Sutherland Sharks and Fulham RLFC, and represented England and Great Britain.',
   facts=['职业：橄榄球联盟球员','俱乐部：利、圣海伦斯、威德尼斯、富勒姆等','国家队：英格兰、大不列颠','享年：78 岁'],
   factsEn=['English rugby league player','Represented England and Great Britain','Died at age 78'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/david-eckersley', level='资料汇编·媒体节选'),

 dict(id='20261222-sergey-krylov-keyboardist', date='2026-12-22', name='谢尔盖·克雷洛夫', nameOrig='Sergey Krylov', country='俄罗斯', age=62,
   fields=['文艺'], identity='俄罗斯键盘手，苏联流行组合「幻影」（Мираж）成员',
   identityCN='俄罗斯乐队「幻影」键盘手', identityEn='Russian keyboardist of the pop group Mirage',
   summary='俄罗斯键盘手，1986年加入苏联流行组合「幻影」（Мираж），享年62岁。',
   summaryCN='俄罗斯音乐人谢尔盖·克雷洛夫于 2026 年 12 月 22 日逝世，享年 62 岁。',
   bio='谢尔盖·克雷洛夫（Sergey Krylov，1964—2026 年 12 月 22 日），俄罗斯键盘手，以 1986 年成立于莫斯科的苏联—俄罗斯流行组合「幻影」（Мираж / Mirage）成员身份知名。\n\n「幻影」由作曲家兼键盘手安德烈·利佳金创立，以欧陆迪斯科、欧舞与 Italo disco 风格风靡一时；克雷洛夫自乐队成立起担任键盘演奏。',
   bioEn='Sergey Krylov (1964 – December 22, 2026) was a Russian keyboardist best known as a member of the Soviet-Russian pop group Mirage (Мираж), founded in Moscow in 1986 by composer Andrey Litjagin.',
   facts=['职业：键盘手','乐队：幻影（Мираж）','风格：欧陆迪斯科、Europop','享年：62 岁'],
   factsEn=['Russian keyboardist','Member of Mirage (Мираж)','Died at age 62'],
   source='Dead-People.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/sergey-krylov-keyboardist', level='资料汇编·媒体节选'),

 dict(id='20261222-zhao-cheng', date='2026-12-22', name='赵诚', nameOrig='Zhao Cheng', country='中国', age=94,
   fields=['社科'], identity='中国语言学家、古文字学家，中华书局原语言文字编辑室主任',
   identityCN='古文字学家、中华书局编审', identityEn='Chinese linguist and paleographer, former editor at Zhonghua Book Company',
   summary='中国著名语言学家、古文字学家，中华书局原语言文字编辑室主任，主持多种甲骨金文与古籍整理出版，享年94岁。',
   summaryCN='中国著名语言学家、古文字学家赵诚同志因病医治无效，于 2026 年 12 月 22 日在北京逝世，享年 94 岁。',
   bio='赵诚（1933 年 4 月—2026 年 12 月 22 日），笔名肖丁，浙江杭州人，中国著名语言学家、古文字学家，原中国语言学会理事兼副秘书长、中国古文字研究会理事兼秘书组召集人、中国音韵学研究会理事兼秘书长，中华书局原语言文字编辑室主任、编审。\n\n1949 年 12 月参加革命工作，1951 年入伍参加中国人民志愿军，任第三兵团连部文化教员，1952 年立三等功；1955 年考入南京大学中文系，1959 年毕业后分配至中华书局，历任文学编辑室编辑、语言文字编辑室副主任与主任，1994 年退休。\n\n他长期主持古籍整理与学术著作出版，担任《甲骨文合集》《殷周金文集成》《居延汉简甲乙编》《古代汉语》《诗词格律》等书稿责任编辑，其中《甲骨文合集》获吴玉章奖金历史学特等奖、《古代汉语》获全国高等学校优秀教材特等奖；著有《甲骨文字学纲要》《甲骨文简明词典》《甲骨文与商代文化》《二十世纪甲骨文研究述要》《中国古代韵书》等。遗体告别仪式于 12 月 24 日在北京八宝山殡仪馆文德厅举行。',
   bioEn='Zhao Cheng (April 1933 – December 22, 2026), pen name Xiao Ding, was a Chinese linguist and paleographer and former director of the Ancient Language and Literature Editorial Department at Zhonghua Book Company. He edited major collections of oracle-bone inscriptions and bronze inscriptions, and authored numerous works on oracle-bone script, phonology and ancient Chinese literature. He died in Beijing at age 94.',
   facts=['职业：语言学家、古文字学家、编辑出版家','任职：中华书局语言文字编辑室主任、编审','代表著作：《甲骨文字学纲要》《甲骨文简明词典》','责任编辑：《甲骨文合集》《古代汉语》','享年：94 岁，逝世于北京'],
   factsEn=['Chinese linguist and paleographer','Former editor at Zhonghua Book Company','Edited major oracle-bone inscription collections','Died in Beijing at age 94'],
   source='中华书局1912（经澎湃新闻、今日头条发布，2026-12-23）', causeOfDeath='因病医治无效', causeCategory='', wikipedia='https://www.thepaper.cn/newsDetail_forward_34762786', level='官方发布·媒体节选'),

 # ==================== 12-23 ====================
 dict(id='20261223-kotogaume-tsuyoshi', date='2026-12-23', name='琴ケ梅毅', nameOrig='Kotogaume Tsuyoshi', country='日本', age=63,
   fields=['体育'], identity='日本大相扑前关胁，本名北山悟',
   identityCN='前大相扑关胁「琴ケ梅」', identityEn='Japanese former sekiwake sumo wrestler',
   summary='日本前大相扑关胁，1988年曾击败横纲千代富士，是后者53连胜前最后一位击败他的力士，享年63岁。',
   summaryCN='日本前大相扑关胁琴ケ梅毅（本名北山悟）于 2026 年 12 月 23 日逝世，享年 63 岁。',
   bio='琴ケ梅毅（Kotogaume Tsuyoshi，本名北山悟，1963 年 10 月 5 日—2026 年 12 月 23 日），日本富山县出身的前大相扑力士，最高位阶为关胁，曾 12 次担任该职级。\n\n他 1979 年初中毕业后进入佐渡嶽部屋，1985 年升入幕内，早年曾为横纲千代富士之前的关胁琴风担任付人。1988 年 5 月场所，仍为关胁的他击败横纲千代富士，成为千代富士开启 53 连胜前最后一位战胜他的力士；1988 年 1 月场所获季军，生涯共获 7 个技能赏与 2 个金星。1997 年引退后在部屋任教练至 2007 年，之后经营餐饮店直至去世。',
   bioEn='Kotogaume Tsuyoshi (born Satoru Kitayama, October 5, 1963 – December 23, 2026) was a Japanese sumo wrestler from Toyama Prefecture who reached the rank of sekiwake 12 times. In May 1988 he defeated yokozuna Chiyonofuji, the last wrestler to beat him before Chiyonofuji\'s 53-bout winning streak. He retired in 1997 and died at age 63.',
   facts=['职业：前大相扑力士','最高位阶：关胁（12 次）','本名：北山悟','战绩：击败横纲千代富士，获 7 次技能赏、2 个金星','享年：63 岁'],
   factsEn=['Former sekiwake sumo wrestler','Defeated yokozuna Chiyonofuji in May 1988','Retired in 1997','Died at age 63'],
   source='Dead-People.com 引日本相扑报道「大相撲の元関脇琴ケ梅死去」（2026-12-23）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/kotogaume-tsuyoshi', level='资料汇编·媒体节选'),

 dict(id='20261223-gu-yongmao', date='2026-12-23', name='顾永茂', nameOrig='Gu Yongmao', country='中国', age=93,
   fields=['军政'], identity='抗美援朝老兵、原23军67师退役军人',
   identityCN='抗美援朝老兵', identityEn='Chinese veteran of the Korean War',
   summary='抗美援朝老兵、原23军67师顾永茂同志，曾参与281.2高地夺取战役，在牡丹江病逝，享年93岁。',
   summaryCN='中国共产党党员、原23军67师顾永茂同志因病医治无效，于 2026 年 12 月 23 日在牡丹江病逝，享年 93 周岁。',
   bio='顾永茂（1933—2026 年 12 月 23 日），中国共产党党员，原 23 军 67 师退役军人，曾参加抗美援朝战争并参与 281.2 高地夺取战役。\n\n2026 年 12 月 23 日，黑龙江省牡丹江市军队离退休干部休养所发布讣告：顾永茂同志因病医治无效，于 2026 年 12 月 23 日在牡丹江病逝，享年 93 周岁。',
   bioEn='Gu Yongmao (1933 – December 23, 2026) was a Chinese Communist Party member and veteran of the 23rd Army\'s 67th Division who fought in the Korean War, including the battle for Height 281.2. According to an obituary issued by the Mudanjiang military retired cadres rest home in Heilongjiang, he died of illness in Mudanjiang at age 93.',
   facts=['身份：抗美援朝老兵、原 23 军 67 师','经历：曾参与 281.2 高地夺取战役','逝世地：黑龙江牡丹江','享年：93 周岁'],
   factsEn=['Chinese Korean War veteran','Served in the 23rd Army 67th Division','Died in Mudanjiang at age 93'],
   source='黑龙江省牡丹江市军队离退休干部休养所讣告（经澎湃新闻，2026-12-23）', causeOfDeath='因病医治无效', causeCategory='', wikipedia='https://www.thepaper.cn/newsDetail_forward_34768695', level='官方发布·媒体节选'),
]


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
    files = ['archive-data/2026.js','data/deaths.js','data/obits.js','archive-data/archive-index.js']
    for f in files:
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-1223-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    print('构建', len(records), '条', flush=True)

    # 1. archive-data/2026.js
    at = (BASE/'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    assert len(add) == len(records), '存在重复 id，请检查候选人物'
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE/'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-23 近期补录；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('archive', len(arr), '+', len(add), flush=True)

    # 2. data/deaths.js —— 同时回写全部 obit 标记
    dt = (BASE/'data/deaths.js').read_text(encoding='utf-8')
    dd = json.loads(re.search(r'window\.DEATHS_DATA\s*=\s*(\{.*\})\s*;?\s*$', dt, re.S).group(1))
    cols = dd['cols']; ci = {c:i for i,c in enumerate(cols)}
    home = []
    for r in add:
        home.append([r['id'], r['date'], r['name'], r['nameOrig'], r['country'], r['age'], r['fields'],
            r['identity'], r['summaryCN'], r['bio'], r['facts'], True, None, r['source'], r['region'], True,
            r['causeOfDeath'], r['causeCategory'], r['wikipedia'], r['identityEn'], r['summary'], r['bioEn'], r['factsEn']])
    exh = {row[0] for row in dd['rows']}
    home = [h for h in home if h[0] not in exh]
    dd['rows'] = home + dd['rows']
    dd['rows'].sort(key=lambda r: str(r[ci['date']] or ''), reverse=True)

    ot = (BASE/'data/obits.js').read_text(encoding='utf-8')
    od = json.loads(re.search(r'window\.OBITS_DATA\s*=\s*(\{.*\})\s*;?\s*$', ot, re.S).group(1))
    for p, r in zip(PEOPLE, records):
        if r['id'] in od:
            continue
        cn = r['bio'].strip()
        en = (r['bioEn'] or r['summary']).strip()
        od[r['id']] = {'level': p['level'], 'source': r['source'], 'textCN': cn, 'textEn': en, 'text': cn}
    (BASE/'data/obits.js').write_text('window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('obits', len(od), '+', len(records), flush=True)

    with_text = {k for k,v in od.items() if (v.get('textCN') or v.get('textEn'))}
    fixed = 0
    oi = ci['obit']
    for row in dd['rows']:
        if row[0] in with_text and row[oi] is not True:
            row[oi] = True
            fixed += 1
    (BASE/'data/deaths.js').write_text('window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('deaths', len(dd['rows']), '+', len(home), '| 修复 obit 标记', fixed, flush=True)

    # 3. archive-data/archive-index.js
    itxt = (BASE/'archive-data/archive-index.js').read_text(encoding='utf-8')
    idx = json.loads(re.search(r'window\.ARCHIVE_INDEX\s*=\s*(\{.*\})\s*;?\s*$', itxt, re.S).group(1))
    y = next(y for y in idx['years'] if str(y['year']) == '2026')
    idx['total'] += len(add); y['count'] += len(add)
    for r in add:
        for fld in r['fields']:
            y['fields'][fld] = y['fields'].get(fld, 0) + 1
        c = r['country']
        if c:
            y['topCountries'][c] = y['topCountries'].get(c, 0) + 1
    y['dateMax'] = max(y['dateMax'], max(r['date'] for r in add))
    (BASE/'archive-data/archive-index.js').write_text('window.ARCHIVE_INDEX = ' + json.dumps(idx, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('index', y['count'], idx['total'], y['dateMax'], flush=True)

    import split_deaths
    split_deaths.main()


if __name__ == '__main__':
    main()
