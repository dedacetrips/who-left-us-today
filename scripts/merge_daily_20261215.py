#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-14 过世人物与近两日发布的中外讣告。

数据源：
1) dead-people.com 12-14 详情页 12 条；
2) 12-14/15 发布或报道的国内讣告 6 条：张静章、陈孝英、何刚、
   田本娜、王钧培（12-11 逝世）、周玉玲（11-30 逝世）。
已确认梁杰财、张铨、阮定东、陈钢、李·梅杰斯等本站已有，不重复补录。
敏感人物剔除：无。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ---------- 12-14 国际人物（dead-people.com） ----------
 dict(id='20261214-peter-chadwick', date='2026-12-14', name='彼得·查德威克', nameOrig='Peter Chadwick', country='英国', age=92,
   fields=['体育'], identity='英格兰一流板球运动员', identityCN='英格兰一流板球运动员',
   identityEn='English first-class cricketer who played for Yorkshire',
   summary='English first-class cricketer who represented Yorkshire, who died at age 92.',
   summaryCN='英格兰一流板球运动员彼得·查德威克曾代表约克郡出赛，于 2026 年 12 月 14 日在北约克郡比德尔逝世，享年 92 岁。',
   bio='约翰·彼得·格兰维尔·查德威克（John Peter Granville Chadwick，1934 年 11 月 8 日—2026 年 12 月 14 日），通称彼得·查德威克，出生于约克郡帕特利布里奇，英格兰一流板球运动员。\n\n他于 1960 至 1965 年间代表约克郡郡板球俱乐部出赛 6 场一流比赛，作为右手击球手共得 106 分，平均 17.66 分，最高得分 59 分（对阵米德尔塞克斯）。他亦以右臂中速投球，曾对阵德比郡取得 2 个 wicket。1958 至 1963 年间他效力约克郡第二 XI，1963 年也曾代表德比郡第二 XI 出赛。死因未公开。',
   bioEn='John Peter Granville Chadwick (November 8, 1934 – December 14, 2026), known as Peter Chadwick, was an English first-class cricketer born in Pateley Bridge, Yorkshire. He played six first-class matches for Yorkshire between 1960 and 1965, scoring 106 runs with a top score of 59. His cause of death was not publicly confirmed.',
   facts=['职业：一流板球运动员', '效力：约克郡郡板球俱乐部', '一流比赛：6 场', '享年：92 岁'],
   factsEn=['English first-class cricketer', 'Played for Yorkshire', 'Six first-class matches', 'Died at age 92'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/peter-chadwick-cricketer', level='资料汇编·媒体节选'),

 dict(id='20261214-nelko-kolarov', date='2026-12-14', name='内尔科·科拉罗夫', nameOrig='Nelko Kolarov', country='保加利亚', age=67,
   fields=['文艺'], identity='保加利亚作曲家、指挥家、钢琴家', identityCN='保加利亚作曲家、指挥家、钢琴家',
   identityEn='Bulgarian composer, conductor and pianist',
   summary='Bulgarian composer and musician who blended rock music with orchestral and operatic conducting, died at age 67.',
   summaryCN='保加利亚作曲家、音乐家内尔科·科拉罗夫于 2026 年 12 月 14 日逝世，享年 67 岁，曾将摇滚乐与管弦乐、歌剧指挥相结合。',
   bio='内尔科·科拉罗夫（Nelko Kolarov，1959 年 7 月 19 日—2026 年 12 月 14 日），出生于瓦尔纳，保加利亚作曲家、音乐家、指挥家和钢琴家。\n\n1981 至 1985 年，他在保加利亚摇滚乐队 Impuls 任职，积累了歌曲写作与编曲经验；同期在索非亚保加利亚国家音乐学院学习，1985 年以管弦乐指挥专业毕业，随后出任瓦尔纳爱乐乐团指挥。他还为瓦尔纳国家歌剧院指挥普契尼《贾尼·斯基基》、法雅《魔法师之恋》和《绿野仙踪》等演出。创作涵盖前卫摇滚、软摇滚、硬摇滚、古典与流行音乐，1981 年起活跃至 2026 年。死因未公开。',
   bioEn='Nelko Kolarov (July 19, 1959 – December 14, 2026) was a Bulgarian composer, conductor and pianist born in Varna. He played with the rock band Impuls from 1981 to 1985, graduated in orchestral conducting in 1985, and became conductor of the Varna Philharmonic Orchestra. His cause of death was not publicly confirmed.',
   facts=['职业：作曲家、指挥家、钢琴家', '出生地：瓦尔纳', '职务：瓦尔纳爱乐乐团指挥', '享年：67 岁'],
   factsEn=['Bulgarian composer and conductor', 'Born in Varna', 'Conductor of the Varna Philharmonic', 'Died at age 67'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/nelko-kolarov', level='资料汇编·媒体节选'),

 dict(id='20261214-juan-jose-leon-rubio', date='2026-12-14', name='胡安·何塞·莱昂·鲁比奥', nameOrig='Juan José León Rubio', country='墨西哥', age=72,
   fields=['军政'], identity='墨西哥政治家、律师，阿瓜斯卡连特斯州前州长', identityCN='墨西哥政治家、律师，阿瓜斯卡连特斯州前州长',
   identityEn='Mexican politician and lawyer, former governor of Aguascalientes',
   summary='Mexican politician and lawyer who served as interim governor of Aguascalientes, died at age 72.',
   summaryCN='墨西哥政治家、律师、阿瓜斯卡连特斯州前州长胡安·何塞·莱昂·鲁比奥于 2026 年 12 月 14 日逝世，享年 72 岁。',
   bio='胡安·何塞·莱昂·鲁比奥（Juan José León Rubio，1954 年 1 月 1 日—2026 年 12 月 14 日），出生于阿特马哈克·德·布里苏埃拉，墨西哥政治家、律师，阿瓜斯卡连特斯州前州长。\n\n他毕业于墨西哥国立自治大学法学专业，后在瓜达拉哈拉大学取得硕士学位，并在财政与公共信贷部任职 25 年。1998 至 2004 年任阿瓜斯卡连特斯州财政与行政厅长；2004 年 8 月 26 日州长冈萨雷斯离任加入福克斯内阁后，他被任命为阿瓜斯卡连特斯州代理州长。死因未公开。',
   bioEn='Juan José León Rubio (January 1, 1954 – December 14, 2026) was a Mexican politician and lawyer who served as interim governor of Aguascalientes. He studied law at the National Autonomous University of Mexico and worked 25 years at the Secretariat of Finance and Public Credit. His cause of death was not publicly confirmed.',
   facts=['职业：政治家、律师', '职务：阿瓜斯卡连特斯州代理州长', '任职机构：财政与公共信贷部', '享年：72 岁'],
   factsEn=['Mexican politician and lawyer', 'Interim governor of Aguascalientes', '25 years at the Finance Ministry', 'Died at age 72'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/juan-jose-leon-rubio', level='资料汇编·媒体节选'),

 dict(id='20261214-raoni-metuktire', date='2026-12-14', name='拉奥尼·梅图克蒂雷', nameOrig='Raoni Metuktire', country='巴西', age=94,
   fields=['其他'], identity='巴西原住民领袖、卡雅波酋长、环保主义者', identityCN='巴西原住民领袖、卡雅波酋长、环保主义者',
   identityEn='Brazilian indigenous leader, Kayapo chief and environmentalist',
   summary='Brazilian indigenous leader and Kayapo chief known for resisting Amazon deforestation, died at age 94.',
   summaryCN='巴西原住民领袖、卡雅波酋长拉奥尼·梅图克蒂雷因抵抗亚马逊雨林工业化与砍伐闻名，于 2026 年 12 月 14 日逝世，享年 94 岁。',
   bio='拉奥尼·梅图克蒂雷（Raoni Metuktire，1932 年—2026 年 12 月 14 日），又名罗普尼（Ropni）、酋长拉奥尼，出生于马托格罗索州卡雅波村落（今卡波特），巴西原住民领袖、卡雅波酋长和环保主义者。\n\n他领导的卡雅波人传统领地横跨马托格罗索和帕拉州，位于亚马逊河以南、欣古河及其支流沿岸。他毕生抵抗亚马逊雨林的工业化与森林砍伐，曾获巴西文化功绩勋章、巴黎荣誉市民、法国荣誉军团骑士称号及凡尔赛-圣康坦大学荣誉博士。死因未公开。',
   bioEn='Raoni Metuktire (1932 – December 14, 2026), also known as Ropni or Chief Raoni, was a Brazilian indigenous leader, Kayapo chief and environmentalist. He led the Kayapo people in resisting industrialization and deforestation of the Amazon. His honours included the Order of Cultural Merit of Brazil and the Legion of Honour. His cause of death was not publicly confirmed.',
   facts=['职业：原住民领袖、环保主义者', '身份：卡雅波酋长', '荣誉：巴西文化功绩勋章、法国荣誉军团骑士', '享年：94 岁'],
   factsEn=['Brazilian indigenous leader and environmentalist', 'Kayapo chief', 'Resisted Amazon deforestation', 'Died at age 94'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/raoni-metuktire', level='资料汇编·媒体节选'),

 dict(id='20261214-jose-e-serrano', date='2026-12-14', name='何塞·E·塞拉诺', nameOrig='José E. Serrano', country='美国', age=83,
   fields=['军政'], identity='美国政治家，纽约州前联邦众议员', identityCN='美国政治家，纽约州前联邦众议员',
   identityEn='American politician who represented New York in the U.S. House of Representatives',
   summary='American politician who represented New York in the U.S. House from 1990 to 2021, died at age 83.',
   summaryCN='美国政治家何塞·E·塞拉诺于 1990 至 2021 年代表纽约州出任联邦众议员，于 2026 年 12 月 14 日逝世，享年 83 岁。',
   bio='何塞·恩里克·塞拉诺（José Enrique Serrano，1943 年 10 月 24 日—2026 年 12 月 14 日），出生于波多黎各马亚圭斯，美国政治家。他幼年随家人迁居纽约布朗克斯，曾就读莱曼学院，1964 至 1966 年在美军医疗队服役，后在制造者汉诺威银行工作。\n\n1969 至 1974 年，他任纽约市第七学区教育委员会成员，并任南布朗克斯社区公司主席、1976 年民主党全国大会代表。作为民主党人，他自 1990 年起代表纽约州选区进入美国众议院，直至 2021 年。死因未公开。',
   bioEn='José Enrique Serrano (October 24, 1943 – December 14, 2026) was an American politician who represented New York in the U.S. House of Representatives from 1990 to 2021. Born in Mayagüez, Puerto Rico, he moved to the Bronx as a child, served in the Army Medical Corps, and was a Democrat. His cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：美国联邦众议员（纽约州）', '任期：1990—2021', '享年：83 岁'],
   factsEn=['American politician', 'U.S. Representative from New York', 'Served 1990 to 2021', 'Died at age 83'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/jose-e-serrano', level='资料汇编·媒体节选'),

 dict(id='20261214-lirit-balaban', date='2026-12-14', name='利里特·巴拉班', nameOrig='Lirit Balaban', country='以色列', age=55,
   fields=['影视'], identity='以色列演员、喜剧演员', identityCN='以色列演员、喜剧演员',
   identityEn='Israeli actress and comedian known for The Arbitrator',
   summary='Israeli actress and comedian known for The Arbitrator, who died of cancer at age 55.',
   summaryCN='以色列演员、喜剧演员利里特·巴拉班因出演《仲裁者》知名，于 2026 年 12 月 14 日因癌症去世，享年 55 岁。',
   bio='利里特·巴拉班（Lirit Balaban，1971 年—2026 年 12 月 14 日），以色列演员、喜剧演员，以出演《仲裁者》（The Arbitrator）知名。\n\n她活跃于电视、电影和戏剧，参演数十部作品，并因在卡恩教育频道剧集《Kramel》中饰演布鲁姆夫人获以色列电视学院奖。她曾在以色列国防军纳哈尔艺术团体服役，后进入耶路撒冷尼桑·纳蒂夫表演工作室学习，24 岁毕业，先后在阿卡剧院、特拉维夫 Tzavta 的 Hit and Run 剧院演出，参演《Girls》《Mekushekes》等剧目，1994 年出演短片《In Good Hands》。据公开资料，她因癌症去世。',
   bioEn='Lirit Balaban (1971 – December 14, 2026) was an Israeli actress and comedian known for The Arbitrator. She worked in television, film and theatre, won an Israeli Television Academy Award for Kramel, and died of cancer at age 55.',
   facts=['职业：演员、喜剧演员', '代表作：《仲裁者》', '荣誉：以色列电视学院奖', '死因：癌症'],
   factsEn=['Israeli actress and comedian', 'Known for The Arbitrator', 'Israeli Television Academy Award winner', 'Died of cancer'],
   source='dead-people.com（2026-12-14）', causeOfDeath='癌症', causeCategory='疾病', wikipedia='https://www.dead-people.com/lyryt-blbn', level='资料汇编·媒体节选'),

 dict(id='20261214-elisabeta-bostan', date='2026-12-14', name='伊利莎贝塔·博斯坦', nameOrig='Elisabeta Bostan', country='罗马尼亚', age=95,
   fields=['影视'], identity='罗马尼亚电影导演、编剧', identityCN='罗马尼亚电影导演、编剧',
   identityEn='Romanian film director, screenwriter and university teacher',
   summary='Romanian film director and screenwriter with 25 films to her credit, died at age 95.',
   summaryCN='罗马尼亚电影导演、编剧伊利莎贝塔·博斯坦于 2026 年 12 月 14 日逝世，享年 95 岁，一生执导 25 部影片。',
   bio='伊利莎贝塔·博斯坦（Elisabeta Bostan，1931 年 3 月 1 日—2026 年 12 月 14 日），出生于罗马尼亚巴克乌县布胡希，罗马尼亚电影导演、编剧和大学教师。\n\n她就学于布加勒斯特 I. L. 卡拉贾列戏剧与电影学院，1954 年毕业。1958 年以两部短片《Trei jocuri românești》《Cloșca cu puii de aur》开始导演生涯，执导生涯跨越 1956 至 1991 年，共拍摄 25 部影片，代表作包括《Kingdom in the Clouds》《Veronica》《Ma-ma》，作品曾在莫斯科、德黑兰、戛纳、威尼斯、希洪等电影节获奖。死因未公开。',
   bioEn='Elisabeta Bostan (March 1, 1931 – December 14, 2026) was a Romanian film director, screenwriter and university teacher. She graduated from the I. L. Caragiale Institute of Theatre and Film in 1954 and directed 25 films between 1956 and 1991, including Veronica and Ma-ma. Her cause of death was not publicly confirmed.',
   facts=['职业：电影导演、编剧', '作品：25 部影片', '代表作：《Veronica》《Ma-ma》', '享年：95 岁'],
   factsEn=['Romanian film director and screenwriter', 'Directed 25 films', 'Known for Veronica and Ma-ma', 'Died at age 95'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/elisabeta-bostan', level='资料汇编·媒体节选'),

 dict(id='20261214-willie-johnston', date='2026-12-14', name='威利·约翰斯顿', nameOrig='Willie Johnston', country='英国', age=79,
   fields=['体育'], identity='苏格兰职业足球运动员', identityCN='苏格兰职业足球运动员',
   identityEn='Scottish professional footballer who played for Rangers and Scotland',
   summary='Scottish footballer who won five trophies with Rangers and capped 22 times for Scotland, died at age 79.',
   summaryCN='苏格兰职业足球运动员威利·约翰斯顿曾随流浪者队夺得五项冠军，于 2026 年 12 月 14 日逝世，享年 79 岁。',
   bio='威廉·麦克卢尔·约翰斯顿（William McClure Johnston，1946 年 12 月 19 日—2026 年 12 月 14 日），通称威利·约翰斯顿，出生于格拉斯哥玛丽希尔，苏格兰职业足球运动员。\n\n他在卡伦登长大，离校后曾当矿工。20 年职业生涯中出场逾 600 场，以在流浪者队的岁月最为知名，随队夺得五项重要奖杯，包括 1972 年欧洲优胜者杯决赛梅开二度。他还效力过悉尼哈科阿、西布罗姆维奇、温哥华白帽（1979 年 Soccer Bowl 冠军）、伯明翰城、哈茨、南华和东法夫，代表苏格兰出场 22 次，包括 1978 年世界杯对阵秘鲁。死因未公开。',
   bioEn='Willie Johnston (December 19, 1946 – December 14, 2026) was a Scottish professional footballer. He played more than 600 games in a 20-year career, won five major trophies with Rangers including the 1972 European Cup Winners’ Cup, and earned 22 caps for Scotland. His cause of death was not publicly confirmed.',
   facts=['职业：足球运动员', '俱乐部：流浪者队等', '荣誉：1972 年欧洲优胜者杯冠军', '国家队：苏格兰 22 场'],
   factsEn=['Scottish footballer', 'Played for Rangers', '1972 European Cup Winners’ Cup winner', '22 caps for Scotland'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/willie-johnston', level='资料汇编·媒体节选'),

 dict(id='20261214-sergei-storchak', date='2026-12-14', name='谢尔盖·斯托恰克', nameOrig='Sergei Storchak', country='俄罗斯', age=72,
   fields=['军政'], identity='俄罗斯经济学家、政治家，前副财政部长', identityCN='俄罗斯经济学家、政治家，前副财政部长',
   identityEn='Russian economist and politician, former deputy finance minister',
   summary='Russian economist and politician who served as deputy finance minister, died at age 72.',
   summaryCN='俄罗斯经济学家、政治家、前副财政部长谢尔盖·斯托恰克于 2026 年 12 月 14 日逝世，享年 72 岁。',
   bio='谢尔盖·阿纳托利耶维奇·斯托恰克（Sergei Anatolyevich Storchak，1954 年 6 月 8 日—2026 年 12 月 14 日），出生于乌克兰苏维埃社会主义共和国奥列夫斯克，俄罗斯经济学家、政治家。\n\n他毕业于莫斯科国立国际关系学院和世界经济与国际关系研究所，曾任俄罗斯副财政部长、财政部国际金融关系、国债与金融资产司司长，并在对外经济银行（Vnesheconombank）和世界经济与国际关系研究所任职。曾获祖国功勋勋章二级、荣誉勋章等。死因未公开。',
   bioEn='Sergei Storchak (June 8, 1954 – December 14, 2026) was a Russian economist and politician who served as deputy finance minister and headed the Finance Ministry’s international financial relations department. He studied at MGIMO and the Institute of World Economy and International Relations. His cause of death was not publicly confirmed.',
   facts=['职业：经济学家、政治家', '职务：俄罗斯前副财政部长', '任职机构：对外经济银行', '享年：72 岁'],
   factsEn=['Russian economist and politician', 'Former deputy finance minister', 'Worked at Vnesheconombank', 'Died at age 72'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/sergei-storchak', level='资料汇编·媒体节选'),

 dict(id='20261214-paul-bracq', date='2026-12-14', name='保罗·布拉克', nameOrig='Paul Bracq', country='法国', age=93,
   fields=['其他'], identity='法国汽车设计师', identityCN='法国汽车设计师',
   identityEn='French automotive designer who worked for Mercedes-Benz, BMW, Citroën and Peugeot',
   summary='French automotive designer who worked for Mercedes-Benz, BMW, Citroën and Peugeot, died at age 93.',
   summaryCN='法国汽车设计师保罗·布拉克曾任职于奔驰、宝马、雪铁龙和标致，于 2026 年 12 月 14 日逝世，享年 93 岁。',
   bio='保罗·布拉克（Paul Bracq，1933 年 12 月 13 日—2026 年 12 月 14 日），出生于波尔多，法国汽车设计师。他毕业于布勒学院，1953 年进入菲利普·沙博诺的工作室担任助理，参与设计由雪铁龙制造的法国总统礼宾车和一款一次性 Pegaso 双门轿跑车。\n\n1957 年他加入戴姆勒-奔驰，领导辛德尔芬根设计工作室长达 10 年，设计了 W111、W112 浮尾轿车的双门与敞篷版本，以及 600、230SL Pagoda 敞篷车和 W108、W109 等车型。此后他还在宝马、雪铁龙和标致任职。死因未公开。',
   bioEn='Paul Bracq (December 13, 1933 – December 14, 2026) was a French automotive designer born in Bordeaux. He led Mercedes-Benz’s Sindelfingen design studio for ten years, creating the W111/W112 coupé and cabriolet variants, the 600, the 230SL Pagoda and the W108/W109, and later worked for BMW, Citroën and Peugeot. His cause of death was not publicly confirmed.',
   facts=['职业：汽车设计师', '任职：奔驰、宝马、雪铁龙、标致', '代表作：奔驰 230SL Pagoda、600', '享年：93 岁'],
   factsEn=['French automotive designer', 'Worked for Mercedes-Benz and BMW', 'Designed the 230SL Pagoda', 'Died at age 93'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/paul-bracq', level='资料汇编·媒体节选'),

 dict(id='20261214-abdullah-kigili', date='2026-12-14', name='阿卜杜拉·基吉利', nameOrig='Abdullah Kiğılı', country='土耳其', age=83,
   fields=['商业'], identity='土耳其商人、服装业与足球高管', identityCN='土耳其商人、服装业与足球高管',
   identityEn='Turkish businessman, clothing industry and football executive',
   summary='Turkish businessman who founded the Kiğılı clothing brand and served as Fenerbahçe vice-president, died at age 83.',
   summaryCN='土耳其商人、基吉利服装品牌创始人、费内巴切副主席阿卜杜拉·基吉利于 2026 年 12 月 14 日逝世，享年 83 岁。',
   bio='阿卜杜拉·基吉利（Abdullah Kiğılı，1943 年 1 月 1 日—2026 年 12 月 14 日），出生于马拉蒂亚，土耳其商人、服装业与足球高管。他毕业于伊斯坦布尔高中，家族来自宾格尔省的 Kiğı，姓氏即“来自 Kiğı 的人”之意。\n\n他于 1965 年创立以其姓氏命名的服装公司 Kiğılı，使其成为土耳其领先的服装品牌之一，并于 2017 年出版《Bir markayı yaratmak…》一书。足球方面，他 1997 年任土耳其足球协会主席，1998 至 2000 年任费内巴切俱乐部董事，2009 年起任副主席。死因未公开。',
   bioEn='Abdullah Kiğılı (January 1, 1943 – December 14, 2026) was a Turkish businessman and clothing-industry and football executive. He founded the Kiğılı clothing brand in 1965, served as president of the Turkish Football Federation in 1997 and as vice-president of Fenerbahçe from 2009. His cause of death was not publicly confirmed.',
   facts=['职业：商人、足球高管', '品牌：Kiğılı 服装（1965 创立）', '职务：费内巴切副主席、土耳其足协主席', '享年：83 岁'],
   factsEn=['Turkish businessman and football executive', 'Founded the Kiğılı clothing brand', 'Fenerbahçe vice-president', 'Died at age 83'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/abdullah-kigili', level='资料汇编·媒体节选'),

 dict(id='20261214-bob-lessard', date='2026-12-14', name='鲍勃·莱萨德', nameOrig='Bob Lessard', country='美国', age=95,
   fields=['军政'], identity='美国政治家、游船运营商，明尼苏达州参议员', identityCN='美国政治家、游船运营商，明尼苏达州参议员',
   identityEn='American politician and cruise operator who served in the Minnesota Senate',
   summary='American politician and cruise operator who served in the Minnesota Senate, died at age 95.',
   summaryCN='美国政治家、游船运营商、明尼苏达州参议员鲍勃·莱萨德于 2026 年 12 月 14 日逝世，享年 95 岁。',
   bio='罗伯特·B·莱萨德（Robert B. Lessard，1931 年 5 月 18 日—2026 年 12 月 14 日），通称鲍勃·莱萨德，出生于明尼苏达州国际瀑布城，美国政治家、游船运营商。\n\n1977 年起，他代表第三选区出任明尼苏达州参议员，2000 年以独立党人身份击败罗恩·迪克利奇连任。他是朝鲜战争老兵，育有三个子女，其生平以游船运营和州参议员公共服务为主要经历。死因未公开。',
   bioEn='Bob Lessard (May 18, 1931 – December 14, 2026) was an American politician and cruise operator who served in the Minnesota Senate representing District 3 from 1977. He was a Korean War veteran and won re-election as an Independent in 2000. His cause of death was not publicly confirmed.',
   facts=['职业：政治家、游船运营商', '职务：明尼苏达州参议员', '任期：1977 年起', '享年：95 岁'],
   factsEn=['American politician and cruise operator', 'Minnesota state senator', 'Served from 1977', 'Died at age 95'],
   source='dead-people.com（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/bob-lessard', level='资料汇编·媒体节选'),

 # ---------- 近两日发布/报道的国内讣告 ----------
 dict(id='20261213-zhang-jingzhang', date='2026-12-13', name='张静章', nameOrig='Zhang Jingzhang', country='中国', age=90,
   fields=['商业'], identity='中国企业家、海天集团创始人', identityCN='中国企业家、海天集团创始人',
   identityEn='Chinese entrepreneur, founder of Haitian Group',
   summary='Chinese entrepreneur and founder of Haitian Group, who died at age 90.',
   summaryCN='海天集团创始人、宁波海天精工股份有限公司创始人张静章于 2026 年 12 月 13 日在宁波逝世，享年 90 岁。',
   bio='张静章（1937 年—2026 年 12 月 13 日），浙江宁波人，中共党员，高级经济师，海天集团创始人，宁波海天股份有限公司董事长，中国塑料机械工业协会第三届、第四届会长（后任荣誉会长）。\n\n1966 年起，他在镇海县麻纺站工作；1970 年任江南人民公社农机具修配厂厂长；1994 年完成股份制改造，将海天集团发展为中国最大的塑料机械生产基地。2006 年任海天国际执行董事兼主席，2016 年海天精工上市，2023 年辞去董事长职务。海天集团旗下拥有港股海天国际与 A 股海天精工两家上市公司。他获全国优秀乡镇企业家、装备中国功勋企业家、浙江省劳动模范等荣誉。2026 年 12 月 13 日 20 时 45 分，他因病医治无效在宁波逝世。',
   bioEn='Zhang Jingzhang (1937 – December 13, 2026) was a Chinese entrepreneur and founder of Haitian Group, China’s largest plastics machinery producer. He began work in 1966, led the restructuring of the company in 1994, and helped list Haitian International in Hong Kong and Haitian Precision in Shanghai. He died in Ningbo after an illness at age 90.',
   facts=['职业：企业家', '身份：海天集团创始人', '职务：中国塑料机械工业协会原会长', '死因：因病'],
   factsEn=['Chinese entrepreneur', 'Founder of Haitian Group', 'Former head of China Plastics Machinery Industry Association', 'Died after an illness'],
   source='海天精工讣告 / 澎湃新闻 / 界面新闻（2026-12-14）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://www.thepaper.cn/newsDetail_forward_34697243', level='媒体讣告'),

 dict(id='20261213-chen-xiaoying', date='2026-12-13', name='陈孝英', nameOrig='Chen Xiaoying', country='中国', age=84,
   fields=['学术'], identity='中国文艺理论家、喜剧美学学科奠基人', identityCN='中国文艺理论家、喜剧美学学科奠基人',
   identityEn='Chinese literary theorist and founder of comedy aesthetics studies',
   summary='Chinese literary theorist and founder of comedy aesthetics in China, who died at age 84.',
   summaryCN='中国喜剧美学学科奠基人、文艺理论家陈孝英于 2026 年 12 月 13 日在西安逝世，享年 84 岁。',
   bio='陈孝英（1942 年—2026 年 12 月 13 日），出生于上海，1962 年毕业于西安外国语大学俄语系，中国文艺理论家、喜剧美学学科主要奠基人与开拓者。\n\n他先后任职于西安外国语大学、陕西省社会科学院、陕西省艺术研究所，曾任陕西省艺术研究所所长、西京大学常务副校长兼喜剧美学研究所所长、中华全国美学学会喜剧美学研究会会长、陕西省翻译协会名誉会长。20 世纪 80 年代他提出“喜剧美学”学科概念，出版《幽默的奥秘》《喜剧美学论纲》《世界喜剧艺术概观》、自传三部曲《哀泪笑洒》《破茧成蝶》《“喜”梦成真》等五十余部专著、文集与译著，1988 年创办《喜剧世界》杂志，并参与央视《周末喜相逢》等栏目。曾获国务院政府特殊津贴、国家有突出贡献专家、冰心散文奖、俄罗斯契诃夫文学奖、美国幽默研究与传播终身成就奖。2026 年 12 月 13 日 8 时 05 分在西安逝世。',
   bioEn='Chen Xiaoying (1942 – December 13, 2026) was a Chinese literary theorist and the principal founder of comedy aesthetics as an academic discipline in China. He proposed the concept in the 1980s, published more than 50 books, founded the magazine Comedy World, and won the Chekhov Literary Prize and the US Lifetime Achievement Award for Humor Studies. He died in Xi’an at age 84.',
   facts=['职业：文艺理论家、研究员', '贡献：中国喜剧美学学科奠基人', '荣誉：国务院政府特殊津贴、契诃夫文学奖', '享年：84 岁'],
   factsEn=['Chinese literary theorist', 'Founder of comedy aesthetics studies', 'Recipient of the Chekhov Literary Prize', 'Died at age 84'],
   source='陕西省翻译协会讣告 / 三秦网（2026-12-14）', causeOfDeath='', causeCategory='', wikipedia='https://www.sanqin.com/2026-12/14/content_20226328.html', level='媒体讣告'),

 dict(id='20261213-he-gang', date='2026-12-13', name='何刚', nameOrig='He Gang', country='中国', age=46,
   fields=['商业'], identity='中国企业家、深达威科技董事长兼总经理', identityCN='中国企业家、深达威科技董事长兼总经理',
   identityEn='Chinese entrepreneur, chairman and general manager of Shen Dawei Technology',
   summary='Chinese entrepreneur and founder of laser-measurement company Shen Dawei Technology, who died at age 46.',
   summaryCN='深达威科技（广东）股份有限公司董事长、总经理何刚于 2026 年 12 月 13 日因病逝世，享年 46 岁。',
   bio='何刚（1980 年 7 月—2026 年 12 月 13 日），安徽霍山人，深达威科技（广东）股份有限公司董事长、总经理，东莞市虎门镇人大代表，东莞市优秀青年民营企业家，广东省创业领军人才。\n\n2010 年，他在东莞虎门创立深达威科技，带领公司成长为国内激光测距领域具有重要影响力的头部企业，专注于智能测量和检测仪器仪表研发、生产及销售。他通过直接及间接方式合计控制公司 82.29% 的表决权。公司讣告称，他因病医治无效逝世。',
   bioEn='He Gang (July 1980 – December 13, 2026) was a Chinese entrepreneur and founder of Shen Dawei Technology (Guangdong) Co., Ltd., a leading laser-distance measurement company based in Humen, Dongguan. He controlled 82.29% of the company’s voting rights and died after an illness at age 46.',
   facts=['职业：企业家', '身份：深达威科技创始人', '职务：董事长兼总经理', '死因：因病'],
   factsEn=['Chinese entrepreneur', 'Founder of Shen Dawei Technology', 'Chairman and general manager', 'Died after an illness'],
   source='深达威科技讣告 / 南方都市报（2026-12-14）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://news.qq.com/rain/a/20261215A06DX500', level='媒体讣告'),

 dict(id='20261213-tian-benna', date='2026-12-13', name='田本娜', nameOrig='Tian Benna', country='中国', age=98,
   fields=['学术'], identity='中国小学语文教育专家、天津师范大学教授', identityCN='中国小学语文教育专家、天津师范大学教授',
   identityEn='Chinese professor of primary school Chinese language education at Tianjin Normal University',
   summary='Chinese education scholar and professor at Tianjin Normal University, who died at age 98.',
   summaryCN='著名小学语文教育专家、天津师范大学教育学部教授田本娜于 2026 年 12 月 13 日在天津逝世，享年 98 岁。',
   bio='田本娜（1928 年—2026 年 12 月 13 日），出生于天津葛沽书香世家，中国共产党优秀党员，著名小学语文教育专家、天津师范大学教育学部教授，天津师大首位“终身成就奖”获得者。\n\n1948 年考入河北省立女子师范学院教育系，1952 年提前毕业后赴昌黎县女子师范学校任教，1954 年调回母校。1979 年起在天津两所小学启动“以集中识字为基础的小学语文教学整体改革实验”，持续十余年。1994 年出版中国首部系统论述外国教学思想的《外国教学思想史》，1995 年推出《小学教育学》，2014 年获首届基础教育国家级教学成果一等奖。2025 年，天津师大为其举行“从教 73 周年教学思想研讨会暨终身成就奖授予仪式”，她将 50 万元奖金及 2219 册书刊、30 袋手稿悉数捐赠学校。2026 年 12 月 13 日 16 时 46 分因病医治无效在天津逝世。',
   bioEn='Tian Benna (1928 – December 13, 2026) was a Chinese education scholar and professor at Tianjin Normal University, renowned for her reforms in primary school Chinese language teaching. She began the concentrated-literacy teaching experiment in 1979, authored Foreign Teaching Thought History (1994) and Primary Education (1995), and won the first national prize for basic education teaching outcomes in 2014. She donated her 500,000-yuan award and vast book and manuscript collection to the university. She died in Tianjin after an illness at age 98.',
   facts=['职业：小学语文教育专家、教授', '任职：天津师范大学', '荣誉：国家级教学成果一等奖、终身成就奖', '死因：因病'],
   factsEn=['Chinese education scholar and professor', 'Taught at Tianjin Normal University', 'Won the national basic education teaching prize', 'Died after an illness'],
   source='天津师范大学 / 北方网（2026-12-15）', causeOfDeath='因病', causeCategory='疾病', wikipedia='http://news.big5.enorth.com.cn/system/2026/12/15/060099775.shtml', level='媒体讣告'),

 dict(id='20261211-wang-junpei', date='2026-12-11', name='王钧培', nameOrig='Wang Junpei', country='中国', age=87,
   fields=['军政'], identity='中国公务员、上海市劳动和社会保障局原副局级巡视员', identityCN='中国公务员、上海市劳动和社会保障局原副局级巡视员',
   identityEn='Chinese civil servant, former deputy-director-level inspector of Shanghai Labor and Social Security Bureau',
   summary='Chinese civil servant and former inspector of the Shanghai Labor and Social Security Bureau, who died at age 87.',
   summaryCN='上海市劳动和社会保障局原副局级巡视员王钧培于 2026 年 12 月 11 日在上海逝世，享年 87 岁。',
   bio='王钧培（1939 年—2026 年 12 月 11 日），中国共产党党员，原上海市劳动和社会保障局副局级巡视员、退休干部。\n\n据其治丧小组 2026 年 12 月 14 日发布的讣告，他因病医治无效，于 2026 年 12 月 11 日 1 时 29 分在上海交通大学附属新华医院逝世，享年 87 岁。遵照其遗愿，遗体告别仪式仅由家庭成员参加。',
   bioEn='Wang Junpei (1939 – December 11, 2026) was a Chinese civil servant and former deputy-director-level inspector of the Shanghai Labor and Social Security Bureau. According to an obituary issued on December 14, he died after an illness at Xinhua Hospital affiliated to Shanghai Jiao Tong University on December 11, at age 87. His funeral was private, as he had wished.',
   facts=['职业：公务员', '职务：上海市劳动和社会保障局原副局级巡视员', '享年：87 岁', '死因：因病'],
   factsEn=['Chinese civil servant', 'Former inspector of Shanghai Labor and Social Security Bureau', 'Died after an illness', 'Died at age 87'],
   source='解放日报讣告（2026-12-15）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://www.shobserver.com/staticsg/res/html/journal/detail.html?code=jfrb&date=2026-12-15&id=551410&page=12', level='媒体讣告'),

 dict(id='20261130-zhou-yuling', date='2026-11-30', name='周玉玲', nameOrig='Zhou Yuling', country='中国', age=92,
   fields=['军政'], identity='中国公务员、杭州市政协原副主席', identityCN='中国公务员、杭州市政协原副主席',
   identityEn='Chinese politician and former vice-chairman of the Hangzhou Municipal Committee of the CPPCC',
   summary='Chinese politician and former vice-chairman of the Hangzhou CPPCC, who died at age 92.',
   summaryCN='政协第六届杭州市委员会原党组副书记、原副主席周玉玲于 2026 年 11 月 30 日在杭州逝世，享年 92 岁。',
   bio='周玉玲（1934 年—2026 年 11 月 30 日），浙江省永嘉县人，1954 年 7 月参加工作，1958 年 12 月加入中国共产党。历任杭州化工学校团委、人事科干部及数学教研组教师，杭州橡胶厂党委办公室秘书、副主任、主任、党委委员、副厂长、党委书记，杭州市财税局党委书记、局长，杭州市委常委、纪律检查委员会书记，政协第六届杭州市委员会党组副书记、副主席等职。\n\n据浙江在线 2026 年 12 月 15 日发布的讣告，她因病医治无效，于 2026 年 11 月 30 日在杭州逝世，享年 92 岁。',
   bioEn='Zhou Yuling (1934 – November 30, 2026) was a Chinese politician from Yongjia County, Zhejiang Province. She held various posts in Hangzhou, including secretary of the Hangzhou Discipline Inspection Commission and deputy secretary and vice-chairman of the sixth Hangzhou Municipal Committee of the CPPCC. She died in Hangzhou after an illness at age 92, according to an obituary published on December 15.',
   facts=['职业：公务员', '职务：杭州市政协原副主席', '党派：中国共产党（1958 年入党）', '死因：因病'],
   factsEn=['Chinese politician', 'Former vice-chairman of the Hangzhou CPPCC', 'Joined the Communist Party in 1958', 'Died after an illness'],
   source='浙江在线讣告（2026-12-15）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://zjnews.zjol.com.cn/zjnews/202612/t20261215_32089230.shtml', level='媒体讣告'),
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
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-daily1215-' + ts))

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
        '// 2026 年逝世人物（12-14 增量更新；按日期降序）\n'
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
