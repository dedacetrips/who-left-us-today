#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-16/15/14 过世人物与近日发布的中外讣告。

数据源：
1) dead-people.com 12-16（5 位）、12-15（16 位）、12-14 遗漏（4 位）详情页；
2) 近日发布/报道的国内讣告 3 位：戴世强（12-14 逝世，12-16 上大讣告）、
   马博宣（12-13 逝世，12-16 报道）、高佩璞（12-07 逝世，近日澎湃讣告）。
去重确认：刘国光、徐一华、赵早儿本站已有，不重复补录。
敏感人物剔除：Bill Gothard（其创办机构因系统性儿童性侵/骚扰丑闻关闭，
核心公众认知为伤害他人，不符本站纪念性收录标准）。

上一轮（12-15/12-15_cn）仅补录了 dead-people 的中文网络相关条目，
本轮补齐 dead-people 12-15 的全部国际人物。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ==================== 12-16 国际人物 ====================
 dict(id='20261216-edward-vrdolyak', date='2026-12-16', name='爱德华·弗尔多利亚克', nameOrig='Edward Vrdolyak', country='美国', age=88,
   fields=['军政'], identity='美国政治家、律师，芝加哥市议员', identityCN='美国政治家、律师，芝加哥市议员',
   identityEn='American politician and lawyer, Chicago alderman and Cook County Democratic Party chairman',
   summary='American politician who served on the Chicago City Council and chaired the Cook County Democratic Party, died at age 88.',
   summaryCN='美国政治家、律师、芝加哥市议员爱德华·弗尔多利亚克（绰号“快腿埃迪”）于 2026 年 12 月 16 日逝世，享年 88 岁。',
   bio='爱德华·罗伯特·弗尔多利亚克（Edward Robert Vrdolyak，1937 年 12 月 28 日—2026 年 12 月 16 日），绰号“快腿埃迪”（Fast Eddie），出生于芝加哥，美国政治家、律师。\n\n他毕业于圣约瑟夫学院与芝加哥大学法学院，1971 至 1987 年任芝加哥市议员，1982 至 1987 年任库克县民主党主席，是芝加哥市政的核心人物。他是市长哈罗德·华盛顿的主要对手，为反对华盛顿的“弗尔多利亚克 29 人”集团的实际领袖。1987 年退出民主党主席职位后曾转投共和党。死因未公开。',
   bioEn='Edward Robert Vrdolyak (December 28, 1937 – December 16, 2026), known as "Fast Eddie," was an American politician and lawyer born in Chicago. He served as a Chicago alderman from 1971 to 1987 and chaired the Cook County Democratic Party from 1982 to 1987, leading the opposition group known as the "Vrdolyak 29." His cause of death was not publicly confirmed.',
   facts=['职业：政治家、律师', '职务：芝加哥市议员（1971—1987）', '职务：库克县民主党主席', '享年：88 岁'],
   factsEn=['American politician and lawyer', 'Chicago alderman 1971–1987', 'Cook County Democratic Party chairman', 'Died at age 88'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/edward-vrdolyak', level='资料汇编·媒体节选'),

 dict(id='20261216-hugo-hiriart', date='2026-12-16', name='乌戈·伊里亚特', nameOrig='Hugo Hiriart', country='墨西哥', age=84,
   fields=['文艺'], identity='墨西哥作家、剧作家、学者', identityCN='墨西哥作家、剧作家、学者',
   identityEn='Mexican writer, playwright and scholar',
   summary='Mexican writer, playwright and scholar whose literary career spanned fiction, essays and drama, died at age 84.',
   summaryCN='墨西哥作家、剧作家、学者乌戈·伊里亚特于 2026 年 12 月 16 日逝世，享年 84 岁，创作横跨小说、随笔与戏剧。',
   bio='乌戈·伊里亚特（Hugo Hiriart，1942 年 4 月 28 日—2026 年 12 月 16 日），出生于墨西哥城，墨西哥作家、剧作家和学者。\n\n他就读于墨西哥国立自治大学哲学与文学学院，并在国立绘画、雕塑与版画学校“La Esmeralda”学习，兼有文学与视觉艺术训练。其文学生涯始于 1972 年，横跨小说、随笔与戏剧，曾获墨西哥国家艺术与科学奖、哈维尔·维利亚鲁鲁蒂亚奖、马萨特兰文学奖及古根海姆奖学金。死因未公开。',
   bioEn='Hugo Hiriart (April 28, 1942 – December 16, 2026) was a Mexican writer, playwright and scholar born in Mexico City. He studied at the National Autonomous University of Mexico and La Esmeralda, and his literary career began in 1972, spanning fiction, essays and drama. His awards included the National Prize for Arts and Sciences and a Guggenheim Fellowship. His cause of death was not publicly confirmed.',
   facts=['职业：作家、剧作家、学者', '出生地：墨西哥城', '荣誉：国家艺术与科学奖、古根海姆奖学金', '享年：84 岁'],
   factsEn=['Mexican writer and playwright', 'Born in Mexico City', 'National Prize for Arts and Sciences', 'Died at age 84'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/hugo-hiriart', level='资料汇编·媒体节选'),

 dict(id='20261216-a-m-naik', date='2026-12-16', name='A·M·奈克', nameOrig='A. M. Naik', country='印度', age=84,
   fields=['商业'], identity='印度企业家、拉森特博洛集团董事长', identityCN='印度企业家、拉森特博洛集团董事长',
   identityEn='Indian industrialist and chairman of Larsen & Toubro',
   summary='Indian industrialist and chairman of engineering conglomerate Larsen & Toubro, died at age 84.',
   summaryCN='印度企业家、工程集团拉森特博洛董事长 A·M·奈克于 2026 年 12 月 16 日逝世，享年 84 岁。',
   bio='阿尼尔·马尼拜·奈克（Anil Manibhai Naik，1942 年 6 月 9 日—2026 年 12 月 16 日），通称 A·M·奈克，出生于古吉拉特邦纳夫萨里，印度企业家、慈善家。\n\n他出身教师家庭，长期担任印度工程集团拉森特博洛（Larsen & Toubro）董事长，并任国家技能发展公司主席。他获印度政府颁发的莲花装勋章（Padma Bhushan）与莲花盛勋勋章（Padma Vibhushan），以及丹麦丹尼布洛骑士勋章。死因未公开。',
   bioEn='Anil Manibhai Naik (June 9, 1942 – December 16, 2026), known as A. M. Naik, was an Indian industrialist and philanthropist born in Navsari, Gujarat. He long served as chairman of the engineering conglomerate Larsen & Toubro and chaired the National Skill Development Corporation. His honours included the Padma Bhushan and Padma Vibhushan. His cause of death was not publicly confirmed.',
   facts=['职业：企业家、慈善家', '职务：拉森特博洛集团董事长', '荣誉：莲花盛勋勋章', '享年：84 岁'],
   factsEn=['Indian industrialist and philanthropist', 'Chairman of Larsen & Toubro', 'Recipient of the Padma Vibhushan', 'Died at age 84'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/a-m-naik', level='资料汇编·媒体节选'),

 dict(id='20261216-daniel-cronin', date='2026-12-16', name='丹尼尔·克罗宁', nameOrig='Daniel Cronin', country='美国', age=99,
   fields=['宗教'], identity='美国罗马天主教主教，福尔里弗教区主教、哈特福德总教区总主教', identityCN='美国罗马天主教主教，哈特福德总教区总主教',
   identityEn='American Roman Catholic prelate, bishop of Fall River and archbishop of Hartford',
   summary='American Roman Catholic prelate who served as bishop of Fall River and archbishop of Hartford, died at age 99.',
   summaryCN='美国罗马天主教主教丹尼尔·安东尼·克罗宁曾任福尔里弗教区主教与哈特福德总教区总主教，于 2026 年 12 月 16 日逝世，享年 99 岁。',
   bio='丹尼尔·安东尼·克罗宁（Daniel Anthony Cronin，1927 年 11 月 14 日—2026 年 12 月 16 日），出生于波士顿，美国罗马天主教主教。\n\n他就读于圣约翰神学院与宗座额我略大学，1968 至 1970 年任波士顿总教区辅理主教。1970 年出任马萨诸塞州福尔里弗教区主教，任职 22 年；1992 年调任康涅狄格州哈特福德总教区总主教，直至 2003 年。死因未公开。',
   bioEn='Daniel Anthony Cronin (November 14, 1927 – December 16, 2026) was an American Roman Catholic prelate born in Boston. He studied at Saint John’s Seminary and the Pontifical Gregorian University, served as auxiliary bishop of Boston, then bishop of Fall River from 1970 to 1992 and archbishop of Hartford from 1992 to 2003. His cause of death was not publicly confirmed.',
   facts=['职业：天主教主教', '职务：福尔里弗教区主教（1970—1992）', '职务：哈特福德总教区总主教（1992—2003）', '享年：99 岁'],
   factsEn=['American Roman Catholic prelate', 'Bishop of Fall River 1970–1992', 'Archbishop of Hartford 1992–2003', 'Died at age 99'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/daniel-cronin-bishop', level='资料汇编·媒体节选'),

 dict(id='20261216-dunja-vejzovic', date='2026-12-16', name='敦娅·韦伊佐维奇', nameOrig='Dunja Vejzović', country='克罗地亚', age=83,
   fields=['文艺'], identity='克罗地亚歌剧女中音歌唱家、音乐教育家', identityCN='克罗地亚歌剧女中音歌唱家',
   identityEn='Croatian operatic mezzo-soprano and music educator',
   summary='Croatian opera singer who performed at the Croatian National Theatre and Nuremberg Opera, died at age 83.',
   summaryCN='克罗地亚歌剧歌唱家敦娅·韦伊佐维奇曾活跃于萨格勒布国家剧院与纽伦堡歌剧院，于 2026 年 12 月 16 日逝世，享年 83 岁。',
   bio='敦娅·韦伊佐维奇（Dunja Vejzović，原名 Dunja Crnković，1943 年 10 月 20 日—2026 年 12 月 16 日），出生于萨格勒布，克罗地亚歌剧女中音歌唱家、音乐教育家。\n\n她毕业于萨格勒布音乐学院，1968 年在亨珀丁克《汉塞尔与格蕾特》中饰演女巫，1970 年在萨格勒布克罗地亚国家剧院首演什特凡·舒莱克《奥兰多》（暴风雨）中的爱丽儿。1971 至 1978 年任纽伦堡歌剧院成员，出演《奥菲欧与尤丽狄茜》《卡门》《汤豪瑟》《士兵》《 ELECTRA》与《沃采克》等角色。曾获德国联邦功绩十字勋章。死因未公开。',
   bioEn='Dunja Vejzović (born Dunja Crnković, October 20, 1943 – December 16, 2026) was a Croatian operatic mezzo-soprano and music educator born in Zagreb. She debuted at the Croatian National Theatre in 1970 and was a member of the Nuremberg Opera from 1971 to 1978, singing roles including Carmen, Orfeo and Marie in Wozzeck. Her cause of death was not publicly confirmed.',
   facts=['职业：歌剧歌唱家、音乐教育家', '出生地：萨格勒布', '任职：纽伦堡歌剧院（1971—1978）', '享年：83 岁'],
   factsEn=['Croatian operatic mezzo-soprano', 'Born in Zagreb', 'Member of the Nuremberg Opera', 'Died at age 83'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/dunja-vejzovic', level='资料汇编·媒体节选'),

 # ==================== 12-15 国际人物（dead-people 本轮补齐） ====================
 dict(id='20261215-noel-londono', date='2026-12-15', name='诺埃尔·隆多尼奥', nameOrig='Noel Antonio Londoño Buitrago', country='哥伦比亚', age=77,
   fields=['宗教'], identity='哥伦比亚罗马天主教主教，赫里科教区主教', identityCN='哥伦比亚罗马天主教主教，赫里科教区主教',
   identityEn='Colombian Roman Catholic prelate and bishop of Jericó',
   summary='Colombian Roman Catholic prelate and bishop of Jericó, died at age 77.',
   summaryCN='哥伦比亚罗马天主教主教、赫里科教区主教诺埃尔·安东尼奥·隆多尼奥·布伊特拉戈于 2026 年 12 月 15 日逝世，享年 77 岁。',
   bio='诺埃尔·安东尼奥·隆多尼奥·布伊特拉戈（Noel Antonio Londoño Buitrago，1949 年 8 月 6 日—2026 年 12 月 15 日），出生于哥伦比亚金巴亚，哥伦比亚罗马天主教主教。\n\n他属于赎世主会（Redemptorists），1966 年发初愿、1973 年发终愿，曾在罗马宗座额我略大学研习神学。他长期服务于教会，晚年出任赫里科教区主教。死因未公开。',
   bioEn='Noel Antonio Londoño Buitrago (August 6, 1949 – December 15, 2026) was a Colombian Roman Catholic prelate and bishop of Jericó, born in Quimbaya. A member of the Redemptorists, he studied theology at the Pontifical Gregorian University in Rome. His cause of death was not publicly confirmed.',
   facts=['职业：天主教主教', '职务：赫里科教区主教', '修会：赎世主会', '享年：77 岁'],
   factsEn=['Colombian Roman Catholic prelate', 'Bishop of Jericó', 'Member of the Redemptorists', 'Died at age 77'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/noel-antonio-londono-buitrago', level='资料汇编·媒体节选'),

 dict(id='20261215-gran-cochisse', date='2026-12-15', name='大科奇塞', nameOrig='Gran Cochisse', country='墨西哥', age=74,
   fields=['体育'], identity='墨西哥职业摔角手、教练', identityCN='墨西哥职业摔角手、教练',
   identityEn='Mexican professional wrestler and trainer known as Gran Cochisse',
   summary='Mexican professional wrestler and trainer known as Gran Cochisse, died at age 74.',
   summaryCN='墨西哥职业摔角手、教练“大科奇塞”于 2026 年 12 月 15 日逝世，享年 74 岁。',
   bio='胡安·何塞·巴龙·梅迪纳（Juan José Barrón Medina，1952 年 9 月 22 日—2026 年 12 月 15 日），以擂台名“大科奇塞”（Gran Cochisse）闻名，出生于哈利斯科州特奥库伊特兰德科罗纳，墨西哥职业摔角手与教练。\n\n他 14 岁出道，师从墨西哥著名摔角教练迪亚布洛·贝拉斯科，曾在 EMLL 与 UWA 联盟出赛。其擂台名意为“伟大的科奇塞”，取自阿帕奇酋长科奇塞，角色使用印第安羽饰与脸谱，绰号“El Indio Bravo”（勇敢的印第安人）。死因未公开。',
   bioEn='Juan José Barrón Medina (September 22, 1952 – December 15, 2026), known as Gran Cochisse, was a Mexican professional wrestler and trainer born in Jalisco. He debuted at 14 under trainer Diablo Velazco and wrestled in EMLL and UWA. His ring name referred to Apache chief Cochise. His cause of death was not publicly confirmed.',
   facts=['职业：职业摔角手、教练', '擂台名：Gran Cochisse', '出道：14 岁（1966 年）', '享年：74 岁'],
   factsEn=['Mexican professional wrestler and trainer', 'Ring name Gran Cochisse', 'Debuted at age 14', 'Died at age 74'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/gran-cochisse', level='资料汇编·媒体节选'),

 dict(id='20261215-serge-franchis', date='2026-12-15', name='塞尔日·弗朗希斯', nameOrig='Serge Franchis', country='法国', age=93,
   fields=['军政'], identity='法国政治家、财政官员，国民议会议员与参议员', identityCN='法国政治家、财政官员',
   identityEn='French politician and finance official who served as a deputy and senator',
   summary='French politician and finance official who served as a deputy and senator, died at age 93.',
   summaryCN='法国政治家、财政官员塞尔日·弗朗希斯曾任国民议会议员与参议员，于 2026 年 12 月 15 日逝世，享年 93 岁。',
   bio='塞尔日·弗朗希斯（Serge Franchis，1933 年 9 月 10 日—2026 年 12 月 15 日），出生于法国阿扬-苏尔-托隆，法国政治家、财政官员。\n\n他隶属法国民主联盟（UDF）与人民运动联盟（UMP），1988 至 1993 年任国民议会议员，1995 至 2004 年任参议员，议会生涯横跨法国立法机构的下院与上院。死因未公开。',
   bioEn='Serge Franchis (September 10, 1933 – December 15, 2026) was a French politician and finance official born in Aillant-sur-Tholon. Associated with the UDF and UMP, he served as a deputy in the National Assembly from 1988 to 1993 and as a senator from 1995 to 2004. His cause of death was not publicly confirmed.',
   facts=['职业：政治家、财政官员', '职务：国民议会议员（1988—1993）', '职务：参议员（1995—2004）', '享年：93 岁'],
   factsEn=['French politician and finance official', 'Member of the National Assembly', 'Senator 1995–2004', 'Died at age 93'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/serge-franchis', level='资料汇编·媒体节选'),

 dict(id='20261215-arijana-boras', date='2026-12-15', name='阿里亚娜·博拉斯', nameOrig='Arijana Boras', country='波黑', age=50,
   fields=['体育'], identity='波斯尼亚和黑塞哥维那奥运高山滑雪运动员', identityCN='波黑奥运高山滑雪运动员',
   identityEn='Bosnian Olympic alpine skier who competed in three Winter Games',
   summary='Bosnian Olympic alpine skier who competed in three Winter Games, died at age 50.',
   summaryCN='波黑奥运高山滑雪运动员阿里亚娜·博拉斯曾三度参加冬奥会，于 2026 年 12 月 15 日在意大利博尔米奥逝世，享年 50 岁。',
   bio='阿里亚娜·博拉斯（Arijana Boras，1976 年 12 月 15 日—2026 年 12 月 15 日），出生于科尼茨，波斯尼亚和黑塞哥维那高山滑雪运动员。\n\n她三度参加冬奥会：1992 年代表南斯拉夫出赛，1994 年与 1998 年代表波黑出赛。她后来定居意大利博尔米奥 training，曾提到同胞奥运选手德博拉·孔帕尼奥尼与阿尔贝托·通巴帮助她在当地继续训练。死因未公开。',
   bioEn='Arijana Boras (December 15, 1976 – December 15, 2026) was a Bosnian alpine skier born in Konjic. She competed in three Winter Olympics — in 1992 for Yugoslavia and in 1994 and 1998 for Bosnia and Herzegovina — and later lived in Bormio, Italy, where she died. Her cause of death was not publicly confirmed.',
   facts=['职业：高山滑雪运动员', '参赛：三届冬奥会（1992/1994/1998）', '代表：南斯拉夫、波黑', '享年：50 岁'],
   factsEn=['Bosnian Olympic alpine skier', 'Three Winter Olympics', 'Represented Yugoslavia and Bosnia', 'Died at age 50'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/arijana-boras', level='资料汇编·媒体节选'),

 dict(id='20261215-murad-adigozelzadeh', date='2026-12-15', name='穆拉德·阿迪戈泽尔扎德', nameOrig='Murad Adigozelzadeh', country='阿塞拜疆', age=53,
   fields=['文艺'], identity='阿塞拜疆钢琴家、阿塞拜疆国家爱乐音乐厅总监', identityCN='阿塞拜疆钢琴家、音乐厅总监',
   identityEn='Azerbaijani pianist and director of the Azerbaijan State Academic Philharmonic Hall',
   summary='Azerbaijani pianist and director of the Azerbaijan State Academic Philharmonic Hall, died of cancer at age 53.',
   summaryCN='阿塞拜疆钢琴家、国家学术爱乐音乐厅总监穆拉德·阿迪戈泽尔扎德因癌症于 2026 年 12 月 15 日在巴库逝世，享年 53 岁。',
   bio='穆拉德·阿迪戈泽尔扎德（Murad Adigozelzadeh，1973 年 11 月 20 日—2026 年 12 月 15 日），出生于巴库，阿塞拜疆钢琴家、学者与音乐管理者。\n\n他毕业于巴库音乐学院，师从法尔哈德·巴达尔贝利教授，后赴莫斯科音乐学院深造，任教于巴库音乐学院并出任阿塞拜疆国家学术爱乐音乐厅总监。曾获阿塞拜疆“人民艺术家”称号与金功绩十字勋章。据公开资料，他因癌症在巴库去世。',
   bioEn='Murad Adigozelzadeh (November 20, 1973 – December 15, 2026) was an Azerbaijani pianist, academic and director of the Azerbaijan State Academic Philharmonic Hall, born in Baku. He studied at the Baku Academy of Music and the Moscow Conservatory and was named People’s Artist of Azerbaijan. He died of cancer in Baku at age 53.',
   facts=['职业：钢琴家、音乐厅总监', '任职：阿塞拜疆国家学术爱乐音乐厅', '荣誉：阿塞拜疆人民艺术家', '死因：癌症'],
   factsEn=['Azerbaijani pianist and philharmonic director', 'Director of the Azerbaijan State Philharmonic Hall', 'People’s Artist of Azerbaijan', 'Died of cancer'],
   source='dead-people.com（2026-12-15）', causeOfDeath='癌症', causeCategory='疾病', wikipedia='https://www.dead-people.com/murad-adigozelzadeh', level='资料汇编·媒体节选'),

 dict(id='20261215-lise-graf', date='2026-12-15', name='莉丝·格拉夫', nameOrig='Lise Graf', country='法国', age=104,
   fields=['军政','文艺'], identity='法国抵抗运动战士、演员', identityCN='法国抵抗运动战士、演员',
   identityEn='French resistance fighter and actress',
   summary='French resistance fighter and actress who sabotaged V-2 rockets and later acted in films, died at age 104.',
   summaryCN='法国抵抗运动战士、演员莉丝·格拉夫曾秘密加入战略情报局并被盖世太保逮捕，于 2026 年 12 月 15 日在巴黎逝世，享年 104 岁。',
   bio='莉丝·格拉夫（Lise Graf，原名 Élisabeth Graf，1922 年 10 月 4 日—2026 年 12 月 15 日），出生于斯特拉斯堡，法国抵抗运动战士与演员。\n\n1940 年阿尔萨斯被纳粹德国吞并后，她开始从事抵抗活动，帮助战俘逃脱，并以代号“Lisa Faucon”秘密加入美国战略情报局（OSS）。1943 年 3 月 19 日被盖世太保逮捕，次年押往柏林；在沃尔德海姆监狱期间，她故意制造有缺陷的 V-2 火箭以进行破坏。战后她从事演艺，参演《Daybreak》《The Unexpected Voyage》等影片，获法国荣誉军团勋章与抵抗运动勋章。',
   bioEn='Lise Graf (born Élisabeth Graf, October 4, 1922 – December 15, 2026) was a French resistance fighter and actress born in Strasbourg. After Alsace was annexed by Nazi Germany, she aided escaping POWs and secretly joined the OSS under the code name "Lisa Faucon." Arrested by the Gestapo in 1943, she sabotaged V-2 rocket production while imprisoned. She later acted in films and received the Legion of Honour. She died in Paris at age 104.',
   facts=['职业：抵抗运动战士、演员', '代号：Lisa Faucon（战略情报局）', '荣誉：法国荣誉军团勋章、抵抗运动勋章', '享年：104 岁'],
   factsEn=['French resistance fighter and actress', 'OSS code name Lisa Faucon', 'Recipient of the Legion of Honour', 'Died at age 104'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/lise-graf', level='资料汇编·媒体节选'),

 dict(id='20261215-moussa-dago', date='2026-12-15', name='穆萨·马哈马特·达戈', nameOrig='Moussa Mahamat Dago', country='乍得', age=71,
   fields=['传媒'], identity='乍得记者、政治家，前通讯部长', identityCN='乍得记者、前通讯部长',
   identityEn='Chadian journalist and politician, former minister of communications',
   summary='Chadian journalist and former minister of communications, died at age 71.',
   summaryCN='乍得记者、前通讯部长穆萨·马哈马特·达戈在法国阿让逝世，享年 71 岁。',
   bio='穆萨·马哈马特·达戈（Moussa Mahamat Dago，1955 年—2026 年 12 月 15 日），出生于乍得恩贾梅纳，乍得记者与政治家。\n\n他曾在法国 ESSTIC、法国新闻学院与加拿大拉瓦尔大学学习新闻学。1998 至 2001 年任乍得通讯部长，后主持乍得高等媒体与视听管理局（HAMA），并在外交部任职。其职业生涯横跨新闻、政府通讯、媒体监管与外交事务。他在法国阿让去世，死因未公开。',
   bioEn='Moussa Mahamat Dago (1955 – December 15, 2026) was a Chadian journalist and politician born in N’Djamena. He studied journalism at ESSTIC, the French Press Institute and Université Laval, served as Chad’s minister of communications from 1998 to 2001, and later presided over the media regulator HAMA. He died in Agen, France. His cause of death was not publicly confirmed.',
   facts=['职业：记者、政治家', '职务：乍得通讯部长（1998—2001）', '职务：乍得高等媒体与视听管理局主席', '享年：71 岁'],
   factsEn=['Chadian journalist and politician', 'Minister of Communications 1998–2001', 'Head of the media regulator HAMA', 'Died at age 71'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/moussa-mahamat-dago', level='资料汇编·媒体节选'),

 dict(id='20261215-channing-wilroy', date='2026-12-15', name='钱宁·威尔罗伊', nameOrig='Channing Wilroy', country='美国', age=86,
   fields=['影视'], identity='美国舞蹈演员、电影演员', identityCN='美国演员、舞蹈演员',
   identityEn='American dancer and actor known for Pink Flamingos',
   summary='American dancer and actor known for John Waters’ Pink Flamingos, died at age 86.',
   summaryCN='美国舞蹈演员、电影演员钱宁·威尔罗伊因出演约翰·沃特斯《粉红色火烈鸟》知名，于 2026 年 12 月 15 日逝世，享年 86 岁。',
   bio='钱宁·威尔罗伊（Channing Wilroy，1940 年 11 月 8 日—2026 年 12 月 15 日），美国舞蹈演员与电影演员。\n\n他首次银幕亮相是在约翰·沃特斯的《粉红色火烈鸟》中饰演男仆钱宁，角色与其同名。此后他出演了沃特斯的七部影片，成为其固定班底“Dreamlanders”的一员。在从影之前，他曾担任《The Buddy Deane Show》的常规演员三年。晚年定居马萨诸塞州普罗温斯敦。死因未公开。',
   bioEn='Channing Wilroy (November 8, 1940 – December 15, 2026) was an American dancer and actor. He debuted as Channing, the manservant in John Waters’ Pink Flamingos, and appeared in seven Waters films as part of the "Dreamlanders." Before film he was a regular on The Buddy Deane Show. His cause of death was not publicly confirmed.',
   facts=['职业：演员、舞蹈演员', '代表作：《粉红色火烈鸟》', '身份：约翰·沃特斯固定班底“Dreamlanders”', '享年：86 岁'],
   factsEn=['American dancer and actor', 'Known for Pink Flamingos', 'Member of the Dreamlanders', 'Died at age 86'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/channing-wilroy', level='资料汇编·媒体节选'),

 dict(id='20261215-betty-muffler', date='2026-12-15', name='贝蒂·马弗勒', nameOrig='Betty Muffler', country='澳大利亚', age=82,
   fields=['文艺'], identity='澳大利亚原住民艺术家、传统治疗师', identityCN='澳大利亚原住民艺术家、治疗师',
   identityEn='Aboriginal Australian artist and ngangkari (healer)',
   summary='Aboriginal Australian artist and traditional healer, died at age 82.',
   summaryCN='澳大利亚原住民艺术家、传统治疗师（ngangkari）贝蒂·马弗勒于 2026 年 12 月 15 日逝世，享年 82 岁。',
   bio='贝蒂·马弗勒（Betty Muffler，1944 年 1 月 1 日—2026 年 12 月 15 日），澳大利亚原住民艺术家与传统治疗师（ngangkari），属皮詹加加拉与扬库云加加拉族。\n\n她在南澳大利亚 APY 土地的因杜尔卡纳 Iwantja Arts 成为资深艺术家，晚年才开始绘画，创作涵盖绘画、素描、版画与雕塑，以大型亚麻布系列《Ngangkari Ngura》（治愈之地）闻名。她出生于瓦塔鲁附近，在埃纳贝拉传教站长大，将位于瓦塔鲁以南的 Yalungu 视为自己的土地。死因未公开。',
   bioEn='Betty Muffler (January 1, 1944 – December 15, 2026) was an Aboriginal Australian artist and ngangkari (traditional healer) of the Pitjantjatjara and Yankunytjatjara peoples. She became a senior artist at Iwantja Arts in the APY Lands, taking up painting late in life, and was known for her large linen series Ngangkari Ngura (Healing Country). Her cause of death was not publicly confirmed.',
   facts=['职业：原住民艺术家、传统治疗师', '族裔：皮詹加加拉、扬库云加加拉', '代表系列：《Ngangkari Ngura》', '享年：82 岁'],
   factsEn=['Aboriginal Australian artist and healer', 'Pitjantjatjara and Yankunytjatjara peoples', 'Known for Ngangkari Ngura series', 'Died at age 82'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/betty-muffler', level='资料汇编·媒体节选'),

 dict(id='20261215-lee-kang-du', date='2026-12-15', name='李康斗', nameOrig='Lee Kang-du', country='韩国', age=89,
   fields=['军政'], identity='韩国政治家、前国会议员', identityCN='韩国政治家、前国会议员',
   identityEn='South Korean politician and member of the National Assembly',
   summary='South Korean politician who served four terms in the National Assembly, died at age 89.',
   summaryCN='韩国政治家、前国会议员李康斗连任四届国会议员，于 2026 年 12 月 15 日逝世，享年 89 岁。',
   bio='李康斗（Lee Kang-du，1937 年—2026 年 12 月 15 日），韩国政治家。\n\n他于 1992 至 2008 年连续担任第 14、15、16、17 届国会议员，此前曾任政府官员与商人，并出任“全民体育协议会”会长。在第 14 届国会议员选举期间，他曾因涉嫌向竞选工作人员和公众分发 3900 万韩元现金而被捕。死因未公开。',
   bioEn='Lee Kang-du (1937 – December 15, 2026) was a South Korean politician who served four consecutive terms in the National Assembly from 1992 to 2008. His public career also included work as a government official and businessman, and he served as president of the National Council for Sport for All. His cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：国会议员（第14—17届，1992—2008）', '职务：全民体育协议会会长', '享年：89 岁'],
   factsEn=['South Korean politician', 'Member of the National Assembly 1992–2008', 'President of the National Council for Sport for All', 'Died at age 89'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/igangdu', level='资料汇编·媒体节选'),

 dict(id='20261215-lucas-ivkovic', date='2026-12-15', name='卢卡斯·伊夫科维奇', nameOrig='Lucas Ivkovic', country='澳大利亚', age=26,
   fields=['传媒'], identity='澳大利亚网络视频创作者（YouTuber）', identityCN='澳大利亚网络红人、YouTuber',
   identityEn='Australian YouTuber with over 1.6 million subscribers',
   summary='Australian YouTuber with over 1.6 million subscribers, died at age 26.',
   summaryCN='澳大利亚网络视频创作者卢卡斯·伊夫科维奇在 YouTube 拥有逾 160 万订阅者，于 2026 年 12 月 15 日逝世，享年 26 岁。',
   bio='卢卡斯·伊夫科维奇（Lucas Ivkovic，2000 年—2026 年 12 月 15 日），澳大利亚网络视频创作者，在 YouTube 与 TikTok 发布短视频。\n\n他的作品塑造了 Lucas、Timmy、Kevin、Dad、Little Lucas 与 Linda 等角色，并衍生出“10 Lucas Ivkovic”系列；其中 Little Lucas 以绿黑相间衬衫为标志。据报道，他在 YouTube 拥有逾 160 万订阅者、在 TikTok 拥有 470 万粉丝。死因未公开。',
   bioEn='Lucas Ivkovic (2000 – December 15, 2026) was an Australian YouTuber whose videos appeared on YouTube and TikTok. He created characters including Lucas, Timmy, Kevin, Dad, Little Lucas and Linda, and reported audiences of over 1.6 million YouTube subscribers and 4.7 million TikTok followers. His cause of death was not publicly confirmed.',
   facts=['职业：网络视频创作者', '平台：YouTube、TikTok', '订阅：YouTube 逾 160 万、TikTok 470 万粉丝', '享年：26 岁'],
   factsEn=['Australian YouTuber', 'Active on YouTube and TikTok', 'Over 1.6 million YouTube subscribers', 'Died at age 26'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/lucas-ivkovic', level='资料汇编·媒体节选'),

 dict(id='20261215-nur-afni-octavia', date='2026-12-15', name='努尔·阿夫尼·奥克塔维亚', nameOrig='Nur Afni Octavia', country='印度尼西亚', age=68,
   fields=['文艺'], identity='印度尼西亚歌手、演员', identityCN='印度尼西亚歌手、演员',
   identityEn='Indonesian singer and actress known for "Bila Kau Seorang Diri"',
   summary='Indonesian singer and actress known for the song "Bila Kau Seorang Diri", died at age 68.',
   summaryCN='印度尼西亚歌手、演员努尔·阿夫尼·奥克塔维亚以歌曲《Bila Kau Seorang Diri》知名，于 2026 年 12 月 15 日逝世，享年 68 岁。',
   bio='努尔·阿夫尼·萨里德维·奥克塔维亚（Nur Afni Saridewi Octavia，1958 年—2026 年 12 月 15 日），印度尼西亚歌手与演员。\n\n她以歌曲《Bila Kau Seorang Diri》闻名，1976 年参加“Bintang Radio dan Televisi”比赛出道，虽未夺冠但被评委评为最佳表演者，随后获得录制机会。她在 1970 年代走红，并于 1980 年代初继续活跃于印尼乐坛。死因未公开。',
   bioEn='Nur Afni Saridewi Octavia (1958 – December 15, 2026) was an Indonesian singer and actress known for the song "Bila Kau Seorang Diri." She rose to prominence after the 1976 Bintang Radio dan Televisi competition, where judges named her best performer, leading to a recording opportunity. Her cause of death was not publicly confirmed.',
   facts=['职业：歌手、演员', '代表作：《Bila Kau Seorang Diri》', '出道：1976 年歌唱比赛', '享年：68 岁'],
   factsEn=['Indonesian singer and actress', 'Known for "Bila Kau Seorang Diri"', 'Began with a 1976 singing contest', 'Died at age 68'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/nur-afni-octavia', level='资料汇编·媒体节选'),

 dict(id='20261215-sigbjorn-slinning', date='2026-12-15', name='西格比约恩·斯林宁', nameOrig='Sigbjørn Slinning', country='挪威', age=81,
   fields=['体育'], identity='挪威足球运动员', identityCN='挪威足球运动员',
   identityEn='Norwegian footballer who played for Viking and the national team',
   summary='Norwegian footballer who made 523 appearances for Viking and won four league titles, died at age 81.',
   summaryCN='挪威足球运动员西格比约恩·斯林宁一生效力维京队，出场 523 次并四夺联赛冠军，于 2026 年 12 月 15 日逝世，享年 81 岁。',
   bio='西格比约恩·斯林宁（Sigbjørn Slinning，1945 年 10 月 6 日—2026 年 12 月 15 日），出生于斯塔万格，挪威足球运动员。\n\n他自幼加入维京俱乐部青训，1962 年 17 岁升入一线队并首次出场，此后效力至 1976 年，为维京一线队出场 523 次。其球员生涯中，维京队于 1972、1973、1974、1975 年连续四次夺得挪威联赛冠军。他曾代表挪威青年队、U21 队出赛，1969 至 1976 年代表成年国家队。死因未公开。',
   bioEn='Sigbjørn Slinning (October 6, 1945 – December 15, 2026) was a Norwegian footballer born in Stavanger. He joined Viking’s youth setup, debuted for the first team in 1962 at 17, and made 523 appearances for the club through 1976. Viking won four consecutive Norwegian league titles (1972–1975) during his career. He represented Norway internationally from 1969 to 1976. His cause of death was not publicly confirmed.',
   facts=['职业：足球运动员', '俱乐部：维京（1962—1976，523 场）', '荣誉：挪威联赛四连冠（1972—1975）', '享年：81 岁'],
   factsEn=['Norwegian footballer', '523 appearances for Viking', 'Four Norwegian league titles', 'Died at age 81'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/sigbjorn-slinning', level='资料汇编·媒体节选'),

 dict(id='20261215-serote', date='2026-12-15', name='蒙加内·沃利·塞罗特', nameOrig='Mongane Wally Serote', country='南非', age=82,
   fields=['文艺'], identity='南非诗人、作家、文化活动家，前国家桂冠诗人', identityCN='南非诗人、前国家桂冠诗人',
   identityEn='South African poet, writer and activist who served as National Poet Laureate',
   summary='South African poet and activist who became National Poet Laureate in 2018, died at age 82.',
   summaryCN='南非诗人、作家、活动家蒙加内·沃利·塞罗特于 2018 年出任国家桂冠诗人，于 2026 年 12 月 15 日逝世，享年 82 岁。',
   bio='蒙加内·沃利·塞罗特（Mongane Wally Serote，1944 年 5 月 8 日—2026 年 12 月 15 日），出生于约翰内斯堡索菲亚镇，南非诗人、作家、文化活动家与政治活动家。\n\n他毕业于哥伦比亚大学美术专业，代表作包括长诗《第三世界快车》（Third World Express）。他积极参与反种族隔离斗争，2018 年被任命为南非国家桂冠诗人，曾获富布赖特奖学金、非洲出版诺玛奖、金花环奖、巴勃罗·聂鲁达奖及多项荣誉博士学位。死因未公开。',
   bioEn='Mongane Wally Serote (May 8, 1944 – December 15, 2026) was a South African poet, writer and activist born in Sophiatown, Johannesburg. He earned a fine arts degree at Columbia University and authored Third World Express. A participant in the anti-apartheid struggle, he was named National Poet Laureate in 2018 and won the Noma Award and the Pablo Neruda Award. His cause of death was not publicly confirmed.',
   facts=['职业：诗人、作家、活动家', '代表作：《第三世界快车》', '荣誉：南非国家桂冠诗人（2018）', '享年：82 岁'],
   factsEn=['South African poet and activist', 'Author of Third World Express', 'National Poet Laureate in 2018', 'Died at age 82'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/mongane-wally-serote', level='资料汇编·媒体节选'),

 dict(id='20261215-aleksandr-makarov', date='2026-12-15', name='亚历山大·马卡罗夫', nameOrig='Aleksandr Sergeyevich Makarov', country='俄罗斯', age=80,
   fields=['军政'], identity='俄罗斯政治家，前托木斯克市长', identityCN='俄罗斯政治家、前托木斯克市长',
   identityEn='Russian politician who served as mayor of Tomsk from 1996 to 2011',
   summary='Russian politician who served as mayor of Tomsk from 1996 to 2011, died at age 80.',
   summaryCN='俄罗斯政治家亚历山大·谢尔盖耶维奇·马卡罗夫于 1996 至 2011 年任托木斯克市长，于 2026 年 12 月 15 日逝世，享年 80 岁。',
   bio='亚历山大·谢尔盖耶维奇·马卡罗夫（Aleksandr Sergeyevich Makarov，1946 年 1 月 4 日—2026 年 12 月 15 日），出生于克拉斯诺达尔边疆区斯拉维扬斯克-库班斯基，俄罗斯政治家。\n\n他最初从事医学，毕业于托木斯克医学院后曾在克拉斯诺达尔边疆区任外科医生，后回托木斯克在精神病院任职；随后就读托木斯克国立师范大学并取得教师资格。1996 至 2011 年任托木斯克市长，曾获俄罗斯联邦“荣誉高等教育工作者”称号。死因未公开。',
   bioEn='Aleksandr Sergeyevich Makarov (January 4, 1946 – December 15, 2026) was a Russian politician born in Slavyansk-na-Kubani. Trained as a surgeon, he later taught and served as mayor of Tomsk from 1996 to 2011. He was named an Honoured Higher Education Employee of the Russian Federation. His cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：托木斯克市长（1996—2011）', '早期职业：外科医生', '享年：80 岁'],
   factsEn=['Russian politician', 'Mayor of Tomsk 1996–2011', 'Former surgeon', 'Died at age 80'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/aleksandr-sergeyevich-makarov', level='资料汇编·媒体节选'),

 dict(id='20261215-s-anbalagan', date='2026-12-15', name='S·安巴拉甘', nameOrig='S. Anbalagan', country='印度', age=76,
   fields=['军政'], identity='印度政治家，泰米尔纳德邦议员、联邦院议员', identityCN='印度政治家、联邦院议员',
   identityEn='Indian politician who served as a Tamil Nadu MLA and a member of Parliament',
   summary='Indian politician who served as a Tamil Nadu MLA and a member of the Rajya Sabha, died at age 76.',
   summaryCN='印度政治家 S·安巴拉甘曾任泰米尔纳德邦议员与联邦院议员，于 2026 年 12 月 15 日逝世，享年 76 岁。',
   bio='S·安巴拉甘（S. Anbalagan，1950 年—2026 年 12 月 15 日），印度政治家。\n\n他于 1991 至 1996 年任泰米尔纳德邦立法议会议员，2004 至 2010 年代表泰米尔纳德邦出任印度联邦院（Rajya Sabha）议员。他隶属全印安纳德拉维达进步联盟（AMMK）并任该党副主席，公共生涯横跨邦级与国家级立法机构。死因未公开。',
   bioEn='S. Anbalagan (1950 – December 15, 2026) was an Indian politician who served in the Tamil Nadu Legislative Assembly from 1991 to 1996 and in the Rajya Sabha from 2004 to 2010. He was associated with the AMMK and served as the party’s vice-president. His cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：泰米尔纳德邦议员（1991—1996）', '职务：联邦院议员（2004—2010）', '享年：76 岁'],
   factsEn=['Indian politician', 'Tamil Nadu MLA 1991–1996', 'Member of the Rajya Sabha 2004–2010', 'Died at age 76'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/s-anbalagan', level='资料汇编·媒体节选'),

 # ==================== 12-14 国际人物（上一轮遗漏，本轮补齐） ====================
 dict(id='20261214-nestor-perl', date='2026-12-14', name='内斯托尔·佩尔', nameOrig='Néstor Perl', country='阿根廷', age=86,
   fields=['军政'], identity='阿根廷政治家、律师，丘布特省前省长', identityCN='阿根廷政治家、丘布特省前省长',
   identityEn='Argentine politician and lawyer, former governor of Chubut Province',
   summary='Argentine politician and lawyer who served as governor of Chubut Province, died at age 86.',
   summaryCN='阿根廷政治家、律师、丘布特省前省长内斯托尔·佩尔于 2026 年 12 月 14 日逝世，享年 86 岁。',
   bio='内斯托尔·佩尔（Néstor Perl，1942 年—2026 年 12 月 14 日），出生于布宜诺斯艾利斯，阿根廷政治家、律师。\n\n他毕业于布宜诺斯艾利斯大学，从事刑事律师工作，1973 至 1976 年任正义党省级众议员。1987 年 9 月作为正义党候选人以大比数当选丘布特省省长，同年就任至 1990 年辞职。他是阿根廷首位犹太裔省长，也是丘布特省第二位本省出生的省长。死因未公开。',
   bioEn='Néstor Perl (1942 – December 14, 2026) was an Argentine politician and lawyer born in Buenos Aires. He studied law at the University of Buenos Aires, served as a provincial deputy from 1973 to 1976, and was elected governor of Chubut Province in 1987, serving until 1990. He was Argentina’s first governor of Jewish origin. His cause of death was not publicly confirmed.',
   facts=['职业：政治家、律师', '职务：丘布特省省长（1987—1990）', '身份：阿根廷首位犹太裔省长', '享年：86 岁'],
   factsEn=['Argentine politician and lawyer', 'Governor of Chubut 1987–1990', 'Argentina’s first Jewish governor', 'Died at age 86'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/nestor-perl', level='资料汇编·媒体节选'),

 dict(id='20261214-phillip-asiodu', date='2026-12-14', name='菲利普·阿西奥杜', nameOrig='Phillip Asiodu', country='尼日利亚', age=92,
   fields=['军政'], identity='尼日利亚外交官、前石油部长', identityCN='尼日利亚外交官、前石油部长',
   identityEn='Nigerian diplomat and former minister of petroleum',
   summary='Nigerian diplomat and former minister of petroleum, died at age 92.',
   summaryCN='尼日利亚外交官、前石油部长菲利普·阿西奥杜于 2026 年 12 月 14 日逝世，享年 92 岁。',
   bio='菲利普·丘奎多·阿西奥杜（Phillip Chukwuedo Asiodu，1934 年 2 月 26 日—2026 年 12 月 14 日），出生于尼日利亚三角洲州，尼日利亚外交官、政治家。\n\n他就读于拉各斯国王学院与 Queen’s College，1964 年进入尼日利亚公务员系统，后在雅库布·戈文将军时期任联邦常务秘书，历经比夫拉战争前后。其职业生涯还包括外交与政府高阶职务，曾任石油部长。其弟悉尼·阿西奥杜是在阿萨巴屠杀中遇害的运动员。死因未公开。',
   bioEn='Phillip Chukwuedo Asiodu (February 26, 1934 – December 14, 2026) was a Nigerian diplomat and politician born in Delta State. He joined the Nigerian civil service in 1964 and became a federal permanent secretary under Gen. Yakubu Gowon. His career included diplomatic and senior government roles, including minister of petroleum. His cause of death was not publicly confirmed.',
   facts=['职业：外交官、政治家', '职务：尼日利亚前石油部长', '职务：联邦常务秘书', '享年：92 岁'],
   factsEn=['Nigerian diplomat and politician', 'Former minister of petroleum', 'Federal permanent secretary', 'Died at age 92'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/phillip-asiodu', level='资料汇编·媒体节选'),

 dict(id='20261214-digambar-patil', date='2026-12-14', name='迪甘巴尔·帕蒂尔', nameOrig='Digambar Bapuji Pawar Patil', country='印度', age=74,
   fields=['军政'], identity='印度政治家，马哈拉施特拉邦前联邦议员', identityCN='印度政治家、前联邦议员',
   identityEn='Indian politician who represented Nanded in the Lok Sabha',
   summary='Indian politician who represented Nanded in the Lok Sabha, died at age 74.',
   summaryCN='印度政治家、马哈拉施特拉邦南德德选区前联邦议员迪甘巴尔·巴普吉·帕瓦尔·帕蒂尔于 2026 年 12 月 14 日逝世，享年 74 岁。',
   bio='迪甘巴尔·巴普吉·帕瓦尔·帕蒂尔（Digambar Bapuji Pawar Patil，1952 年 2 月 1 日—2026 年 12 月 14 日），出生于南德德，印度政治家，属印度人民党。\n\n他曾在 2014 年大选中角逐南德德选区联邦院席位，但败于国大党候选人阿肖克·查万。死因未公开。',
   bioEn='Digambar Bapuji Pawar Patil (February 1, 1952 – December 14, 2026) was an Indian politician born in Nanded and a member of the Bharatiya Janata Party. He contested the 2014 general election from Nanded but was defeated. His cause of death was not publicly confirmed.',
   facts=['职业：政治家', '党派：印度人民党', '选区：马哈拉施特拉邦南德德', '享年：74 岁'],
   factsEn=['Indian politician', 'Member of the Bharatiya Janata Party', 'Contested from Nanded', 'Died at age 74'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/digambar-bapuji-pawar-patil', level='资料汇编·媒体节选'),

 dict(id='20261214-monte-moore', date='2026-12-14', name='蒙特·摩尔', nameOrig='Monte Moore', country='美国', age=96,
   fields=['传媒'], identity='美国棒球电台播音员', identityCN='美国体育播音员、棒球解说员',
   identityEn='American sportscaster who broadcast for the Kansas City and Oakland Athletics',
   summary='American sportscaster who broadcast for the Kansas City and Oakland Athletics, died at age 96.',
   summaryCN='美国棒球播音员蒙特·摩尔长期担任堪萨斯城与奥克兰运动家队解说员，于 2026 年 12 月 14 日逝世，享年 96 岁。',
   bio='蒙特·李·摩尔（Monte Lee Moore，1930 年 7 月 26 日—2026 年 12 月 14 日），出生于俄克拉何马州霍利斯，美国体育播音员，毕业于俄克拉何马大学。\n\n他以质朴亲切的解说风格著称，1962 年成为堪萨斯城运动家队首席播音员，1968 年随球队西迁奥克兰，担任电台主播至 1977 赛季，并继续担任电视解说至 1980 年，1988 年再度回归领导运动家队电视转播。他还参与 NBC 全美棒球转播，解说 1972、1973 年世界大赛。死因未公开。',
   bioEn='Monte Lee Moore (July 26, 1930 – December 14, 2026) was an American sportscaster born in Hollis, Oklahoma. Known for his folksy broadcasting style, he became the Kansas City Athletics’ lead broadcaster in 1962, moved with the team to Oakland in 1968, and was its principal radio voice through 1977. He also worked on NBC’s World Series coverage. His cause of death was not publicly confirmed.',
   facts=['职业：体育播音员', '球队：堪萨斯城/奥克兰运动家', '解说：1972、1973 年世界大赛（NBC）', '享年：96 岁'],
   factsEn=['American sportscaster', 'Voice of the Kansas City/Oakland Athletics', 'Called World Series for NBC', 'Died at age 96'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/monte-moore', level='资料汇编·媒体节选'),

 # ==================== 国内近日讣告 3 位 ====================
 dict(id='20261214-dai-shiqiang', date='2026-12-14', name='戴世强', nameOrig='Dai Shiqiang', country='中国', age=85,
   fields=['学术','科技'], identity='中国力学家、上海大学终身教授', identityCN='中国力学家、上海大学终身教授',
   identityEn='Chinese mechanic, professor emeritus at Shanghai University',
   summary='Chinese mechanic and professor emeritus at Shanghai University, who died at age 85.',
   summaryCN='著名力学专家、上海大学终身教授戴世强因病于 2026 年 12 月 14 日在上海逝世，享年 85 岁。',
   bio='戴世强（1941 年 1 月—2026 年 12 月 14 日），出生于浙江定海，中国力学家、上海大学终身教授、博士生导师。\n\n1962 年毕业于复旦大学数学系力学专业，1966 年于中国科学院力学研究所研究生毕业，师从“两弹一星”元勋郭永怀。1966 至 1984 年先后任职于第七机械工业部、中科院力学所，投身国防科研；1984 年调入上海工业大学（现上海大学）上海市应用数学和力学研究所，协助老校长钱伟长开展研究生培养。他毕生从事流体力学、应用数学与力学史研究，主持和参与科研项目 30 余项，发表论文百余篇，编著《科研方略 18 讲》，主译《水波动力学》，合著《郭永怀传》。曾任中国力学学会第八届理事会副理事长、中国力学学会首届会士，2007 年获评全国模范教师。2026 年 12 月 14 日 22 时 49 分在上海逝世。',
   bioEn='Dai Shiqiang (January 1941 – December 14, 2026) was a Chinese mechanic and professor emeritus at Shanghai University born in Dinghai, Zhejiang. He graduated from Fudan University in 1962 and studied under Guo Yonghuai at the Chinese Academy of Sciences. He worked in fluid mechanics and applied mathematics, published over 100 papers, and co-authored the Biography of Guo Yonghuai. He died in Shanghai after an illness at age 85.',
   facts=['职业：力学家、教授', '任职：上海大学终身教授', '师从：郭永怀（“两弹一星”元勋）', '死因：因病'],
   factsEn=['Chinese mechanic and professor', 'Professor emeritus at Shanghai University', 'Student of Guo Yonghuai', 'Died after an illness'],
   source='上海大学讣告 / 澎湃新闻（2026-12-16）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://www.shu.edu.cn/info/1051/405535.htm', level='媒体讣告'),

 dict(id='20261213-ma-boxuan', date='2026-12-13', name='马博宣', nameOrig='Ma Boxuan', country='中国', age=86,
   fields=['学术','军政'], identity='中国教育家、首都经济贸易大学首任党委书记', identityCN='中国教育家、首经贸首任党委书记',
   identityEn='Chinese educator and first Party secretary of Capital University of Economics and Business',
   summary='Chinese educator and first Party secretary of Capital University of Economics and Business, who died at age 86.',
   summaryCN='中国共产党优秀党员、首都经济贸易大学首任党委书记马博宣因病于 2026 年 12 月 13 日在北京逝世，享年 86 岁。',
   bio='马博宣（1940 年—2026 年 12 月 13 日），中国共产党优秀党员，首都经济贸易大学首任党委书记。\n\n1994 年 4 月至 2001 年 8 月，他先后担任北京经贸大学（筹）、首都经济贸易大学党委书记，为学校的建设、改革和发展作出重要贡献。首都经济贸易大学由原北京经济学院与原北京财贸学院于 1995 年 3 月合并组建，是北京市属重点大学。据首都经济贸易大学离退休工作处消息，他因病医治无效于 12 月 13 日在北京辞世，遗体告别仪式于 12 月 17 日在八宝山殡仪馆举行。',
   bioEn='Ma Boxuan (1940 – December 13, 2026) was a Chinese educator and the first Party secretary of Capital University of Economics and Business. He served as the university’s Party secretary from 1994 to 2001, contributing to its construction and development. He died in Beijing after an illness at age 86.',
   facts=['职业：教育家、高校管理者', '职务：首都经济贸易大学首任党委书记', '任期：1994—2001', '死因：因病'],
   factsEn=['Chinese educator', 'First Party secretary of Capital University of Economics and Business', 'Served 1994–2001', 'Died after an illness'],
   source='首都经济贸易大学离退休工作处 / 北京日报（2026-12-16）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://news.bjd.com.cn/2026/12/16/12069513.shtml', level='媒体讣告'),

 dict(id='20261207-gao-peipu', date='2026-12-07', name='高佩璞', nameOrig='Gao Peipu', country='中国', age=77,
   fields=['社科','军政'], identity='中国抗战史研究者、八路军研究会副秘书长', identityCN='中国抗战史研究者、八路军研究会副秘书长',
   identityEn='Chinese historian of the War of Resistance and deputy secretary-general of the Eighth Route Army Research Association',
   summary='Chinese historian and deputy secretary-general of the Eighth Route Army Research Association, who died at age 77.',
   summaryCN='八路军研究会副秘书长、冀热察抗战史分会会长高佩璞因病于 2026 年 12 月 7 日在北京逝世，享年 77 岁。',
   bio='高佩璞（1949 年—2026 年 12 月 7 日），八路军研究会副秘书长、冀热察抗战史分会会长，是老红军、原总参谋部管理局副局长高克恭之子。\n\n他长期从事抗战史研究与整理工作，致力于冀热察地区抗战历史的挖掘与传播。据澎湃新闻 2026 年 12 月报道，他于 12 月 7 日在北京家中因病突发逝世，享年 77 岁。',
   bioEn='Gao Peipu (1949 – December 7, 2026) was a Chinese historian and deputy secretary-general of the Eighth Route Army Research Association, and head of its Jirechá War of Resistance History Branch. He was the son of Gao Kegong, a veteran Red Army soldier. He died suddenly of an illness at home in Beijing at age 77.',
   facts=['职业：抗战史研究者', '职务：八路军研究会副秘书长', '职务：冀热察抗战史分会会长', '死因：因病突发'],
   factsEn=['Chinese historian of the War of Resistance', 'Deputy secretary-general of the Eighth Route Army Research Association', 'Head of the Jirechá history branch', 'Died suddenly of an illness'],
   source='澎湃新闻（2026-12-16）', causeOfDeath='因病突发', causeCategory='疾病', wikipedia='https://www.thepaper.cn/newsDetail_forward_34711678', level='媒体讣告'),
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
    files = ['archive-data/2026.js','data/deaths.js','data/deaths-preview.js','data/deaths-rest.js',
             'data/obits.js','archive-data/archive-index.js']
    for f in files:
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-daily1217-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    print('构建', len(records), '条:', [(r['date'], r['name']) for r in records])

    at = (BASE/'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    assert len(add) == len(records), '存在重复 id，请检查候选人物'
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE/'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-16 增量更新；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('archive', len(arr), '+', len(add))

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
    (BASE/'data/deaths.js').write_text('window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('deaths', len(dd['rows']), '+', len(home))

    ot = (BASE/'data/obits.js').read_text(encoding='utf-8')
    od = json.loads(re.search(r'window\.OBITS_DATA\s*=\s*(\{.*\})\s*;?\s*$', ot, re.S).group(1))
    for p, r in zip(PEOPLE, records):
        if r['id'] in od:
            continue
        cn = r['bio'].strip()
        en = (r['bioEn'] or r['summary']).strip()
        od[r['id']] = {'level': p['level'], 'source': r['source'], 'textCN': cn, 'textEn': en, 'text': cn}
    (BASE/'data/obits.js').write_text('window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',',':')) + ';\n', encoding='utf-8')
    print('obits', len(od), '+', len(records))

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
