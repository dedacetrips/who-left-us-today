#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-19/18 过世人物与近日发布的中外讣告。

数据源：
1) dead-people.com 12-19（5 位国际）与 12-18 遗漏（5 位国际）详情页；
2) 中文维基/机构讣告：郝大海（12-19 中国人民大学社会学教授）、
   伍佳丽（12-19 歌手·乳腺癌）、Márta Mészáros（12-18 匈牙利导演）、
   Jahanbakhsh Pazooki（12-18 伊朗作曲家，维基讣闻）。

去重：三路（slug id / 中文名 / 原名）比对 archive 2026，均为新人物。
  刘国光虽有 12-20 人民网讣告，但实为 11-21 逝世且本站已收录（20261121-liu-guoguang），跳过。
敏感人物规则：剔除 Shanti Munda（印度纳萨尔武装叛乱领袖）、Guy Fisher（毒贩）。
  其余 14 位均符合本站纪念性收录标准。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ==================== 12-19 国内人物 ====================
 dict(id='20261219-hao-dahai', date='2026-12-19', name='郝大海', nameOrig='Hao Dahai', country='中国', age=67,
   fields=['社科','学术'], identity='中国社会学家、中国人民大学教授', identityCN='中国社会学家、中国人民大学教授',
   identityEn='Chinese sociologist and professor at Renmin University of China',
   summary='Chinese sociologist and professor at Renmin University of China, died at age 67.',
   summaryCN='中国社会学家、中国人民大学社会学院退休教授郝大海于 2026 年 12 月 19 日在北京逝世，享年 67 岁。',
   bio='郝大海（1959 年—2026 年 12 月 19 日），中国社会学家，中国人民大学社会学院退休教师、教授、博士生导师。\n\n他长期从事社会学教学与研究，主要研究方向为社会分层与流动、社会研究方法、社会变迁，聚焦改革开放后市场经济转型时期中国社会制度变迁开展了一系列深入研究。其所著教材《社会调查研究方法》被评为北京市高等教育精品教材。据澎湃新闻与中国人民大学讣告，他因病医治无效，于 2026 年 12 月 19 日 7 时在北京逝世，享年 67 岁。',
   bioEn='Hao Dahai (1959 – December 19, 2026) was a Chinese sociologist and retired professor and doctoral supervisor at the School of Sociology, Renmin University of China. His research focused on social stratification and mobility, social research methods and social change, with particular attention to China\'s institutional transformation during the market economy transition. His textbook Social Survey Research Methods was named a Beijing municipal high-education quality textbook. He died in Beijing of illness on December 19, 2026, at age 67.',
   facts=['职业：社会学家、大学教授', '机构：中国人民大学社会学院', '研究方向：社会分层与流动、社会研究方法', '享年：67 岁'],
   factsEn=['Chinese sociologist and professor', 'Renmin University of China', 'Research: social stratification and mobility', 'Died at age 67'],
   source='中国人民大学讣告／澎湃新闻（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://baike.baidu.com/item/郝大海', level='媒体讣告'),

 dict(id='20261219-wu-jiali', date='2026-12-19', name='伍佳丽', nameOrig='Wu Jiali', country='中国', age=40,
   fields=['文艺'], identity='中国歌手、《中国好声音》选手', identityCN='中国女歌手、"小巨人"',
   identityEn='Chinese singer, contestant on The Voice of China',
   summary='Chinese singer known as the "little giant" on The Voice of China, died of breast cancer at age 40.',
   summaryCN='中国女歌手伍佳丽曾因参加《中国好声音》被称"小巨人"，与乳腺癌抗争六年后于 2026 年 12 月 19 日在贵州遵义病逝，年仅 40 岁。',
   bio='伍佳丽（1986 年—2026 年 12 月 19 日），出生于贵州遵义，中国女歌手。\n\n她身高仅 1.48 米，未受系统专业训练却嗓音爆发力出众。大学期间曾参加《超级女声》《花儿朵朵》等赛事，2007 年在"我型我秀"烟台赛区获评委满分。2012 年经歌手梁凡推荐登上第一季《中国好声音》，盲选演唱《一想到你呀》获导师杨坤转身，因娇小身形与强大唱功的反差被称"小巨人"。她曾为央视动画《守卫蚂蚁村》演唱主题曲，发行迷你专辑《小巨人》，2024 年推出专辑《抱紧生命之树》。约六年前确诊乳腺癌（中晚期），此后全身多处转移，仍坚持音乐创作，临终前意识模糊时仍在哼唱自己创作的歌曲。据妹妹伍艺发布的讣告，她于 12 月 19 日在贵州遵义医科大学第二附属医院病逝。',
   bioEn='Wu Jiali (1986 – December 19, 2026) was a Chinese singer born in Zunyi, Guizhou. Standing just 1.48 meters tall, she was nicknamed the "little giant" for her powerful voice after winning a turn from coach Yang Kun on the first season of The Voice of China in 2012 with the song Yi Xiang Dao Ni Ya. She released the mini-album Little Giant and the 2024 album Embrace the Tree of Life. Diagnosed with breast cancer about six years ago, she continued composing music until the end and died at the Second Affiliated Hospital of Zunyi Medical University on December 19, 2026, aged 40.',
   facts=['职业：歌手', '代表：《中国好声音》"小巨人"、《小巨人》专辑', '籍贯：贵州遵义', '死因：乳腺癌（抗争六年）'],
   factsEn=['Chinese singer', 'Known as "little giant" on The Voice of China', 'From Zunyi, Guizhou', 'Died of breast cancer at age 40'],
   source='家属讣告／红星新闻·极目新闻（2026-12-19）', causeOfDeath='乳腺癌', causeCategory='疾病', wikipedia='https://baike.baidu.com/item/伍佳丽去世', level='媒体讣告'),

 # ==================== 12-19 国际人物（dead-people） ====================
 dict(id='20261219-niko-grafenauer', date='2026-12-19', name='尼科·格拉菲瑙尔', nameOrig='Niko Grafenauer', country='斯洛文尼亚', age=86,
   fields=['文艺'], identity='斯洛文尼亚诗人、文学史家、翻译家', identityCN='斯洛文尼亚诗人、文学史家',
   identityEn='Slovenian poet, literary historian and translator',
   summary='Slovenian poet, essayist and literary historian, a recipient of the Prešeren Award, died at age 86.',
   summaryCN='斯洛文尼亚诗人、文学史家、翻译家尼科·格拉菲瑙尔于 2026 年 12 月 19 日逝世，享年 86 岁。',
   bio='尼科·格拉菲瑙尔（Niko Grafenauer，1940 年 12 月 5 日—2026 年 12 月 19 日），出生于卢布尔雅那，斯洛文尼亚诗人、散文家、文学史家、翻译家与儿童文学作家，具南斯拉夫／斯洛文尼亚背景。\n\n他毕业于卢布尔雅那大学，长期活跃于斯洛文尼亚文坛，兼事语言学、诗歌创作与文学研究，曾获普雷舍伦奖、莱夫斯蒂克奖、普雷舍伦基金奖、索弗雷奖、延科奖及"诗歌金币"等多项文学荣誉。据 dead-people.com，其死讯于 12 月 19 日发布，死因未公开。',
   bioEn='Niko Grafenauer (December 5, 1940 – December 19, 2026) was a Slovenian poet, essayist, literary historian, translator and children\'s author born in Ljubljana. A graduate of the University of Ljubljana, he received numerous literary honors including the Prešeren Award, Levstik Award and Jenko Award. His death was announced on December 19, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：诗人、文学史家、翻译家', '出生地：卢布尔雅那', '荣誉：普雷舍伦奖、莱夫斯蒂克奖', '享年：86 岁'],
   factsEn=['Slovenian poet and literary historian', 'Born in Ljubljana', 'Recipient of the Prešeren Award', 'Died at age 86'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/niko-grafenauer', level='资料汇编·媒体节选'),

 dict(id='20261219-francois-walthery', date='2026-12-19', name='弗朗索瓦·瓦尔特里', nameOrig='François Walthéry', country='比利时', age=80,
   fields=['文艺'], identity='比利时漫画家、《娜塔莎》作者', identityCN='比利时漫画家、《娜塔莎》作者',
   identityEn='Belgian comics artist, creator of Natacha',
   summary='Belgian comics artist best known for the series Natacha, died at age 80.',
   summaryCN='比利时漫画家弗朗索瓦·瓦尔特里以漫画《娜塔莎》闻名，于 2026 年 12 月 19 日逝世，享年 80 岁。',
   bio='弗朗索瓦·瓦尔特里（François Walthéry，1946 年 1 月 17 日—2026 年 12 月 19 日），出生于比利时阿尔让托，比利时漫画家、插画家、漫画家与作家。\n\n他 1962 年进入漫画行业，曾为《Spirou》杂志创作，早期与 Mittéï 合作创作漫画《Pipo》，后以空姐题材系列《Natacha》成名，成为其代表作。他曾获瓦隆功绩勋章军官级、Diagonale 奖与圣米歇尔奖。据 dead-people.com，他于 12 月 19 日去世，死因未公开。',
   bioEn='François Walthéry (January 17, 1946 – December 19, 2026) was a Belgian comics artist, illustrator and writer born in Argenteau. He began his career in 1962, worked for Spirou magazine and early on collaborated with Mittéï on Pipo. He is best known as the creator of the stewardess series Natacha. He received the Officer of the Walloon Merit, the Prix Diagonale and the Prix Saint-Michel. His cause of death was not publicly confirmed.',
   facts=['职业：漫画家、插画家', '代表作：《娜塔莎》（Natacha）', '合作媒体：Spirou', '享年：80 岁'],
   factsEn=['Belgian comics artist', 'Known for Natacha', 'Worked for Spirou magazine', 'Died at age 80'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/francois-walthery', level='资料汇编·媒体节选'),

 dict(id='20261219-luis-landriscina', date='2026-12-19', name='路易斯·兰德里西纳', nameOrig='Luis Landriscina', country='阿根廷', age=91,
   fields=['文艺'], identity='阿根廷演员、喜剧演员、诗人', identityCN='阿根廷演员、喜剧演员',
   identityEn='Argentine actor, comedian and poet',
   summary='Argentine actor, comedian and poet, a beloved figure of Argentine popular humor, died at age 91.',
   summaryCN='阿根廷演员、喜剧演员与诗人路易斯·兰德里西纳于 2026 年 12 月 19 日逝世，享年 91 岁。',
   bio='路易斯·兰德里西纳（原名 Luigi Landriscina，1935 年 12 月 19 日—2026 年 12 月 19 日），出生于阿根廷查科省科洛尼亚巴兰达，阿根廷演员、喜剧演员与诗人。\n\n他以原名 Luigi Landriscina 出生，后以 Luis Landriscina 为艺名活跃于阿根廷演艺界，以幽默表演与"Criollo"式民间喜剧深受观众喜爱，同时从事诗歌创作。据 dead-people.com，他于 12 月 19 日去世，恰逢其 91 岁生日，死因未公开。',
   bioEn='Luis Landriscina (born Luigi Landriscina, December 19, 1935 – December 19, 2026) was an Argentine actor, comedian and poet born in Colonia Baranda, Chaco Province. He became a beloved figure of Argentine popular humor, known for his Criollo-style folk comedy, and also wrote poetry. He died on December 19, 2026, his 91st birthday; his cause of death was not publicly confirmed.',
   facts=['职业：演员、喜剧演员、诗人', '出生地：阿根廷查科省', '风格：Criollo 民间喜剧', '享年：91 岁'],
   factsEn=['Argentine actor and comedian', 'Born in Chaco Province', 'Known for Criollo folk comedy', 'Died at age 91'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/luis-landriscina', level='资料汇编·媒体节选'),

 dict(id='20261219-daniel-betancourth', date='2026-12-19', name='丹尼尔·贝坦库尔特', nameOrig='Daniel Betancourth', country='厄瓜多尔', age=46,
   fields=['文艺'], identity='厄瓜多尔歌手、词曲作者', identityCN='厄瓜多尔歌手、词曲作者',
   identityEn='Ecuadorian singer and songwriter',
   summary='Ecuadorian singer and songwriter known as Daniel Beta, died of respiratory arrest at age 46.',
   summaryCN='厄瓜多尔歌手、词曲作者丹尼尔·贝坦库尔特（艺名 Daniel Beta）因呼吸骤停于 2026 年 12 月 19 日逝世，享年 46 岁。',
   bio='丹尼尔·贝坦库尔特（Daniel Betancourth，1986 年 11 月 16 日—2026 年 12 月 19 日），出生于瓜亚基尔，厄瓜多尔歌手与词曲作者，艺名 Daniel Beta。\n\n他 2007 年成名，音乐生涯始于乐队 Doggma，后以个人身份发展。据 dead-people.com，他因呼吸骤停（respiratory arrest）于 12 月 19 日去世，享年 46 岁。',
   bioEn='Daniel Betancourth (November 16, 1986 – December 19, 2026), also known as Daniel Beta, was an Ecuadorian singer and songwriter born in Guayaquil. He came to prominence in 2007, beginning his musical career in the band Doggma before pursuing a solo path. He died of respiratory arrest on December 19, 2026, at age 46.',
   facts=['职业：歌手、词曲作者', '艺名：Daniel Beta', '出道：乐队 Doggma', '死因：呼吸骤停'],
   factsEn=['Ecuadorian singer and songwriter', 'Known as Daniel Beta', 'Began in band Doggma', 'Died of respiratory arrest'],
   source='dead-people.com（2026-12-19）', causeOfDeath='呼吸骤停', causeCategory='疾病', wikipedia='https://www.dead-people.com/daniel-betancourth', level='资料汇编·媒体节选'),

 dict(id='20261219-george-cushingberry', date='2026-12-19', name='乔治·卡欣贝里二世', nameOrig='George Cushingberry Jr.', country='美国', age=73,
   fields=['军政'], identity='美国密歇根州政治人物、前州众议员与底特律市议员', identityCN='美国密歇根州政治人物',
   identityEn='American politician, former Michigan state representative and Detroit city councilman',
   summary='American politician who served in the Michigan House and on the Detroit City Council, died at age 73.',
   summaryCN='美国密歇根州政治人物乔治·卡欣贝里二世曾任州众议院议员与底特律市议会议员，于 2026 年 12 月 19 日逝世，享年 73 岁。',
   bio='乔治·卡欣贝里二世（George Cushingberry Jr.，1953 年 1 月 6 日—2026 年 12 月 19 日），出生于密歇根州皇家橡树镇区，美国政治人物。\n\n他就读于卡斯技术高中、底特律梅西大学与韦恩州立大学，曾任密歇根州众议院议员与底特律市议会议员。据 dead-people.com，他于 12 月 19 日去世，死因未公开。',
   bioEn='George Cushingberry Jr. (January 6, 1953 – December 19, 2026) was an American politician born in Royal Oak Charter Township, Michigan. Educated at Cass Technical High School, the University of Detroit Mercy and Wayne State University, he served in the Michigan House of Representatives and on the Detroit City Council. His cause of death was not publicly confirmed.',
   facts=['职业：政治人物', '职务：密歇根州众议员、底特律市议员', '出生地：密歇根州', '享年：73 岁'],
   factsEn=['American politician', 'Michigan state representative', 'Detroit city councilman', 'Died at age 73'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/george-cushingberry-jr', level='资料汇编·媒体节选'),

 # ==================== 12-18 国际遗漏（dead-people + 维基讣闻） ====================
 dict(id='20261218-marta-meszaros', date='2026-12-18', name='马尔塔·梅萨罗什', nameOrig='Márta Mészáros', country='匈牙利', age=95,
   fields=['影视'], identity='匈牙利电影导演、编剧', identityCN='匈牙利女导演、编剧',
   identityEn='Hungarian film director and screenwriter',
   summary='Hungarian film director and screenwriter, a pioneering female director, died at age 95.',
   summaryCN='匈牙利电影导演、编剧马尔塔·梅萨罗什以女性题材纪录片与剧情片闻名，于 2026 年 12 月 18 日逝世，享年 95 岁。',
   bio='马尔塔·梅萨罗什（Márta Mészáros，1931 年 9 月 19 日—2026 年 12 月 18 日），出生于布达佩斯，匈牙利电影导演与编剧。\n\n她曾就读于莫斯科全苏国立电影学院（VGIK），早年从事纪录片创作，是 Hungarian 电影史上重要的女性导演先驱，作品多聚焦女性命运与社会议题，代表作包括《女人们》《小学生日记》等。她获贝拉·巴拉兹奖、科苏特奖、匈牙利电影大师称号及匈牙利共和国功绩勋章指挥官十字级等多项荣誉。据 dead-people.com，其死讯于 12 月 18 日发布，死因未公开。',
   bioEn='Márta Mészáros (September 19, 1931 – December 18, 2026) was a Hungarian film director and screenwriter born in Budapest. Trained at the Gerasimov Institute of Cinematography (VGIK) in Moscow, she began in documentary film and became a pioneering female director in Hungarian cinema, often exploring women\'s lives and social issues. She received the Béla Balázs Award, the Kossuth Prize and the Commander Cross of the Order of Merit of Hungary. Her death was announced on December 18, 2026; her cause of death was not publicly confirmed.',
   facts=['职业：电影导演、编剧', '出生地：布达佩斯', '荣誉：贝拉·巴拉兹奖、科苏特奖', '享年：95 岁'],
   factsEn=['Hungarian film director and screenwriter', 'Born in Budapest', 'Recipient of the Kossuth Prize', 'Died at age 95'],
   source='dead-people.com／中文维基百科（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/marta-meszaros', level='资料汇编·媒体节选'),

 dict(id='20261218-faramarz-sedighi', date='2026-12-18', name='法拉马兹·塞迪吉', nameOrig='Faramarz Sedighi', country='伊朗', age=77,
   fields=['影视'], identity='伊朗演员、电影导演', identityCN='伊朗演员、导演',
   identityEn='Iranian actor and film director',
   summary='Iranian actor and director who began a stage career in 1969 and appeared in film, died at age 77.',
   summaryCN='伊朗演员、导演法拉马兹·塞迪吉于 2026 年 12 月 18 日逝世，享年 77 岁。',
   bio='法拉马兹·塞迪吉（Faramarz Sedighi，1949 年 1 月 1 日—2026 年 12 月 18 日），出生于萨盖兹，伊朗演员、电影导演与制片人。\n\n他毕业于德黑兰大学美术学院戏剧专业，1969 年开始舞台生涯，后进入电影界，活跃于 1969 至 2010 年间，参演并参与制作多部影视作品。据 dead-people.com，他于 12 月 18 日去世，死因未公开。',
   bioEn='Faramarz Sedighi (January 1, 1949 – December 18, 2026) was an Iranian actor, film director and producer born in Saqqez. A graduate in theatre from the Faculty of Fine Arts at the University of Tehran, he began his stage career in 1969 and later moved into film, active between 1969 and 2010. His cause of death was not publicly confirmed.',
   facts=['职业：演员、导演、制片人', '教育：德黑兰大学戏剧专业', '活跃期：1969—2010', '享年：77 岁'],
   factsEn=['Iranian actor and director', 'University of Tehran, theatre', 'Active 1969–2010', 'Died at age 77'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/faramarz-sedighi', level='资料汇编·媒体节选'),

 dict(id='20261218-jahanbakhsh-pazooki', date='2026-12-18', name='贾汉巴赫什·帕祖基', nameOrig='Jahanbakhsh Pazooki', country='伊朗', age=89,
   fields=['文艺'], identity='伊朗作曲家、演奏家', identityCN='伊朗作曲家、传统乐器演奏家',
   identityEn='Iranian composer and musician',
   summary='Iranian composer and musician who mastered flute, violin and kamancheh, died at age 89.',
   summaryCN='伊朗作曲家、演奏家贾汉巴赫什·帕祖基于 2026 年 12 月 18 日逝世，享年 89 岁。',
   bio='贾汉巴赫什·帕祖基（Jahanbakhsh Pazooki，1937 年—2026 年 12 月 18 日），出生于设拉子，伊朗作曲家、作词家与演奏家。\n\n他曾学习长笛、小提琴与卡曼恰（kamancheh）等乐器，涉足诗歌、歌词、作曲、编曲与演奏多个领域。据中文维基百科 2026 年 12 月逝世人物列表与 dead-people.com，其死讯于 12 月 18 日发布，享年 89 岁，死因未公开。',
   bioEn='Jahanbakhsh Pazooki (1937 – December 18, 2026) was an Iranian composer, lyricist and musician born in Shiraz. He studied flute, violin and kamancheh and worked across poetry, songwriting, composition, arrangement and performance. His death was announced on December 18, 2026, at age 89; his cause of death was not publicly confirmed.',
   facts=['职业：作曲家、演奏家', '出生地：设拉子', '擅长：长笛、小提琴、卡曼恰', '享年：89 岁'],
   factsEn=['Iranian composer and musician', 'Born in Shiraz', 'Played flute, violin and kamancheh', 'Died at age 89'],
   source='中文维基百科·2026年12月逝世人物列表／dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://zh.wikipedia.org/wiki/2026年12月逝世人物列表', level='资料汇编·媒体节选'),

 dict(id='20261218-lawrence-sabatini', date='2026-12-18', name='劳伦斯·萨巴蒂尼', nameOrig='Lawrence Sabatini', country='加拿大', age=96,
   fields=['宗教'], identity='加拿大罗马天主教主教、坎卢普斯主教', identityCN='加拿大天主教主教、前坎卢普斯主教',
   identityEn='Canadian Roman Catholic bishop, former bishop of Kamloops',
   summary='American-born Canadian Roman Catholic prelate who served as bishop of Kamloops, died at age 96.',
   summaryCN='加拿大罗马天主教主教劳伦斯·萨巴蒂尼曾任坎卢普斯主教与温哥华辅理主教，于 2026 年 12 月 18 日逝世，享年 96 岁。',
   bio='劳伦斯·萨巴蒂尼（Lawrence Sabatini，1930 年 5 月 15 日—2026 年 12 月 18 日），出生于美国芝加哥，加拿大罗马天主教高级教士。\n\n他在芝加哥长大并感受到司铎圣召，后赴加拿大服务，曾任坎卢普斯教区主教与温哥华总教区辅理主教。据 dead-people.com，他于 12 月 18 日去世，死因未公开。',
   bioEn='Lawrence Sabatini (May 15, 1930 – December 18, 2026) was an American-born Canadian Roman Catholic prelate born in Chicago. Raised in Chicago, he felt a calling to the priesthood and later served in Canada, becoming bishop of Kamloops and auxiliary bishop of Vancouver. His cause of death was not publicly confirmed.',
   facts=['职业：天主教主教', '职务：坎卢普斯主教、温哥华辅理主教', '出生地：美国芝加哥', '享年：96 岁'],
   factsEn=['Roman Catholic bishop', 'Bishop of Kamloops', 'Auxiliary bishop of Vancouver', 'Died at age 96'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/lawrence-sabatini', level='资料汇编·媒体节选'),

 dict(id='20261218-giuseppe-di-giugno', date='2026-12-18', name='朱塞佩·迪朱尼奥', nameOrig='Giuseppe di Giugno', country='意大利', age=89,
   fields=['科技'], identity='意大利物理学家、发明家', identityCN='意大利物理学家、发明家',
   identityEn='Italian physicist and inventor',
   summary='Italian physicist who researched matter-antimatter interactions and pioneered electronic music instruments, died at age 89.',
   summaryCN='意大利物理学家、发明家朱塞佩·迪朱尼奥于 2026 年 12 月 18 日逝世，享年 89 岁。',
   bio='朱塞佩·迪朱尼奥（Giuseppe di Giugno，1937 年 1 月 1 日—2026 年 12 月 18 日），出生于利比亚班加西，意大利物理学家与发明家。\n\n他 1961 年毕业于罗马大学物理专业，同年着手研究物质—反物质相互作用，1961 至 1975 年在弗拉斯卡蒂国家核物理实验室从事该领域研究。他亦是电子音乐与数字合成器领域的先驱发明家。据 dead-people.com，他于 12 月 18 日去世，死因未公开。',
   bioEn='Giuseppe di Giugno (January 1, 1937 – December 18, 2026) was an Italian physicist and inventor born in Benghazi. He graduated in physics from the University of Rome in 1961, the year he began research on matter-antimatter interactions, working at the National Laboratory of Nuclear Physics in Frascati from 1961 to 1975. He was also a pioneer inventor in electronic music and digital synthesizers. His cause of death was not publicly confirmed.',
   facts=['职业：物理学家、发明家', '教育：罗马大学（1961）', '研究：物质—反物质相互作用', '享年：89 岁'],
   factsEn=['Italian physicist and inventor', 'University of Rome, 1961', 'Research on matter-antimatter', 'Died at age 89'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/giuseppe-di-giugno', level='资料汇编·媒体节选'),

 dict(id='20261218-mohammad-asafuddowla', date='2026-12-18', name='穆罕默德·阿萨福杜拉', nameOrig='Mohammad Asafuddowla', country='孟加拉国', age=89,
   fields=['文艺','军政'], identity='孟加拉国作词家、作曲家、政府行政官员', identityCN='孟加拉国作词家、作曲家',
   identityEn='Bangladeshi lyricist, composer and government administrator',
   summary='Bangladeshi lyricist, composer and government administrator, an Ekushey Padak recipient, died at age 89.',
   summaryCN='孟加拉国作词家、作曲家与政府行政官员穆罕默德·阿萨福杜拉于 2026 年 12 月 18 日逝世，享年 89 岁。',
   bio='穆罕默德·阿萨福杜拉（Mohammad Asafuddowla，1936 年—2026 年 12 月 18 日），出生于戈帕尔甘杰，孟加拉国作词家、作曲家、演说家与政府行政官员。\n\n他就读于法里德普尔县立学校，后在达卡大学学习英国文学，进入孟加拉国民政部门任职，并获孟加拉国最高平民荣誉之一"Ekushey Padak"奖。据 dead-people.com，他于 12 月 18 日去世，死因未公开。',
   bioEn='Mohammad Asafuddowla (1936 – December 18, 2026) was a Bangladeshi lyricist, composer, orator and government administrator born in Gopalganj. Educated at Faridpur Zilla School and the University of Dhaka (English literature), he joined the Bangladesh civil service and received the Ekushey Padak, one of the country\'s highest civilian honors. His cause of death was not publicly confirmed.',
   facts=['职业：作词家、作曲家、行政官员', '出生地：戈帕尔甘杰', '荣誉：Ekushey Padak 奖', '享年：89 岁'],
   factsEn=['Bangladeshi lyricist and composer', 'Born in Gopalganj', 'Recipient of the Ekushey Padak', 'Died at age 89'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/mohammad-asafuddowla', level='资料汇编·媒体节选'),

 dict(id='20261218-mohsen-kharazi', date='2026-12-18', name='穆赫辛·哈拉齐', nameOrig='Mohsen Kharazi', country='伊朗', age=89,
   fields=['宗教'], identity='伊朗阿亚图拉、法学家、神学家', identityCN='伊朗阿亚图拉、法学家',
   identityEn='Iranian ayatollah, jurist and theologian',
   summary='Iranian ayatollah and jurist, father of former foreign minister Mohammad-Bagher Kharazi, died at age 89.',
   summaryCN='伊朗阿亚图拉、法学家穆赫辛·哈拉齐于 2026 年 12 月 18 日逝世，享年 89 岁。',
   bio='穆赫辛·哈拉齐（Mohsen Kharazi，又名 Seyyed Mohsen Kharazi，1937 年 1 月 1 日—2026 年 12 月 18 日），出生于德黑兰，伊朗阿亚图拉、法学家与神学家。\n\n他长期从事宗教学术与法律研究，其子穆罕默德-巴盖尔·哈拉齐曾任伊朗外交部长，另一子萨德格·哈拉齐亦为外交官。据 dead-people.com，他于 12 月 18 日去世，死因未公开。',
   bioEn='Mohsen Kharazi (also known as Seyyed Mohsen Kharazi, January 1, 1937 – December 18, 2026) was an Iranian ayatollah, jurist and theologian born in Tehran. His sons include Mohammad-Bagher Kharazi, a former Iranian foreign minister, and Sadegh Kharazi, also a diplomat. His cause of death was not publicly confirmed.',
   facts=['职业：阿亚图拉、法学家、神学家', '出生地：德黑兰', '家族：两子均为外交官', '享年：89 岁'],
   factsEn=['Iranian ayatollah and jurist', 'Born in Tehran', 'Father of two diplomats', 'Died at age 89'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/mohsen-kharazi', level='资料汇编·媒体节选'),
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
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-daily1220-' + ts))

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
        '// 2026 年逝世人物（12-19 增量更新；按日期降序）\n'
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

    import split_deaths
    split_deaths.main()

if __name__ == '__main__':
    main()
