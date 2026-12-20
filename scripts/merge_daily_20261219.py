#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-17/18/16 过世人物与近日发布的中外讣告。

数据源：
1) dead-people.com 12-17（11 位）、12-16 遗漏（6 位）、12-15 遗漏（1 位）详情页；
2) 中文维基/机构讣告 12-18 国际人物 3 位：雅伊尔·察班、丹·马林、詹妮薇芙·布卓；
3) 国内近日讣告 5 位：金国藩（12-17 清华讣告）、西冰（12-17）、魏东（12-17），
   刘冬生（12-16 西安易俗社讣告）、周德安（12-16 北京中医医院讣告）。

去重：三路（slug id / 中文名 / 原名）比对 archive 2026，均为新人物。
  丹·马林 slug 子串仅误匹配 bogdan-marinescu，非同一人。
敏感人物规则：本轮候选无恐怖分子/杀人犯/性侵者/黑帮等，全部符合纪念性收录标准。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ==================== 12-18 国际人物 ====================
 dict(id='20261218-genevieve-bujold', date='2026-12-18', name='詹妮薇芙·布卓', nameOrig='Geneviève Bujold', country='加拿大', age=84,
   fields=['影视'], identity='加拿大女演员', identityCN='加拿大女演员',
   identityEn='Canadian actress',
   summary='Canadian actress whose career spanned six decades, best known for Anne of the Thousand Days, died at age 84.',
   summaryCN='加拿大女演员詹妮薇芙·布卓以《安妮的一千日》等影片闻名，于 2026 年 12 月 18 日逝世，享年 84 岁。',
   bio='詹妮薇芙·布卓（Geneviève Bujold，1942 年 7 月 1 日—2026 年 12 月 18 日），出生于加拿大蒙特利尔，加拿大女演员。\n\n她 1962 年以法语片《Amanita Pestilens》开启银幕生涯，1969 年在英国影片《安妮的一千日》中饰演安妮·博林，获金球奖剧情类最佳女主角并获奥斯卡最佳女主角提名。其代表作还包括《迷恋》（Obsession）、《昏厥》（Coma）、《伟大的诱惑》、《死亡热线》（Dead Ringers）、《Still Mine》等，并两度获加拿大总督表演艺术奖。她活跃影坛逾六十年，2021 年后淡出。死因未公开。',
   bioEn='Geneviève Bujold (July 1, 1942 – December 18, 2026) was a Canadian actress born in Montreal. She began her screen career in 1962 and won the Golden Globe for Best Actress in a Drama for portraying Anne Boleyn in Anne of the Thousand Days (1969), earning an Academy Award nomination. Her credits include Obsession, Coma, Dead Ringers and Still Mine, and she twice received the Governor General’s Performing Arts Award. Her cause of death was not publicly confirmed.',
   facts=['职业：演员', '代表作：《安妮的一千日》（1969）', '荣誉：金球奖剧情类最佳女主角、总督表演艺术奖', '享年：84 岁'],
   factsEn=['Canadian actress', 'Known for Anne of the Thousand Days (1969)', 'Golden Globe winner for Best Actress', 'Died at age 84'],
   source='中文维基百科·2026年12月逝世人物列表（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://zh.wikipedia.org/wiki/2026%E5%B9%B412%E6%9C%88%E9%80%9D%E4%B8%96%E4%BA%BA%E7%89%A9%E5%88%97%E8%A1%A8', level='资料汇编·媒体节选'),

 dict(id='20261218-yair-tzaban', date='2026-12-18', name='雅伊尔·察班', nameOrig='Yair Tzaban', country='以色列', age=96,
   fields=['军政'], identity='以色列政治人物、学者、社会活动家', identityCN='以色列政治人物、前移民吸收部长',
   identityEn='Israeli politician, scholar and social activist, former minister of immigrant absorption',
   summary='Israeli politician and scholar who served in the Knesset and as minister of immigrant absorption, died at age 96.',
   summaryCN='以色列政治人物、学者雅伊尔·察班曾任以色列国会议员与移民吸收部长，于 2026 年 12 月 18 日逝世，享年 96 岁。',
   bio='雅伊尔·察班（Yair Tzaban，1930 年—2026 年 12 月 18 日），以色列政治人物、学者与社会活动家。\n\n他长期活跃于以色列政坛，1981 至 1996 年当选以色列国会（Knesset）议员，1992 至 1996 年出任移民吸收部长。他也是推动以色列开放与移民政策的重要人物，晚年投身学术与公益事业。据中文维基百科 2026 年 12 月逝世人物列表，其死讯于 12 月 18 日发布，享年 96 岁。',
   bioEn='Yair Tzaban (1930 – December 18, 2026) was an Israeli politician, scholar and social activist. He served as a member of the Knesset from 1981 to 1996 and as Israel’s minister of immigrant absorption from 1992 to 1996. His death was announced on December 18, 2026, at age 96.',
   facts=['职业：政治人物、学者', '职务：以色列国会议员（1981—1996）', '职务：移民吸收部长（1992—1996）', '享年：96 岁'],
   factsEn=['Israeli politician and scholar', 'Member of the Knesset 1981–1996', 'Minister of Immigrant Absorption 1992–1996', 'Died at age 96'],
   source='中文维基百科·2026年12月逝世人物列表（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://zh.wikipedia.org/wiki/2026%E5%B9%B412%E6%9C%88%E9%80%9D%E4%B8%96%E4%BA%BA%E7%89%A9%E5%88%97%E8%A1%A8', level='资料汇编·媒体节选'),

 dict(id='20261218-dan-marin', date='2026-12-18', name='丹·马林', nameOrig='Dan Marin', country='罗马尼亚', age=78,
   fields=['体育'], identity='罗马尼亚手球运动员、前罗马尼亚秘密警察', identityCN='罗马尼亚手球运动员、前秘密警察',
   identityEn='Romanian handball player and former secret police officer',
   summary='Romanian handball player and former secret police officer, died at age 78.',
   summaryCN='罗马尼亚手球运动员、前罗马尼亚秘密警察丹·马林于 2026 年 12 月 18 日逝世，享年 78 岁。',
   bio='丹·马林（Dan Marin，1948 年—2026 年 12 月 18 日），罗马尼亚手球运动员，曾效力于罗马尼亚手球界，并曾任罗马尼亚秘密警察（Securitate）人员。据中文维基百科 2026 年 12 月逝世人物列表，其死讯于 12 月 18 日发布，享年 78 岁。更多生平细节未见公开详细报道。',
   bioEn='Dan Marin (1948 – December 18, 2026) was a Romanian handball player and a former officer of Romania’s secret police (Securitate). His death was announced on December 18, 2026, at age 78.',
   facts=['职业：手球运动员', '曾任职：罗马尼亚秘密警察', '享年：78 岁'],
   factsEn=['Romanian handball player', 'Former secret police officer', 'Died at age 78'],
   source='中文维基百科·2026年12月逝世人物列表（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://zh.wikipedia.org/wiki/2026%E5%B9%B412%E6%9C%88%E9%80%9D%E4%B8%96%E4%BA%BA%E7%89%A9%E5%88%97%E8%A1%A8', level='资料汇编·媒体节选'),

 # ==================== 12-17 国际人物（dead-people） ====================
 dict(id='20261217-pat-vegas', date='2026-12-17', name='帕特·维加斯', nameOrig='Pat Vegas', country='美国', age=85,
   fields=['文艺'], identity='美国音乐人、Redbone 乐队贝斯手与制作人', identityCN='美国音乐人、Redbone 乐队成员',
   identityEn='American musician, bassist and producer of Redbone',
   summary='American musician and member of the band Redbone, known for "Come and Get Your Love", died of a stroke at age 85.',
   summaryCN='美国音乐人、Redbone 乐队贝斯手帕特·维加斯因中风并发症于 2026 年 12 月 17 日逝世，享年 85 岁。',
   bio='帕特·维加斯（Pat Vegas，原名 Patrick Morales Vasquez-Vegas，1946 年 3 月 17 日—2026 年 12 月 17 日），出生于加利福尼亚州科阿林加，美国音乐人、歌手、词曲作者与制作人。\n\n他与兄弟“洛利”·瓦斯克斯-维加斯组建乐队，1960 年迁往洛杉矶并改用维加斯姓氏，先后加入 The Sharks、The Avantis 与 Pat & Lolly Vegas，1961 年发行首支单曲《I Wanna Be a Movie Star》。作为 Redbone 乐队核心成员，他参与创作并演唱《Come and Get Your Love》《The Witch Queen of New Orleans》《Maggie》等名曲。据 dead-people.com，他因中风并发症去世。',
   bioEn='Pat Vegas (born Patrick Morales Vasquez-Vegas, March 17, 1946 – December 17, 2026) was an American musician, singer, songwriter and producer born in Coalinga, California. He and his brother Lolly performed as the Vegas Brothers before forming Redbone, known for hits including "Come and Get Your Love" and "The Witch Queen of New Orleans." He died from complications of a stroke at age 85.',
   facts=['职业：音乐人、贝斯手、制作人', '乐队：Redbone、Pat & Lolly Vegas', '代表作：《Come and Get Your Love》', '死因：中风并发症'],
   factsEn=['American musician and producer', 'Member of Redbone', 'Known for "Come and Get Your Love"', 'Died of a stroke'],
   source='dead-people.com（2026-12-17）', causeOfDeath='中风并发症', causeCategory='疾病', wikipedia='https://www.dead-people.com/pat-vegas', level='资料汇编·媒体节选'),

 dict(id='20261217-susan-walsh', date='2026-12-17', name='苏珊·沃尔什', nameOrig='Susan Walsh', country='美国', age=64,
   fields=['体育'], identity='美国游泳运动员、泛美运动会金牌得主', identityCN='美国游泳运动员',
   identityEn='American swimmer, Pan American Games gold medalist',
   summary='American swimmer who won medals at the 1982 World Aquatics Championships and the Pan American Games, died of colon cancer at age 64.',
   summaryCN='美国游泳运动员苏珊·沃尔什曾获泛美运动会金牌与世界游泳锦标赛银牌，因结肠癌于 2026 年 12 月 17 日逝世，享年 64 岁。',
   bio='苏珊·沃尔什（Susan Walsh，婚后名 Susan Stankavage，1962 年 1 月 1 日—2026 年 12 月 17 日），出生于纽约州汉堡，美国游泳运动员。\n\n她就读于北卡罗来纳大学教堂山分校，在教练弗兰克·康福特麾下主攻仰泳。1980 年她取得 100 米仰泳奥运资格，却因美国抵制莫斯科奥运会而未能参赛；1984 年又以 0.01 秒之差错过奥运。她曾获泛美运动会金牌与 1982 年世界游泳锦标赛银牌，2003 年入选北卡罗来纳体育名人堂。据 dead-people.com，她因结肠癌去世。',
   bioEn='Susan Walsh (also known as Susan Stankavage, January 1, 1962 – December 17, 2026) was an American swimmer born in Hamburg, New York. She qualified for the 100-meter backstroke at the 1980 Olympics but was unable to compete due to the U.S.-led boycott of the Moscow Games. She won gold at the Pan American Games and silver at the 1982 World Aquatics Championships, and was inducted into the North Carolina Sports Hall of Fame in 2003. She died of colon cancer at age 64.',
   facts=['职业：游泳运动员', '主项：100 米仰泳', '荣誉：泛美运动会金牌、1982 世锦赛银牌', '死因：结肠癌'],
   factsEn=['American swimmer', '100-meter backstroke specialist', 'Pan American Games gold medalist', 'Died of colon cancer'],
   source='dead-people.com（2026-12-17）', causeOfDeath='结肠癌', causeCategory='疾病', wikipedia='https://www.dead-people.com/susan-walsh-swimmer', level='资料汇编·媒体节选'),

 dict(id='20261217-robin-dixon', date='2026-12-17', name='罗宾·迪克森', nameOrig='Robin Dixon, 3rd Baron Glentoran', country='英国', age=91,
   fields=['军政','体育'], identity='英国贵族、上议院议员、奥运雪车冠军', identityCN='英国贵族、前上议院议员、奥运雪车冠军',
   identityEn='British life peer, member of the House of Lords and Olympic bobsleigh champion',
   summary='British life peer and Olympic champion bobsledder who won gold at the 1964 Winter Olympics, died at age 91.',
   summaryCN='英国贵族、上议院议员、奥运雪车冠军罗宾·迪克森（第三代格伦托兰男爵）于 2026 年 12 月 17 日逝世，享年 91 岁。',
   bio='罗宾·迪克森（Thomas Robin Valerian Dixon，第三代格伦托兰男爵，1935 年 4 月 21 日—2026 年 12 月 17 日），出生于伦敦，英国终身贵族、上议院议员、军官与雪车运动员。\n\n他就读于伊顿公学，1954 至 1966 年服役于掷弹兵卫队，曾赴塞浦路斯。1964 年他获准休假参加因斯布鲁克冬奥会，作为飞行员托尼·纳什的刹车手夺得双人雪车金牌；二人还在 1963、1965、1966 年世界锦标赛收获奖牌。他后来任北爱尔兰多项公职，获大英帝国司令勋章。死因未公开。',
   bioEn='Robin Dixon, 3rd Baron Glentoran (April 21, 1935 – December 17, 2026) was a British life peer, member of the House of Lords, army officer and Olympic bobsledder. Educated at Eton, he served with the Grenadier Guards and won gold in the two-man bobsleigh at the 1964 Innsbruck Winter Olympics as brakeman for Tony Nash. He was appointed CBE. His cause of death was not publicly confirmed.',
   facts=['职业：贵族、政治家、雪车运动员', '荣誉：1964 年冬奥会双人雪车金牌', '职务：英国上议院议员', '享年：91 岁'],
   factsEn=['British life peer and bobsledder', '1964 Olympic gold in two-man bobsleigh', 'Member of the House of Lords', 'Died at age 91'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/robin-dixon-3rd-baron-glentoran', level='资料汇编·媒体节选'),

 dict(id='20261217-les-jones', date='2026-12-17', name='莱斯·琼斯', nameOrig='Les Jones', country='英国', age=78,
   fields=['体育'], identity='英格兰橄榄球联盟运动员', identityCN='英格兰橄榄球联盟运动员',
   identityEn='English rugby league footballer',
   summary='English rugby league footballer who played for St Helens and represented England and Great Britain, died at age 78.',
   summaryCN='英格兰橄榄球联盟运动员莱斯·琼斯曾效力圣海伦斯并代表英格兰与英国队，于 2026 年 12 月 17 日逝世，享年 78 岁。',
   bio='莱斯·琼斯（Les Jones，1948 年 7 月 19 日—2026 年 12 月 17 日），出生于兰开夏郡圣海伦斯布莱克布鲁克，英格兰橄榄球联盟运动员。\n\n他司职边锋或中卫，职业生涯横跨 1960、1970 与 1980 年代，俱乐部效力于圣海伦斯，并代表兰开夏郡、英格兰与英国（Great Britain）出赛。据 dead-people.com，他于 12 月 17 日去世，死因未公开。',
   bioEn='Les Jones (July 19, 1948 – December 17, 2026) was an English rugby league footballer born in Blackbrook, St Helens. A wing or centre, he played professionally across three decades for St Helens and represented Lancashire, England and Great Britain. His cause of death was not publicly confirmed.',
   facts=['职业：橄榄球联盟运动员', '位置：边锋／中卫', '俱乐部：圣海伦斯', '享年：78 岁'],
   factsEn=['English rugby league footballer', 'Wing or centre', 'Played for St Helens', 'Died at age 78'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/les-jones-rugby-league-born-1948', level='资料汇编·媒体节选'),

 dict(id='20261217-serge-moati', date='2026-12-17', name='塞尔日·莫阿蒂', nameOrig='Serge Moati', country='法国', age=80,
   fields=['传媒','影视'], identity='法国记者、电视主持人、电影导演', identityCN='法国记者、电视主持人、电影导演',
   identityEn='French journalist, television presenter and film director',
   summary='French journalist, television presenter and film director of Tunisian-Jewish origin, died at age 80.',
   summaryCN='法国记者、电视主持人、电影导演塞尔日·莫阿蒂于 2026 年 12 月 17 日逝世，享年 80 岁。',
   bio='塞尔日·莫阿蒂（原名 Henry Moati，1946 年 8 月 17 日—2026 年 12 月 17 日），出生于突尼斯，法国记者、电视主持人、电影导演与作家，具突尼斯犹太裔背景。\n\n他曾在突尼斯 Carnot 高中与巴黎凡尔赛 Michelet 中学就读，职业横跨新闻、电视与电影，兼任编剧、演员、制片人与小说家，曾为弗朗索瓦·密特朗担任政治顾问。他执导并出演多部政治与历史题材影视作品，著有多部书籍。据 dead-people.com，他在布洛涅-比扬古去世，死因未公开。',
   bioEn='Serge Moati (born Henry Moati, August 17, 1946 – December 17, 2026) was a French journalist, television presenter and film director of Tunisian-Jewish origin, born in Tunis. His career spanned journalism, television and cinema, and he also worked as a political consultant for François Mitterrand. He died in Boulogne-Billancourt; his cause of death was not publicly confirmed.',
   facts=['职业：记者、电视主持人、导演', '出生地：突尼斯', '身份：密特朗政治顾问', '享年：80 岁'],
   factsEn=['French journalist and film director', 'Born in Tunis', 'Political consultant to François Mitterrand', 'Died at age 80'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/serge-moati', level='资料汇编·媒体节选'),

 dict(id='20261217-walter-makhulu', date='2026-12-17', name='沃尔特·科措·马库卢', nameOrig='Walter Khotso Makhulu', country='南非', age=91,
   fields=['宗教'], identity='南非圣公会大主教、中非大主教', identityCN='南非圣公会大主教、前中非大主教',
   identityEn='South African Anglican prelate, former Archbishop of Central Africa',
   summary='South African Anglican prelate who served as Archbishop of Central Africa and Bishop of Botswana, died at age 91.',
   summaryCN='南非圣公会主教、前中非大主教沃尔特·科措·马库卢于 2026 年 12 月 17 日逝世，享年 91 岁。',
   bio='沃尔特·科措·马库卢（Walter Paul Khotso Makhulu，1935 年—2026 年 12 月 17 日），出生于约翰内斯堡，南非圣公会高级教士。\n\n他毕业于罗塞滕维尔圣彼得神学院与伯明翰塞尔橡树学院，1957 年任执事、1958 年任牧师，曾在伦敦与多台任职，并任世界基督教协进会东非秘书。1980 至 2001 年任中非大主教，兼任博茨瓦纳主教。他曾任博茨瓦纳人权中心 Ditshwanelo 的保护人，公开支持包容性立场，获圣米迦勒及圣乔治勋爵勋章。死因未公开。',
   bioEn='Walter Paul Khotso Makhulu (1935 – December 17, 2026) was a South African Anglican prelate born in Johannesburg. Ordained deacon in 1957 and priest in 1958, he served in London and East Africa and became Archbishop of Central Africa in 1980, a post he held until 2001, while also serving as Bishop of Botswana. He was a patron of the Botswana Centre for Human Rights. His cause of death was not publicly confirmed.',
   facts=['职业：圣公会大主教', '职务：中非大主教（1980—2001）', '职务：博茨瓦纳主教', '享年：91 岁'],
   factsEn=['South African Anglican prelate', 'Archbishop of Central Africa 1980–2001', 'Bishop of Botswana', 'Died at age 91'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/walter-khotso-makhulu', level='资料汇编·媒体节选'),

 dict(id='20261217-martin-van-den-bossche', date='2026-12-17', name='马丁·范登博斯', nameOrig='Martin Van Den Bossche', country='比利时', age=85,
   fields=['体育'], identity='比利时职业公路自行车运动员', identityCN='比利时职业自行车运动员',
   identityEn='Belgian professional road racing cyclist',
   summary='Belgian professional cyclist who won the mountains classification at the 1970 Giro d’Italia, died at age 85.',
   summaryCN='比利时职业自行车运动员马丁·范登博斯曾获 1970 年环意自行车赛爬坡王，于 2026 年 12 月 17 日逝世，享年 85 岁。',
   bio='马丁·范登博斯（Martin Van Den Bossche，1941 年 3 月 10 日—2026 年 12 月 17 日），出生于比利时欣赫恩，比利时职业公路自行车运动员。\n\n他在环法自行车赛两度进入总成绩前十，并在 1970 年环意自行车赛夺得爬坡积分榜（Mountains classification）冠军。他是著名车手埃迪·默克斯的得力副将，被誉为“忠诚的仆人”。据 dead-people.com，他在比利时博尔讷姆去世，死因未公开。',
   bioEn='Martin Van Den Bossche (March 10, 1941 – December 17, 2026) was a Belgian professional road racing cyclist born in Hingene. He twice finished in the top 10 of the Tour de France and won the mountains classification at the 1970 Giro d’Italia. Known as a loyal domestique to Eddy Merckx, he died in Bornem, Belgium; his cause of death was not publicly confirmed.',
   facts=['职业：公路自行车运动员', '荣誉：1970 环意爬坡王', '身份：埃迪·默克斯副将', '享年：85 岁'],
   factsEn=['Belgian professional cyclist', '1970 Giro d’Italia mountains classification winner', 'Domestique to Eddy Merckx', 'Died at age 85'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/martin-van-den-bossche', level='资料汇编·媒体节选'),

 dict(id='20261217-alireza-marandi', date='2026-12-17', name='阿里礼萨·马兰迪', nameOrig='Alireza Marandi', country='伊朗', age=87,
   fields=['医药','军政'], identity='伊朗儿科医生、医学教授、前卫生部长', identityCN='伊朗儿科医生、前卫生部长',
   identityEn='Iranian physician, professor and former minister of health',
   summary='Iranian physician and politician who twice served as minister of health and medical education, died at age 87.',
   summaryCN='伊朗儿科医生、前卫生与医学教育部长阿里礼萨·马兰迪于 2026 年 12 月 17 日逝世，享年 87 岁。',
   bio='阿里礼萨·马兰迪（Alireza Marandi，1939 年 12 月 3 日—2026 年 12 月 17 日），出生于伊斯法罕，伊朗儿科医生、医学教授与政治人物。\n\n他毕业于德黑兰大学，任沙希德·贝赫什提医科大学儿科与新生儿学教授，赴美前曾在赖特州立大学任副教授。伊朗伊斯兰革命后回国，两度出任卫生与医学教育部长（穆萨维内阁与拉夫桑贾尼第二任期），在任九年推动医学教育与医疗体系整合，在全国 29 个省建立医科大学。他曾任伊朗新生儿学会主席等职。死因未公开。',
   bioEn='Alireza Marandi (December 3, 1939 – December 17, 2026) was an Iranian physician, professor and politician born in Isfahan. A professor of pediatrics and neonatology, he served two terms as Iran’s minister of health and medical education, overseeing the integration of medical education and health care and the establishment of medical universities in all 29 provinces. His cause of death was not publicly confirmed.',
   facts=['职业：儿科医生、医学教授、政治人物', '职务：伊朗卫生与医学教育部长（两任）', '领域：新生儿学', '享年：87 岁'],
   factsEn=['Iranian physician and professor', 'Twice minister of health and medical education', 'Specialist in neonatology', 'Died at age 87'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/alireza-marandi', level='资料汇编·媒体节选'),

 dict(id='20261217-harvey-goldsmith', date='2026-12-17', name='哈维·戈德史密斯', nameOrig='Harvey Goldsmith', country='英国', age=80,
   fields=['文艺'], identity='英国演出制作人、Live Aid 与 Live 8 主办者', identityCN='英国演出制作人',
   identityEn='English promoter of performing arts, organiser of Live Aid and Live 8',
   summary='English performing arts promoter behind Live Aid and Live 8, died at age 80.',
   summaryCN='英国演出制作人哈维·戈德史密斯因主办 Live Aid、Live 8 等大型慈善演唱会闻名，于 2026 年 12 月 17 日逝世，享年 80 岁。',
   bio='哈维·戈德史密斯（Harvey Goldsmith，1946 年 3 月 4 日—2026 年 12 月 17 日），出生于埃奇韦尔，英国演出制作人。\n\n他 1966 年入行，以制作摇滚与慈善演唱会著称，包括 1985 年在温布利体育场举办的 Live Aid，以及 Live 8、威尔士亲王信托基金电视演出、皇家阿尔伯特音乐厅青少年癌症信托音乐会等。他曾与皇后乐队、大卫·鲍伊、平克·弗洛伊德、U2、麦当娜、鲍勃·迪伦、滚石乐队等合作，并管理 Streetwalkers 乐队与吉他手杰夫·贝克，获大英帝国司令勋章。死因未公开。',
   bioEn='Harvey Goldsmith (March 4, 1946 – December 17, 2026) was an English performing arts promoter born in Edgware. He began his career in 1966 and became known for organising Live Aid at Wembley in 1985, Live 8, and the Teenage Cancer Trust concerts at the Royal Albert Hall. He worked with artists including Queen, David Bowie, Pink Floyd, U2 and the Rolling Stones, and was appointed CBE. His cause of death was not publicly confirmed.',
   facts=['职业：演出制作人', '代表作：Live Aid（1985）、Live 8', '合作艺人：皇后乐队、大卫·鲍伊等', '享年：80 岁'],
   factsEn=['English performing arts promoter', 'Organiser of Live Aid and Live 8', 'Worked with Queen, David Bowie and others', 'Died at age 80'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/harvey-goldsmith', level='资料汇编·媒体节选'),

 dict(id='20261217-recom-echiverri', date='2026-12-17', name='雷科姆·埃奇韦里', nameOrig='Recom Echiverri', country='菲律宾', age=72,
   fields=['军政'], identity='菲律宾律师、政治人物、卡洛坎市前市长', identityCN='菲律宾政治人物、卡洛坎市前市长',
   identityEn='Filipino lawyer and politician, former mayor of Caloocan',
   summary='Filipino lawyer and politician who served as mayor of Caloocan and a member of the House of Representatives, died at age 72.',
   summaryCN='菲律宾律师、政治人物、卡洛坎市前市长雷科姆·埃奇韦里于 2026 年 12 月 17 日逝世，享年 72 岁。',
   bio='雷科姆·埃奇韦里（Enrico “Recom” Reantillo Echiverri，1954 年 11 月 18 日—2026 年 12 月 17 日），出生于马尼拉，菲律宾律师、政治人物与公务员。\n\n他先后就读于圣贝达大学、马尼拉雅典耀大学（1981 年法学学士）与德拉萨阿拉内塔大学。从政前曾在劳动与就业部任仲裁员与调解员，1998 至 2004 年、2013 至 2016 年两度代表卡洛坎市第一选区出任众议员，2004 至 2013 年任卡洛坎市长。死因未公开。',
   bioEn='Enrico "Recom" Reantillo Echiverri (November 18, 1954 – December 17, 2026) was a Filipino lawyer and politician born in Manila. He represented Caloocan’s 1st district in the House of Representatives (1998–2004, 2013–2016) and served as mayor of Caloocan from 2004 to 2013. His cause of death was not publicly confirmed.',
   facts=['职业：律师、政治人物', '职务：卡洛坎市长（2004—2013）', '职务：菲律宾众议员（两任）', '享年：72 岁'],
   factsEn=['Filipino lawyer and politician', 'Mayor of Caloocan 2004–2013', 'Member of the House of Representatives', 'Died at age 72'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/recom-echiverri', level='资料汇编·媒体节选'),

 dict(id='20261217-kent-vanderwood', date='2026-12-17', name='肯特·范德伍德', nameOrig='Kent Vanderwood', country='美国', age=73,
   fields=['军政'], identity='美国政治人物、密歇根州怀俄明市前市长', identityCN='美国政治人物、怀俄明市前市长',
   identityEn='American politician and former mayor of Wyoming, Michigan',
   summary='American politician who served as mayor of Wyoming, Michigan, died at age 73.',
   summaryCN='美国政治人物、密歇根州怀俄明市前市长肯特·范德伍德于 2026 年 12 月 17 日逝世，享年 73 岁。',
   bio='肯特·范德伍德（Kent Vanderwood，1953 年—2026 年 12 月 17 日），美国政治人物，曾任密歇根州怀俄明市市长。\n\n他在西密歇根度过一生，获大峡谷州立大学与西密歇根大学教育学位。2006 至 2022 年间四度当选怀俄明市议会议员，后出任市长。他曾任密歇根州共和党代表，2020 年参与总统选举相关争议活动，2023 年因涉“假选举人”事件被起诉，他当时表示不会辞职。据 dead-people.com，他于 12 月 17 日去世，死因未公开。',
   bioEn='Kent Vanderwood (1953 – December 17, 2026) was an American politician who served as mayor of Wyoming, Michigan. He earned education degrees from Grand Valley State University and Western Michigan University, served four terms on the city council from 2006 to 2022, and later became mayor. His cause of death was not publicly confirmed.',
   facts=['职业：政治人物', '职务：怀俄明市议会议员（2006—2022）', '职务：怀俄明市市长', '享年：73 岁'],
   factsEn=['American politician', 'Wyoming city council member 2006–2022', 'Mayor of Wyoming, Michigan', 'Died at age 73'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/kent-vanderwood', level='资料汇编·媒体节选'),

 # ==================== 12-16 国际人物（上一轮遗漏，本轮补齐） ====================
 dict(id='20261216-anaclet-wamba', date='2026-12-16', name='阿内克莱·万巴', nameOrig='Anaclet Wamba', country='法国', age=66,
   fields=['体育'], identity='刚果裔法国拳击手、前 WBC 次重量级世界冠军', identityCN='法国拳击手、前世界冠军',
   identityEn='Congolese-French boxer and former WBC cruiserweight world champion',
   summary='Congolese-French boxer who held the WBC cruiserweight world title from 1991 to 1994, died at age 66.',
   summaryCN='刚果裔法国拳击手、前 WBC 次重量级世界冠军阿内克莱·万巴于 2026 年 12 月 16 日逝世，享年 66 岁。',
   bio='阿内克莱·万巴（Anaclet Wamba，1960 年 1 月 6 日—2026 年 12 月 16 日），出生于刚果利兰加，刚果裔法国职业拳击手。\n\n他曾代表刚果（布）参加 1980 年莫斯科奥运会轻重量级比赛，1982 年转入职业。1990 年首次挑战 WBC 次重量级冠军未果，1991 年重赛中以技术击倒夺冠，开启 1991 至 1994 年的冠军生涯，成功卫冕七次后被剥夺头衔并退役。他是刚果首位世界拳击冠军。死因未公开。',
   bioEn='Anaclet Wamba (January 6, 1960 – December 16, 2026) was a Congolese-French professional boxer born in Liranga. He represented the People’s Republic of the Congo at the 1980 Moscow Olympics, turned professional in 1982, and won the WBC cruiserweight title by TKO in 1991, holding it until 1994 with seven successful defences. He was Congo’s first world boxing champion. His cause of death was not publicly confirmed.',
   facts=['职业：职业拳击手', '荣誉：WBC 次重量级世界冠军（1991—1994）', '身份：刚果首位世界拳击冠军', '享年：66 岁'],
   factsEn=['Congolese-French boxer', 'WBC cruiserweight champion 1991–1994', 'Congo’s first world boxing champion', 'Died at age 66'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/anaclet-wamba', level='资料汇编·媒体节选'),

 dict(id='20261216-michael-durrell', date='2026-12-16', name='迈克尔·达勒尔', nameOrig='Michael Durrell', country='美国', age=87,
   fields=['影视'], identity='美国演员', identityCN='美国演员',
   identityEn='American actor known for Beverly Hills, 90210 and Matlock',
   summary='American actor known for Beverly Hills, 90210, Santa Barbara and Matlock, died of pneumonia at age 87.',
   summaryCN='美国演员迈克尔·达勒尔因出演《飞越比佛利》《圣塔芭芭拉》《律师本色》等剧知名，因肺炎于 2026 年 12 月 16 日逝世，享年 87 岁。',
   bio='迈克尔·达勒尔（Michael Durrell，原名 Sylvester Salvatore Ciraulo，1939 年 10 月 6 日—2026 年 12 月 16 日），出生于布鲁克林，美国演员。\n\n他以日间肥皂剧《The Guiding Light》中的律师彼得·韦克斯勒开启荧屏生涯，1969 年登上百老汇舞台。代表作包括《Shannon》《Alice》《V》系列、《Matlock》（地区检察官劳埃德·伯吉斯）与《飞越比佛利》（唐娜·马丁的父亲约翰·马丁医生），并出演《圣塔芭芭拉》。据 dead-people.com，他在西奈-西达医疗中心因肺炎去世。',
   bioEn='Michael Durrell (born Sylvester Salvatore Ciraulo, October 6, 1939 – December 16, 2026) was an American actor born in Brooklyn. He began on the soap opera The Guiding Light and appeared on Broadway in 1969. His credits include Matlock, Santa Barbara, the V miniseries and Beverly Hills, 90210 as Dr. John Martin. He died of pneumonia at Cedars-Sinai Medical Center at age 87.',
   facts=['职业：演员', '代表作：《飞越比佛利》《Matlock》《V》', '出生地：布鲁克林', '死因：肺炎'],
   factsEn=['American actor', 'Known for Beverly Hills, 90210 and Matlock', 'Born in Brooklyn', 'Died of pneumonia'],
   source='dead-people.com（2026-12-16）', causeOfDeath='肺炎', causeCategory='疾病', wikipedia='https://www.dead-people.com/michael-durrell', level='资料汇编·媒体节选'),

 dict(id='20261216-judite-sousa', date='2026-12-16', name='茹迪特·索萨', nameOrig='Judite Sousa', country='葡萄牙', age=66,
   fields=['传媒'], identity='葡萄牙记者、作家、主持人', identityCN='葡萄牙记者、作家',
   identityEn='Portuguese journalist, writer and television presenter',
   summary='Portuguese journalist and writer who held senior roles at RTP and TVI, died at age 66.',
   summaryCN='葡萄牙记者、作家茹迪特·索萨曾长期任职公共服务电视台 RTP 与 TVI，于 2026 年 12 月 16 日在里斯本逝世，享年 66 岁。',
   bio='茹迪特·索萨（Judite Fernanda Jesus da Rocha Sousa，1960 年 12 月 2 日—2026 年 12 月 16 日），出生于波尔图马萨雷洛斯，葡萄牙记者、作家与历史学者。\n\n她 1987 年毕业于波尔图大学文学院历史专业，18 岁进入葡萄牙公共广播机构 RTP 任记者，1981 年赴澳门广播电台工作，后在 TVI 任新闻部副主任至 2019 年。2026 年 1 月她宣布交还记者证、结束新闻生涯。她著有《Pedaços de Vida》《Morte no Sena》等书，获葡萄牙功绩勋章司令勋衔。死因未公开。',
   bioEn='Judite Fernanda Jesus da Rocha Sousa (December 2, 1960 – December 16, 2026) was a Portuguese journalist, writer and historian born in Porto. She began at RTP at 18, worked at Rádio Macau from 1981, and later served as deputy director of information at TVI until 2019. She announced her retirement from journalism in January 2026 and authored several books. She died in Lisbon; her cause of death was not publicly confirmed.',
   facts=['职业：记者、作家、主持人', '任职：RTP、TVI 新闻部副主任', '荣誉：葡萄牙功绩勋章司令', '享年：66 岁'],
   factsEn=['Portuguese journalist and writer', 'Senior roles at RTP and TVI', 'Commander of the Order of Merit', 'Died at age 66'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/judite-sousa', level='资料汇编·媒体节选'),

 dict(id='20261216-kulkov-aleksandr', date='2026-12-16', name='亚历山大·库利科夫', nameOrig='Aleksandr Kulkov', country='俄罗斯', age=83,
   fields=['体育'], identity='苏联篮球运动员、俄罗斯功勋教练', identityCN='苏联篮球运动员、教练',
   identityEn='Soviet basketball player and Russian merited coach',
   summary='Soviet professional basketball player and coach, died in Moscow at age 83.',
   summaryCN='苏联职业篮球运动员、俄罗斯功勋教练亚历山大·库利科夫在莫斯科逝世，享年 83 岁。',
   bio='亚历山大·谢尔盖耶维奇·库利科夫（Aleksandr Sergeyevich Kulkov，1943 年 7 月 13 日—2026 年 12 月 16 日），出生于莫斯科，苏联职业篮球运动员、教练，司职后卫。\n\n他 1963 年获苏联运动健将称号，1969 年获苏联荣誉运动健将称号。1961 年加入莫斯科 Burevestnik，1963 至 1973 年效力中央陆军体育俱乐部（CSKA），1974 年转投里加 SKA。退役后从事教练工作，获俄罗斯功勋教练称号。据 dead-people.com，他在莫斯科去世，死因未公开。',
   bioEn='Aleksandr Sergeyevich Kulkov (July 13, 1943 – December 16, 2026) was a Soviet professional basketball player and coach born in Moscow. A guard, he was named Honoured Master of Sports of the USSR in 1969, played for CSKA Moscow from 1963 to 1973 and later for SKA Riga, and became a Merited Coach of Russia. He died in Moscow; his cause of death was not publicly confirmed.',
   facts=['职业：篮球运动员、教练', '位置：后卫', '俱乐部：中央陆军（CSKA，1963—1973）', '享年：83 岁'],
   factsEn=['Soviet basketball player and coach', 'Guard', 'Played for CSKA Moscow', 'Died at age 83'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/kulkov-aleksandr-sergeevich', level='资料汇编·媒体节选'),

 dict(id='20261216-sergio-apostol', date='2026-12-16', name='塞尔吉奥·阿波斯托尔', nameOrig='Sergio Apostol', country='菲律宾', age=91,
   fields=['军政'], identity='菲律宾律师、政治人物、前总统首席法律顾问', identityCN='菲律宾政治人物、律师',
   identityEn='Filipino politician and lawyer, former chief presidential legal counsel',
   summary='Filipino politician and lawyer who represented Leyte and served as chief presidential legal counsel, died at age 91.',
   summaryCN='菲律宾律师、政治人物塞尔吉奥·阿波斯托尔曾任众议员与总统首席法律顾问，于 2026 年 12 月 16 日逝世，享年 91 岁。',
   bio='塞尔吉奥·安东尼奥·菲格罗阿·阿波斯托尔（Sergio Antonio Figueroa Apostol，1935 年 1 月 17 日—2026 年 12 月 16 日），出生于萨马省卡巴尔洛甘，菲律宾律师与政治人物。\n\n他就读于马尼拉雅典耀大学法学院，1958 年通过司法考试并名列第七。其公职生涯涵盖奎松市检察官、地区审判法院法官、内阁部长、菲律宾国家石油公司董事长兼首席执行官，1992 至 2001 年及 2010 至 2016 年代表莱特省第二选区出任众议员，2008 年任阿罗约总统首席法律顾问。死因未公开。',
   bioEn='Sergio Antonio Figueroa Apostol (January 17, 1935 – December 16, 2026) was a Filipino lawyer and politician born in Catbalogan, Samar. He passed the bar in 1958, served as a judge and cabinet secretary, represented Leyte’s 2nd District in Congress (1992–2001, 2010–2016), and was chief presidential legal counsel in 2008. His cause of death was not publicly confirmed.',
   facts=['职业：律师、政治人物', '职务：菲律宾众议员（莱特省第二选区）', '职务：总统首席法律顾问（2008）', '享年：91 岁'],
   factsEn=['Filipino lawyer and politician', 'Member of Congress for Leyte', 'Chief presidential legal counsel in 2008', 'Died at age 91'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/sergio-apostol', level='资料汇编·媒体节选'),

 dict(id='20261216-jimmy-kelly', date='2026-12-16', name='吉米·凯利', nameOrig='Jimmy Kelly', country='英国', age=72,
   fields=['体育'], identity='北爱尔兰足球运动员、左边锋', identityCN='北爱尔兰足球运动员',
   identityEn='Northern Irish professional footballer, left winger',
   summary='Northern Irish footballer who played for Wolverhampton Wanderers and the Portland Timbers, died at age 72.',
   summaryCN='北爱尔兰足球运动员吉米·凯利曾效力狼队与波特兰伐木者队，于 2026 年 12 月 16 日逝世，享年 72 岁。',
   bio='吉米·凯利（Jimmy Kelly，1954 年 2 月 6 日—2026 年 12 月 16 日），出生于奥尔德格罗夫，北爱尔兰职业足球运动员，司职左边锋。\n\n他在英格兰足球联赛效力于伍尔弗汉普顿流浪者（狼队）、雷克瑟姆与沃尔索尔，并两度赴北美足球联赛（NASL）加盟波特兰伐木者队，是该队初创时期成员。据 dead-people.com，他于 12 月 16 日去世，享年 72 岁，死因未公开。',
   bioEn='Jimmy Kelly (February 6, 1954 – December 16, 2026) was a Northern Irish professional footballer born in Aldergrove who played as a left winger. He played in the English Football League for Wolverhampton Wanderers, Wrexham and Walsall, and had two spells with the Portland Timbers in the NASL. His cause of death was not publicly confirmed.',
   facts=['职业：足球运动员', '位置：左边锋', '俱乐部：狼队、雷克瑟姆、沃尔索尔、波特兰伐木者', '享年：72 岁'],
   factsEn=['Northern Irish footballer', 'Left winger', 'Played for Wolves and Portland Timbers', 'Died at age 72'],
   source='dead-people.com（2026-12-16）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/jimmy-kelly-footballer-born-1954', level='资料汇编·媒体节选'),

 # ==================== 12-15 国际人物（上一轮遗漏） ====================
 dict(id='20261215-rod-mackenzie', date='2026-12-15', name='罗德·麦肯齐', nameOrig='Rod Mackenzie', country='澳大利亚', age=93,
   fields=['军政'], identity='澳大利亚政治人物、维多利亚州立法会前议员', identityCN='澳大利亚政治人物、州立法会前议员',
   identityEn='Australian politician and former member of the Victorian Legislative Council',
   summary='Australian politician who served in the Victorian Legislative Council and as council president, died at age 93.',
   summaryCN='澳大利亚政治人物、维多利亚州立法会前议员罗德·麦肯齐于 2026 年 12 月 15 日逝世，享年 93 岁。',
   bio='罗德里克·亚历山大·麦肯齐（Roderick Alexander Mackenzie，1933 年 10 月 17 日—2026 年 12 月 15 日），出生于墨尔本，澳大利亚政治人物，获澳大利亚勋章勋章（OAM）。\n\n他早年当过水管工、 plumbing 检验员与建筑 plumbing 设计师。1971 年因反对越战征兵加入工党，1979 年当选吉朗省议席并任职至 1992 年，曾在凯恩政府任部长，1985 至 1988 年任立法会主席，1987 年退出工党后以独立议员身份继续履职。据 dead-people.com，他于 12 月 15 日去世，死因未公开。',
   bioEn='Roderick Alexander Mackenzie (October 17, 1933 – December 15, 2026) was an Australian politician born in Melbourne and awarded the Medal of the Order of Australia. A former plumber, he joined the Labor Party in 1971 in opposition to Vietnam War conscription, won the Geelong Province seat in 1979 and served until 1992, including as minister in the Cain government and council president from 1985 to 1988. His cause of death was not publicly confirmed.',
   facts=['职业：政治人物', '职务：维多利亚州立法会议员（1979—1992）', '职务：立法会主席（1985—1988）', '享年：93 岁'],
   factsEn=['Australian politician', 'Member of the Victorian Legislative Council 1979–1992', 'Council president 1985–1988', 'Died at age 93'],
   source='dead-people.com（2026-12-15）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/rod-mackenzie', level='资料汇编·媒体节选'),

 # ==================== 国内近日讣告 5 位 ====================
 dict(id='20261217-jin-guofan', date='2026-12-17', name='金国藩', nameOrig='Jin Guofan', country='中国', age=97,
   fields=['科技','学术'], identity='中国光学工程学家、教育家、中国工程院首批院士', identityCN='中国光学工程学家、中国工程院首批院士',
   identityEn='Chinese optical engineer, educator and founding academician of the Chinese Academy of Engineering',
   summary='Chinese optical engineer and founding academician of the Chinese Academy of Engineering, a pioneer of binary optics, died at age 97.',
   summaryCN='中国工程院首批院士、光学工程专家、清华大学教授金国藩因病于 2026 年 12 月 17 日在北京逝世，享年 97 岁。',
   bio='金国藩（1929 年 1 月 7 日—2026 年 12 月 17 日），出生于辽宁沈阳，籍贯浙江绍兴，中国共产党党员，中国工程院首批院士，著名光学工程专家、教育家，我国光学仪器、光学信息处理与二元光学领域主要奠基人之一，清华大学精密仪器系教授。\n\n1946 至 1950 年就读于北京大学工学院机械系，1952 年进入清华大学工作，1983 年晋升教授，1994 年当选中国工程院首批院士。1965 年起历任光学仪器教研组主任、精密仪器与机械学系主任、机械工程学院院长，并任国家自然科学基金委员会副主任。20 世纪 60 年代主持研制我国第一台三坐标光栅测量机，获 1978 年全国科学大会奖；70 至 80 年代率先开展计算全息与光学信息处理研究；90 年代开创国内二元光学研究。2002、2005 年两度当选国际光学委员会副主席，是美国光学学会会士、国际光学工程学会会士。据清华大学讣告，他因病医治无效于 12 月 17 日 19 时 10 分在北京逝世。',
   bioEn='Jin Guofan (January 7, 1929 – December 17, 2026) was a Chinese optical engineer, educator and a founding academician of the Chinese Academy of Engineering, born in Shenyang. A professor at Tsinghua University, he was a pioneer of optical instruments, optical information processing and binary optics in China. He developed China’s first three-coordinate grating measuring machine, led research in computational holography and founded binary optics research in China. He served as vice-president of the International Commission for Optics. He died in Beijing after an illness at age 97.',
   facts=['职业：光学工程学家、教育家', '职务：清华大学精密仪器系教授', '荣誉：中国工程院首批院士', '死因：因病'],
   factsEn=['Chinese optical engineer and educator', 'Professor at Tsinghua University', 'Founding academician of the Chinese Academy of Engineering', 'Died after an illness'],
   source='清华大学讣告 / 澎湃新闻（2026-12-17）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://news.qq.com/rain/a/20261218A0CHJN00', level='媒体讣告'),

 dict(id='20261217-xi-bing', date='2026-12-17', name='西冰', nameOrig='Xi Bing', country='中国', age=72,
   fields=['影视','传媒','学术'], identity='中国影视制片人、教授、杰格科技原行政总裁', identityCN='中国影视制片人、教授',
   identityEn='Chinese television producer, professor and former CEO of Jiege Technology',
   summary='Chinese television producer and professor, former CEO of Jiege Technology, died at age 72.',
   summaryCN='我国影视制片界资深专家、广东南方电影工程技术研究院战略委员会主任委员西冰因病于 2026 年 12 月 17 日在北京逝世，享年 72 岁。',
   bio='西冰（?—2026 年 12 月 17 日），1982 年 6 月毕业于北京广播学院电视系，我国影视制片界与影视制片学术教育领域深具影响力的资深专家，生前任杰格（北京）科技有限公司行政总裁、广东南方电影工程技术研究院战略委员会主任委员。\n\n他 1982 年进入中央电视台，历任摄像、副导演、制片主任、制片人、总制片人、监制，1988 年赴联邦德国学习现代影视制片管理，曾任央视电视剧制作中心国际合作部主任、阳光卫视台长。他是《寻找回来的世界》《大地之子》《北京人在纽约》等作品的制片人，并任《本草中国》艺术顾问。他受聘为北京电影学院、中国传媒大学、河北传媒学院教授，晚年撰写《AI 制片管理学》等专著。据其所在单位讣告，他因病经抢救无效于 12 月 17 日在北京逝世。',
   bioEn='Xi Bing (died December 17, 2026) was a Chinese television producer and professor, a leading authority in Chinese film and television production, and former CEO of Jiege (Beijing) Technology. A 1982 graduate of the Beijing Broadcasting Institute, he joined China Central Television and served as producer and supervisor on notable works including The Search for the Lost World and Beijingers in New York. He taught at several universities and authored works on AI-assisted production. He died in Beijing after an illness at age 72.',
   facts=['职业：影视制片人、教授', '职务：杰格科技原行政总裁', '代表作：《北京人在纽约》《寻找回来的世界》', '死因：因病'],
   factsEn=['Chinese television producer and professor', 'Former CEO of Jiege Technology', 'Producer of Beijingers in New York', 'Died after an illness'],
   source='广东南方电影工程技术研究院讣告 / 百度百科（2026-12-17）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://baike.baidu.com/item/%E8%A5%BF%E5%86%B0/3135186', level='媒体讣告'),

 dict(id='20261217-wei-dong', date='2026-12-17', name='魏东', nameOrig='Wei Dong', country='中国', age=58,
   fields=['影视'], identity='中国导演、原福建人民艺术剧院演员', identityCN='中国导演、演员',
   identityEn='Chinese director and former actor at Fujian People’s Art Theatre',
   summary='Chinese director and former actor at Fujian People’s Art Theatre, died at age 58.',
   summaryCN='中国广电联合会电视剧导演专业委员会会员、原福建人民艺术剧院演员魏东于 2026 年 12 月 17 日逝世，享年 58 岁。',
   bio='魏东（1968 年—2026 年 12 月 17 日），中国导演、演员，1989 年毕业于福建艺校表演专业，同年进入福建人民艺术剧院工作，为三级演员。\n\n他曾在电影《榕树下的春天》《台湾往事》、电视剧《羊城风暴》《八路军》等作品中饰演重要角色。2008 年转入导演创作领域，加入张黎导演团队，在《人间正道是沧桑》《辛亥革命》《四十九日·祭》《少帅》《圣天门口》等作品中担任副导演、执行导演及 B 组导演。据中国广电联合会电视剧导演专业委员会讣告，他于 12 月 17 日逝世。',
   bioEn='Wei Dong (1968 – December 17, 2026) was a Chinese director and actor. A 1989 graduate of the Fujian Art School, he joined the Fujian People’s Art Theatre and appeared in films including The Spring Under the Banyan and Taiwan Memories. In 2008 he moved into directing, joining Zhang Li’s team as assistant and second-unit director on works such as The Road of Life, Xinhai Revolution and The Forty-Nine Days. He died on December 17, 2026, at age 58.',
   facts=['职业：导演、演员', '原任职：福建人民艺术剧院演员', '导演作品：《人间正道是沧桑》《少帅》等', '享年：58 岁'],
   factsEn=['Chinese director and actor', 'Former actor at Fujian People’s Art Theatre', 'Worked on The Road of Life and The Young Marshal', 'Died at age 58'],
   source='中国广电联合会电视剧导演专业委员会讣告（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://mp.weixin.qq.com/s?__biz=MzI3MTgwMjkzOQ==&mid=2247501656&idx=2&sn=b6fbd5c8ce76df623c6e4593b7828456', level='媒体讣告'),

 dict(id='20261216-liu-dongsheng', date='2026-12-16', name='刘冬生', nameOrig='Liu Dongsheng', country='中国', age=96,
   fields=['文艺'], identity='中国书法家、秦腔字幕艺术奠基人', identityCN='中国书法家、秦腔字幕艺术奠基人',
   identityEn='Chinese calligrapher and pioneer of Qinqiang opera subtitle art',
   summary='Chinese calligrapher and founding figure of Qinqiang opera subtitle art at Xi’an Yisu Society, died at age 96.',
   summaryCN='秦腔字幕艺术奠基人、著名书法家、西安易俗社守艺人刘冬生于 2026 年 12 月 16 日在西安逝世，享年 96 岁。',
   bio='刘冬生（1931 年—2026 年 12 月 16 日），出生于陕西西安，中国共产党党员，秦腔字幕艺术奠基人、著名书法家、西安易俗社守艺人。\n\n其父为易俗社老茶房，他自少年便与秦腔结缘，新中国成立后正式入职易俗社，历任通讯员、字幕员，在幕后躬耕七十余载。1957 年为长春电影制片厂秦腔电影《火焰驹》完成首部秦腔电影字幕创制，此后为《三滴血》《游西湖》《赵氏孤儿》《西安事变》等数百部剧目手书字幕，1979 年手书玻璃字幕《西安事变》成为秦腔舞美史经典。他楷书端凝、行书流畅，精通蜡板刻印，被誉为易俗社“活化石”“活字典”。据西安易俗社讣告，他于 12 月 16 日在西安逝世。',
   bioEn='Liu Dongsheng (1931 – December 16, 2026) was a Chinese calligrapher and the founding figure of Qinqiang opera subtitle art, born in Xi’an. He joined the century-old Xi’an Yisu Society, where he hand-wrote subtitles for hundreds of Qinqiang productions over seven decades, beginning with the 1957 film Flame Colt. He was celebrated for his calligraphy and wax-stencil printing, and was regarded as the living archive of the Yisu Society. He died in Xi’an at age 96.',
   facts=['职业：书法家、秦腔字幕艺术家', '荣誉：秦腔字幕艺术奠基人', '代表：手书《火焰驹》《西安事变》字幕', '享年：96 岁'],
   factsEn=['Chinese calligrapher and subtitle artist', 'Pioneer of Qinqiang opera subtitle art', 'Hand-wrote subtitles for hundreds of productions', 'Died at age 96'],
   source='西安易俗社讣告 / 西安新闻网（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.xiancn.com/content/2026-12/17/content_7586412.htm', level='媒体讣告'),

 dict(id='20261216-zhou-dean', date='2026-12-16', name='周德安', nameOrig='Zhou De’an', country='中国', age=88,
   fields=['医学','医药'], identity='中国中医针灸学家、首都国医名师', identityCN='中国中医针灸学家、首都国医名师',
   identityEn='Chinese acupuncturist and distinguished master of traditional Chinese medicine',
   summary='Chinese acupuncture master and former director of the acupuncture centre at Beijing Hospital of Traditional Chinese Medicine, died at age 88.',
   summaryCN='著名中医针灸学家、首都国医名师周德安因病于 2026 年 12 月 16 日在北京逝世，享年 88 岁。',
   bio='周德安（1938 年 11 月—2026 年 12 月 16 日），出生于天津蓟县，中国共产党党员，我国著名中医针灸学家、首都国医名师、全国老中医药专家学术经验继承工作指导老师，首都医科大学附属北京中医医院针灸中心原主任、主任医师、教授、博士生导师。\n\n1959 年考入北京中医学院（现北京中医药大学），1965 年毕业后进入北京中医医院针灸科工作。1969 至 1976 年赴广西桂林南溪山医院参加“抗美援越”医疗支援，1977 至 1979 年参加中国援几内亚医疗队。1984 年任针灸科主任，1999 年退休后仍坚持门诊、著述与带教。他创立“针灸六治”学术思想，曾任中国针灸学会常务理事、北京针灸学会会长，主持建设国家中医药管理局周德安名医传承工作室，曾作为中医会诊专家参与救治凤凰卫视主播刘海若与缉毒英雄罗金勇。据医院讣告，他因病医治无效于 12 月 16 日 19 时 08 分在北京逝世。',
   bioEn='Zhou De’an (November 1938 – December 16, 2026) was a renowned Chinese acupuncturist and a distinguished master of traditional Chinese medicine, born in Ji County, Tianjin. He graduated from Beijing College of Traditional Chinese Medicine in 1965 and worked at Beijing Hospital of Traditional Chinese Medicine, serving as director of its acupuncture centre from 1984. He developed the “six treatments of acupuncture” school of thought, led a national inheritance studio, and contributed to the treatment of Phoenix TV anchor Liu Hailuo and anti-drug hero Luo Jinyong. He died in Beijing after an illness at age 88.',
   facts=['职业：中医针灸学家、教授', '职务：北京中医医院针灸中心原主任', '学术：创立“针灸六治”思想', '死因：因病'],
   factsEn=['Chinese acupuncture master', 'Former director of acupuncture centre at Beijing TCM Hospital', 'Founded the "six treatments of acupuncture" theory', 'Died after an illness'],
   source='首都医科大学附属北京中医医院讣告 / 北京日报（2026-12-17）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://www.sohu.com/a/1116405609_253235', level='媒体讣告'),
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
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-daily1219-' + ts))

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
        '// 2026 年逝世人物（12-18 增量更新；按日期降序）\n'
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
