#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 dead-people.com last-30-days 中本站遗漏的 23 位近期人物（12-19/18/17）。

背景：12-21 复核 dead-people.com 近期列表，三路去重后发现 24 位本站遗漏。
去重：ahmed-alami 与 hmd-lhyb 为同一人（摩洛哥前卫生部长 Ahmed Alami），合并为 1 位。
      robin-dixon / marin-dan / balandin / nicolae-alexei 本站已收录，跳过。
      guy-fisher（毒贩）、shanti-munda（纳萨尔武装领袖）按规则剔除。
最终收录 23 位，均为公众人物（政治、体育、艺术、学术、媒体等），符合纪念性收录标准。

数据源：dead-people.com 各人物详情页（抓取于 2026-12-21），死因多数未公开。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ==================== 12-19 补充 ====================
 dict(id='20261219-avigdor-eskin', date='2026-12-19', name='阿维格多·埃斯金', nameOrig='Avigdor Eskin', country='以色列', age=66,
   fields=['传媒','军政'], identity='以色列记者、专栏作家、异议者', identityCN='以色列记者、政治活动家',
   identityEn='Israeli journalist, columnist and political activist',
   summary='Israeli journalist, columnist and political activist, died at age 66.',
   summaryCN='以色列记者、专栏作家与政治活动家阿维格多·埃斯金于 2026 年 12 月 19 日逝世，享年 66 岁。',
   bio='阿维格多·埃斯金（Avigdor Eskin，1960 年 4 月 26 日—2026 年 12 月 19 日），出生于莫斯科，以色列记者、专栏作家与政治活动家。\n\n他毕业于格涅辛国立音乐学院，1986 年起从事新闻与写作，长期为多家媒体撰写专栏，以异议观点著称。据 dead-people.com，其死讯于 12 月 19 日发布，死因未公开。',
   bioEn='Avigdor Eskin (April 26, 1960 – December 19, 2026) was an Israeli journalist, columnist and political activist born in Moscow. A graduate of the Gnessin State Musical College, he began his journalism career in 1986 and was known for his dissenting columns. His death was announced on December 19, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：记者、专栏作家', '出生地：莫斯科', '国籍：以色列／俄罗斯', '享年：66 岁'],
   factsEn=['Israeli journalist and columnist', 'Born in Moscow', 'Israeli/Russian', 'Died at age 66'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/avigdor-eskin', level='资料汇编·媒体节选'),

 dict(id='20261219-ersilia-salvato', date='2026-12-19', name='埃尔西利亚·萨尔瓦托', nameOrig='Ersilia Salvato', country='意大利', age=85,
   fields=['军政'], identity='意大利政治家、参议员', identityCN='意大利参议员',
   identityEn='Italian politician and senator',
   summary='Italian politician and senator, died at age 85.',
   summaryCN='意大利政治家、参议员埃尔西利亚·萨尔瓦托于 2026 年 12 月 19 日逝世，享年 85 岁。',
   bio='埃尔西利亚·萨尔瓦托（Ersilia Salvato，1941 年—2026 年 12 月 19 日），意大利政治家，曾任意大利参议院议员。\n\n她长期活跃于意大利政坛，参与社会与劳动政策议题。据 dead-people.com，其死讯于 12 月 19 日发布，享年 85 岁，死因未公开。',
   bioEn='Ersilia Salvato (1941 – December 19, 2026) was an Italian politician who served as a senator in the Italian Senate. She was active in social and labor policy. Her death was announced on December 19, 2026, at age 85; her cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：意大利参议员', '国籍：意大利', '享年：85 岁'],
   factsEn=['Italian politician', 'Senator of Italy', 'Died at age 85'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ersilia-salvato', level='资料汇编·媒体节选'),

 dict(id='20261219-marvin-bugalu-smith', date='2026-12-19', name='马文·“布加卢”·史密斯', nameOrig='Marvin "Bugalu" Smith', country='美国', age=77,
   fields=['文艺'], identity='美国爵士鼓手', identityCN='美国爵士鼓手',
   identityEn='American jazz drummer',
   summary='American jazz drummer known as "Bugalu", died at age 77.',
   summaryCN='美国爵士鼓手马文·“布加卢”·史密斯于 2026 年 12 月 19 日逝世，享年 77 岁。',
   bio='马文·“布加卢”·史密斯（Marvin "Bugalu" Smith，1949 年—2026 年 12 月 19 日），美国爵士鼓手。\n\n他以“Bugalu”之名活跃于爵士乐坛，参与过多张重要专辑的录制。据 dead-people.com，其死讯于 12 月 19 日发布，享年 77 岁，死因未公开。',
   bioEn='Marvin "Bugalu" Smith (1949 – December 19, 2026) was an American jazz drummer known by the nickname "Bugalu," who recorded on numerous notable albums. His death was announced on December 19, 2026, at age 77; his cause of death was not publicly confirmed.',
   facts=['职业：爵士鼓手', '绰号：Bugalu', '国籍：美国', '享年：77 岁'],
   factsEn=['American jazz drummer', 'Nicknamed "Bugalu"', 'Died at age 77'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/marvin-bugalu-smith', level='资料汇编·媒体节选'),

 dict(id='20261219-pierre-polo', date='2026-12-19', name='皮埃尔·波洛', nameOrig='Pierre Polo', country='法国', age=98,
   fields=['体育'], identity='意大利裔法国自行车运动员', identityCN='法国自行车运动员',
   identityEn='Italian-French racing cyclist',
   summary='Italian-French racing cyclist, died at age 98.',
   summaryCN='意大利裔法国自行车运动员皮埃尔·波洛于 2026 年 12 月 19 日逝世，享年 98 岁。',
   bio='皮埃尔·波洛（Pierre Polo，1928 年—2026 年 12 月 19 日），意大利裔法国公路自行车运动员。\n\n他职业生涯活跃于 20 世纪中叶，曾参加多项经典赛事。据 dead-people.com，其死讯于 12 月 19 日发布，享年 98 岁，死因未公开。',
   bioEn='Pierre Polo (1928 – December 19, 2026) was an Italian-French road racing cyclist active in the mid-20th century, competing in several classic races. His death was announced on December 19, 2026, at age 98; his cause of death was not publicly confirmed.',
   facts=['职业：自行车运动员', '国籍：意大利／法国', '享年：98 岁'],
   factsEn=['Italian-French racing cyclist', 'Died at age 98'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/pierre-polo', level='资料汇编·媒体节选'),

 # ==================== 12-18 补充 ====================
 dict(id='20261218-ahmed-sani-stores', date='2026-12-18', name='艾哈迈德·萨尼·斯托雷斯', nameOrig='Ahmed Sani Stores', country='尼日利亚', age=None,
   fields=['军政'], identity='尼日利亚参议员、政治家', identityCN='尼日利亚参议员',
   identityEn='Nigerian senator and politician',
   summary='Nigerian politician and senator, died on December 18, 2026.',
   summaryCN='尼日利亚政治家、参议员艾哈迈德·萨尼·斯托雷斯于 2026 年 12 月 18 日逝世。',
   bio='艾哈迈德·萨尼·斯托雷斯（Ahmed Sani Stores，又称 Ahmed Stores），尼日利亚政治家、参议员，出生于卡齐纳州坎吉瓦。\n\n据 dead-people.com，他于 2026 年 12 月 18 日逝世，死因未公开。',
   bioEn='Ahmed Sani Stores (also known as Ahmed Stores) was a Nigerian politician and senator born in Kangiwa, Katsina State. He died on December 18, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：政治家、参议员', '出生地：卡齐纳州', '国籍：尼日利亚'],
   factsEn=['Nigerian senator and politician', 'Born in Katsina State'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ahmed-sani-stores', level='资料汇编·媒体节选'),

 dict(id='20261218-deepak-birua', date='2026-12-18', name='迪帕克·比鲁阿', nameOrig='Deepak Birua', country='印度', age=None,
   fields=['军政'], identity='印度政治家、恰伊巴萨选区议员', identityCN='印度贾坎德邦议员',
   identityEn='Indian politician, member of the Jharkhand Legislative Assembly',
   summary='Indian politician and member of the Jharkhand Legislative Assembly, died on December 18, 2026.',
   summaryCN='印度政治家、贾坎德邦立法议会议员迪帕克·比鲁阿于 2026 年 12 月 18 日逝世。',
   bio='迪帕克·比鲁阿（Deepak Birua），印度政治家，隶属贾坎德解放阵线（Jharkhand Mukti Morcha），2009 年代表恰伊巴萨选区出任贾坎德邦立法议会议员。\n\n据 dead-people.com，他于 2026 年 12 月 18 日逝世，死因未公开。',
   bioEn='Deepak Birua was an Indian politician affiliated with the Jharkhand Mukti Morcha, who represented the Chaibasa constituency in the Jharkhand Legislative Assembly in 2009. He died on December 18, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：政治家', '政党：贾坎德解放阵线', '选区：恰伊巴萨', '国籍：印度'],
   factsEn=['Indian politician', 'Jharkhand Mukti Morcha', 'Chaibasa constituency'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/deepak-birua', level='资料汇编·媒体节选'),

 dict(id='20261218-elena-langer', date='2026-12-18', name='埃莱娜·朗格', nameOrig='Elena Langer', country='英国', age=52,
   fields=['文艺'], identity='英籍俄裔作曲家', identityCN='英国作曲家',
   identityEn='Russian-born British composer',
   summary='Russian-born British composer, died at age 52.',
   summaryCN='俄裔英国作曲家埃莱娜·朗格于 2026 年 12 月 18 日逝世，享年 52 岁。',
   bio='埃莱娜·朗格（Elena Langer，1974 年—2026 年 12 月 18 日），出生于莫斯科，俄裔英国作曲家。\n\n她创作了大量歌剧、声乐与室内乐作品，是英国当代乐坛的重要人物。据 dead-people.com，其死讯于 12 月 18 日发布，享年 52 岁，死因未公开。',
   bioEn='Elena Langer (1974 – December 18, 2026) was a Russian-born British composer born in Moscow, known for her operas and vocal works. Her death was announced on December 18, 2026, at age 52; her cause of death was not publicly confirmed.',
   facts=['职业：作曲家', '出生地：莫斯科', '国籍：英国', '享年：52 岁'],
   factsEn=['British composer', 'Born in Moscow', 'Died at age 52'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/elena-langer', level='资料汇编·媒体节选'),

 dict(id='20261218-phet-photharam', date='2026-12-18', name='佩·波塔兰', nameOrig='Phet Photharam', country='泰国', age=77,
   fields=['文艺'], identity='泰国歌手', identityCN='泰国歌手',
   identityEn='Thai singer',
   summary='Thai singer known for the song "To.Chi.Da.Kho-Rong", died at age 77.',
   summaryCN='泰国歌手佩·波塔兰以歌曲《ต.ช.ด.ขอร้อง》闻名，于 2026 年 12 月 18 日逝世，享年 77 岁。',
   bio='佩·波塔兰（Phet Photharam，1949 年 5 月 5 日—2026 年 12 月 18 日），出生于拉差布里府波塔兰县，泰国歌手。\n\n他以歌曲《ต.ช.ด.ขอร้อง》广为人知。据 dead-people.com，其死讯于 12 月 18 日发布，享年 77 岁，死因未公开。',
   bioEn='Phet Photharam (May 5, 1949 – December 18, 2026) was a Thai singer born in Photharam district, Ratchaburi province, best known for the song "To.Chi.Da.Kho-Rong." His death was announced on December 18, 2026, at age 77; his cause of death was not publicly confirmed.',
   facts=['职业：歌手', '出生地：拉差布里府', '代表作：ต.ช.ด.ขอร้อง', '享年：77 岁'],
   factsEn=['Thai singer', 'Born in Ratchaburi', 'Known for "To.Chi.Da.Kho-Rong"', 'Died at age 77'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ephchr-ophthaaraam', level='资料汇编·媒体节选'),

 dict(id='20261218-mahantha-thakur', date='2026-12-18', name='马汉塔·塔库尔', nameOrig='Mahantha Thakur', country='尼泊尔', age=85,
   fields=['军政'], identity='尼泊尔政治家、国会议员', identityCN='尼泊尔民主社会党主席',
   identityEn='Nepalese politician, member of Parliament and party president',
   summary='Nepalese politician, member of Parliament and president of the Democratic Socialist Party, died at age 85.',
   summaryCN='尼泊尔政治家、国会议员、民主社会党主席马汉塔·塔库尔于 2026 年 12 月 18 日逝世，享年 85 岁。',
   bio='马汉塔·塔库尔（Mahantha Thakur，1952 年 2 月 22 日—2026 年 12 月 18 日），尼泊尔政治家。\n\n他自 2018 年起担任国会议员，2021 年起出任民主社会党主席。据 dead-people.com，其死讯于 12 月 18 日发布，享年 85 岁，死因未公开。',
   bioEn='Mahantha Thakur (February 22, 1952 – December 18, 2026) was a Nepalese politician who had been a member of Parliament since 2018 and president of the Democratic Socialist Party since 2021. He died on December 18, 2026, at age 85; his cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：国会议员、民主社会党主席', '国籍：尼泊尔', '享年：85 岁'],
   factsEn=['Nepalese politician', 'Member of Parliament', 'President of Democratic Socialist Party', 'Died at age 85'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/mahantha-thakur', level='资料汇编·媒体节选'),

 dict(id='20261218-mihaly-tatar', date='2026-12-18', name='米哈伊·塔塔尔', nameOrig='Mihály Tatár', country='匈牙利', age=89,
   fields=['体育'], identity='匈牙利奥运会排球运动员', identityCN='匈牙利排球运动员',
   identityEn='Hungarian Olympic volleyball player',
   summary='Hungarian Olympic volleyball player, died at age 89.',
   summaryCN='匈牙利奥运会排球运动员米哈伊·塔塔尔于 2026 年 12 月 18 日在布达佩斯逝世，享年 89 岁。',
   bio='米哈伊·塔塔尔（Mihály Tatár，1937 年 7 月 4 日—2026 年 12 月 18 日），出生于卡洛兹，匈牙利排球运动员。\n\n他曾代表匈牙利参加男子排球奥运赛事。据 dead-people.com，他于 12 月 18 日在布达佩斯逝世，享年 89 岁，死因未公开。',
   bioEn='Mihály Tatár (July 4, 1937 – December 18, 2026) was a Hungarian Olympic volleyball player born in Káloz. He competed in the men\'s volleyball tournament at the Olympics. He died in Budapest on December 18, 2026, at age 89; his cause of death was not publicly confirmed.',
   facts=['职业：排球运动员', '出生地：卡洛兹', '国籍：匈牙利', '享年：89 岁'],
   factsEn=['Hungarian Olympic volleyball player', 'Born in Káloz', 'Died at age 89'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/mihaly-tatar', level='资料汇编·媒体节选'),

 dict(id='20261218-mike-phillips-baseball', date='2026-12-18', name='迈克·菲利普斯', nameOrig='Mike Phillips', country='美国', age=76,
   fields=['体育'], identity='美国职业棒球运动员', identityCN='美国棒球运动员',
   identityEn='American baseball player',
   summary='American baseball player, died of a heart attack at age 76.',
   summaryCN='美国职业棒球运动员迈克·菲利普斯因心脏病发作于 2026 年 12 月 18 日逝世，享年 76 岁。',
   bio='迈克·菲利普斯（Mike Phillips，1950 年—2026 年 12 月 18 日），美国职业棒球运动员。\n\n据 dead-people.com，他因心脏病发作于 12 月 18 日逝世，享年 76 岁。',
   bioEn='Mike Phillips (1950 – December 18, 2026) was an American baseball player. He died of a heart attack on December 18, 2026, at age 76.',
   facts=['职业：棒球运动员', '国籍：美国', '死因：心脏病发作', '享年：76 岁'],
   factsEn=['American baseball player', 'Died of a heart attack', 'Died at age 76'],
   source='dead-people.com（2026-12-18）', causeOfDeath='心脏病发作', causeCategory='疾病', wikipedia='https://www.dead-people.com/mike-phillips-baseball', level='资料汇编·媒体节选'),

 dict(id='20261218-nagen-saikia', date='2026-12-18', name='纳根·赛基亚', nameOrig='Nagen Saikia', country='印度', age=87,
   fields=['文艺','学术'], identity='印度作家、文学学者', identityCN='印度阿萨姆作家',
   identityEn='Indian writer and literary scholar',
   summary='Indian writer and literary scholar, died at age 87.',
   summaryCN='印度作家、文学学者纳根·赛基亚于 2026 年 12 月 18 日逝世，享年 87 岁。',
   bio='纳根·赛基亚（Nagen Saikia，1939 年—2026 年 12 月 18 日），印度作家、文学学者，以阿萨姆语写作著称。\n\n据 dead-people.com，其死讯于 12 月 18 日发布，享年 87 岁，死因未公开。',
   bioEn='Nagen Saikia (1939 – December 18, 2026) was an Indian writer and literary scholar known for his Assamese-language writings. His death was announced on December 18, 2026, at age 87; his cause of death was not publicly confirmed.',
   facts=['职业：作家、文学学者', '语言：阿萨姆语', '国籍：印度', '享年：87 岁'],
   factsEn=['Indian writer and literary scholar', 'Assamese language', 'Died at age 87'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/nagen-saikia', level='资料汇编·媒体节选'),

 dict(id='20261218-rob-van-daal', date='2026-12-18', name='罗布·范达尔', nameOrig='Rob van Daal', country='荷兰', age=89,
   fields=['文艺'], identity='荷兰歌手', identityCN='荷兰歌手',
   identityEn='Dutch singer',
   summary='Dutch singer, died at age 89.',
   summaryCN='荷兰歌手罗布·范达尔于 2026 年 12 月 18 日逝世，享年 89 岁。',
   bio='罗布·范达尔（Rob van Daal，1937 年—2026 年 12 月 18 日），荷兰歌手。\n\n据 dead-people.com，其死讯于 12 月 18 日发布，享年 89 岁，死因未公开。',
   bioEn='Rob van Daal (1937 – December 18, 2026) was a Dutch singer. His death was announced on December 18, 2026, at age 89; his cause of death was not publicly confirmed.',
   facts=['职业：歌手', '国籍：荷兰', '享年：89 岁'],
   factsEn=['Dutch singer', 'Died at age 89'],
   source='dead-people.com（2026-12-18）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/rob-van-daal', level='资料汇编·媒体节选'),

 # ==================== 12-17 补充 ====================
 dict(id='20261217-ahmed-alami', date='2026-12-17', name='艾哈迈德·阿拉米', nameOrig='Ahmed Alami', country='摩洛哥', age=87,
   fields=['军政'], identity='摩洛哥前卫生部长、政治家', identityCN='摩洛哥前卫生部长',
   identityEn='Moroccan politician, former minister of health',
   summary='Moroccan politician who served as minister of health from 1995 to 1997, died at age 87.',
   summaryCN='摩洛哥前卫生部长艾哈迈德·阿拉米于 2026 年 12 月 17 日逝世，享年 87 岁。',
   bio='艾哈迈德·阿拉米（Ahmed Alami，阿拉伯语 أحمد العلمي，1939 年 3 月 15 日—2026 年 12 月 17 日），出生于梅克内斯，摩洛哥政治家。\n\n他于 1995 至 1997 年出任摩洛哥卫生部长。据 dead-people.com，其死讯于 12 月 17 日发布，享年 87 岁，死因未公开。',
   bioEn='Ahmed Alami (Arabic: أحمد العلمي; March 15, 1939 – December 17, 2026) was a Moroccan politician born in Meknes, who served as minister of health from 1995 to 1997. His death was announced on December 17, 2026, at age 87; his cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：卫生部长（1995—1997）', '出生地：梅克内斯', '享年：87 岁'],
   factsEn=['Moroccan politician', 'Minister of Health 1995–1997', 'Born in Meknes', 'Died at age 87'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ahmed-alami', level='资料汇编·媒体节选'),

 dict(id='20261217-angela-farmer', date='2026-12-17', name='安吉拉·法默', nameOrig='Angela Farmer', country='英国', age=87,
   fields=['医药','学术'], identity='美国现代瑜伽导师', identityCN='现代瑜伽导师',
   identityEn='American yoga teacher, pioneer of modern yoga',
   summary='American yoga teacher, pioneer of modern yoga, died at age 87.',
   summaryCN='现代瑜伽导师安吉拉·法默于 2026 年 12 月 17 日逝世，享年 87 岁。',
   bio='安吉拉·法默（Angela Farmer，1939 年 1 月 1 日—2026 年 12 月 17 日），美国瑜伽导师。\n\n她跟随 B.K.S. 艾扬格学习十年，后发展出脱离传统传承的现代瑜伽练习方式，是现代瑜伽的重要推动者。据 dead-people.com，其死讯于 12 月 17 日发布，享年 87 岁，死因未公开。',
   bioEn='Angela Farmer (January 1, 1939 – December 17, 2026) was an American yoga teacher who studied for ten years with B.K.S. Iyengar before developing a modern yoga practice that moved away from its formal lineage. Her death was announced on December 17, 2026, at age 87; her cause of death was not publicly confirmed.',
   facts=['职业：瑜伽导师', '师承：B.K.S. 艾扬格', '享年：87 岁'],
   factsEn=['American yoga teacher', 'Studied with B.K.S. Iyengar', 'Died at age 87'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/angela-farmer', level='资料汇编·媒体节选'),

 dict(id='20261217-craig-perret', date='2026-12-17', name='克雷格·佩雷', nameOrig='Craig Perret', country='美国', age=75,
   fields=['体育'], identity='美国职业赛马骑师', identityCN='美国赛马骑师',
   identityEn='American jockey',
   summary='American jockey, died at age 75.',
   summaryCN='美国职业赛马骑师克雷格·佩雷于 2026 年 12 月 17 日逝世，享年 75 岁。',
   bio='克雷格·佩雷（Craig Perret，1951 年—2026 年 12 月 17 日），美国职业赛马骑师。\n\n据 dead-people.com，其死讯于 12 月 17 日发布，享年 75 岁，死因未公开。',
   bioEn='Craig Perret (1951 – December 17, 2026) was an American jockey. His death was announced on December 17, 2026, at age 75; his cause of death was not publicly confirmed.',
   facts=['职业：赛马骑师', '国籍：美国', '享年：75 岁'],
   factsEn=['American jockey', 'Died at age 75'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/craig-perret', level='资料汇编·媒体节选'),

 dict(id='20261217-daniel-a-wren', date='2026-12-17', name='丹尼尔·A·雷恩', nameOrig='Daniel A. Wren', country='美国', age=94,
   fields=['学术','商业'], identity='美国管理学理论家、大学教授', identityCN='美国管理学理论家',
   identityEn='American business theorist and university professor',
   summary='American business theorist and university professor, died at age 94.',
   summaryCN='美国管理学理论家、大学教授丹尼尔·A·雷恩于 2026 年 12 月 17 日逝世，享年 94 岁。',
   bio='丹尼尔·A·雷恩（Daniel A. Wren，1932 年—2026 年 12 月 17 日），美国管理学理论家、大学教授。\n\n他以管理学思想史研究著称，著有多部管理学经典教材。据 dead-people.com，其死讯于 12 月 17 日发布，享年 94 岁，死因未公开。',
   bioEn='Daniel A. Wren (1932 – December 17, 2026) was an American business theorist and university professor known for his work on the history of management thought. His death was announced on December 17, 2026, at age 94; his cause of death was not publicly confirmed.',
   facts=['职业：管理学理论家、教授', '领域：管理学思想史', '国籍：美国', '享年：94 岁'],
   factsEn=['American business theorist', 'History of management thought', 'Died at age 94'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/daniel-a-wren', level='资料汇编·媒体节选'),

 dict(id='20261217-fides-cuyugan-asensio', date='2026-12-17', name='菲德斯·库尤甘-阿森西奥', nameOrig='Fides Cuyugan-Asensio', country='菲律宾', age=97,
   fields=['文艺'], identity='菲律宾歌剧女高音、歌剧剧本作家', identityCN='菲律宾歌剧歌唱家',
   identityEn='Filipino opera singer and librettist',
   summary='Filipino opera singer and librettist, died at age 97.',
   summaryCN='菲律宾歌剧女高音、剧本作家菲德斯·库尤甘-阿森西奥于 2026 年 12 月 17 日逝世，享年 97 岁。',
   bio='菲德斯·库尤甘-阿森西奥（Fides Belza Cuyugan-Asensio，1931 年 8 月 1 日—2026 年 12 月 17 日），菲律宾歌剧女高音与剧本作家。\n\n她毕业于柯蒂斯音乐学院与菲律宾女子大学，是菲律宾歌剧界的重要人物。据 dead-people.com，其死讯于 12 月 17 日发布，享年 97 岁，死因未公开。',
   bioEn='Fides Belza Cuyugan-Asensio (August 1, 1931 – December 17, 2026) was a Filipino opera soprano and librettist, a graduate of the Curtis Institute of Music and Philippine Women\'s University. Her death was announced on December 17, 2026, at age 97; her cause of death was not publicly confirmed.',
   facts=['职业：歌剧女高音、剧本作家', '母校：柯蒂斯音乐学院', '国籍：菲律宾', '享年：97 岁'],
   factsEn=['Filipino opera singer and librettist', 'Curtis Institute of Music', 'Died at age 97'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/fides-cuyugan-asensio', level='资料汇编·媒体节选'),

 dict(id='20261217-ian-rowland-footballer', date='2026-12-17', name='伊恩·罗兰', nameOrig='Ian Rowland', country='澳大利亚', age=85,
   fields=['体育'], identity='澳大利亚澳式足球运动员', identityCN='澳大利亚足球运动员',
   identityEn='Australian rules footballer',
   summary='Australian rules footballer who played for St Kilda, died at age 85.',
   summaryCN='澳大利亚澳式足球运动员伊恩·罗兰于 2026 年 12 月 17 日逝世，享年 85 岁。',
   bio='伊恩·罗兰（Ian Rowland，1941 年 3 月 4 日—2026 年 12 月 17 日），澳大利亚澳式足球运动员。\n\n他代表圣基尔达俱乐部征战维多利亚足球联盟（VFL）。据 dead-people.com，其死讯于 12 月 17 日发布，享年 85 岁，死因未公开。',
   bioEn='Ian Rowland (March 4, 1941 – December 17, 2026) was an Australian rules footballer who played for St Kilda in the Victorian Football League. His death was announced on December 17, 2026, at age 85; his cause of death was not publicly confirmed.',
   facts=['职业：澳式足球运动员', '俱乐部：圣基尔达', '国籍：澳大利亚', '享年：85 岁'],
   factsEn=['Australian rules footballer', 'Played for St Kilda', 'Died at age 85'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ian-rowland-footballer', level='资料汇编·媒体节选'),

 dict(id='20261217-john-stuart-hunter', date='2026-12-17', name='约翰·斯图尔特·亨特', nameOrig='John Stuart Hunter', country='美国', age=103,
   fields=['学术','科技'], identity='美国土木工程师、统计学家、大学教授', identityCN='美国统计学家、工程师',
   identityEn='American civil engineer, statistician and university professor',
   summary='American civil engineer and statistician, Fellow of the American Statistical Association, died at age 103.',
   summaryCN='美国土木工程师、统计学家约翰·斯图尔特·亨特于 2026 年 12 月 17 日逝世，享年 103 岁。',
   bio='约翰·斯图尔特·亨特（John Stuart Hunter，1923 年 1 月 1 日—2026 年 12 月 17 日），美国土木工程师、统计学家与大学教授。\n\n他 1954 年获北卡罗来纳州立大学博士学位，是美国统计学会会士。据 dead-people.com，其死讯于 12 月 17 日发布，享年 103 岁，死因未公开。',
   bioEn='John Stuart Hunter (January 1, 1923 – December 17, 2026) was an American civil engineer, statistician and university professor. He earned his Ph.D. at North Carolina State University in 1954 and was a Fellow of the American Statistical Association. His death was announced on December 17, 2026, at age 103; his cause of death was not publicly confirmed.',
   facts=['职业：土木工程师、统计学家', '学位：北卡州立大学博士（1954）', '荣誉：美国统计学会会士', '享年：103 岁'],
   factsEn=['American engineer and statistician', 'Ph.D. NC State 1954', 'Fellow of the American Statistical Association', 'Died at age 103'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/john-stuart-hunter', level='资料汇编·媒体节选'),

 dict(id='20261217-stephan-meldegg', date='2026-12-17', name='斯特凡·梅尔代格', nameOrig='Stéphan Meldegg', country='法国', age=89,
   fields=['影视','文艺'], identity='匈牙利裔法国演员、导演', identityCN='法国演员、导演',
   identityEn='Hungarian-born French actor and director',
   summary='Hungarian-born French actor and director, died at age 89.',
   summaryCN='匈牙利裔法国演员、导演斯特凡·梅尔代格于 2026 年 12 月 17 日逝世，享年 89 岁。',
   bio='斯特凡·梅尔代格（Stéphan Meldegg，1937 年—2026 年 12 月 17 日），出生于匈牙利，法国演员与导演。\n\n据 dead-people.com，其死讯于 12 月 17 日发布，享年 89 岁，死因未公开。',
   bioEn='Stéphan Meldegg (1937 – December 17, 2026) was a Hungarian-born French actor and director. His death was announced on December 17, 2026, at age 89; his cause of death was not publicly confirmed.',
   facts=['职业：演员、导演', '出生地：匈牙利', '国籍：法国', '享年：89 岁'],
   factsEn=['French actor and director', 'Born in Hungary', 'Died at age 89'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/stephan-meldegg', level='资料汇编·媒体节选'),

 dict(id='20261217-steve-bolstad', date='2026-12-17', name='史蒂夫·博尔斯塔德', nameOrig='Steve Bolstad', country='美国', age=60,
   fields=['军政'], identity='美国政治家', identityCN='美国政治家',
   identityEn='American politician',
   summary='American politician, died at age 60.',
   summaryCN='美国政治家史蒂夫·博尔斯塔德于 2026 年 12 月 17 日逝世，享年 60 岁。',
   bio='史蒂夫·博尔斯塔德（Steve Bolstad，1966 年—2026 年 12 月 17 日），美国政治家。\n\n据 dead-people.com，其死讯于 12 月 17 日发布，享年 60 岁，死因未公开。',
   bioEn='Steve Bolstad (1966 – December 17, 2026) was an American politician. His death was announced on December 17, 2026, at age 60; his cause of death was not publicly confirmed.',
   facts=['职业：政治家', '国籍：美国', '享年：60 岁'],
   factsEn=['American politician', 'Died at age 60'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/steve-bolstad', level='资料汇编·媒体节选'),

 dict(id='20261217-william-sheller', date='2026-12-17', name='威廉·谢勒', nameOrig='William Sheller', country='法国', age=80,
   fields=['文艺'], identity='法国创作歌手、作曲家、钢琴家', identityCN='法国创作歌手',
   identityEn='French singer-songwriter, pianist and composer',
   summary='French singer-songwriter, pianist and composer, died at age 80.',
   summaryCN='法国创作歌手、作曲家威廉·谢勒于 2026 年 12 月 17 日逝世，享年 80 岁。',
   bio='威廉·谢勒（William Sheller，1946 年—2026 年 12 月 17 日），法国创作歌手、钢琴家与作曲家。\n\n他以法语香颂与跨界古典流行作品著称，是法国乐坛的重要人物。据 dead-people.com，其死讯于 12 月 17 日发布，享年 80 岁，死因未公开。',
   bioEn='William Sheller (1946 – December 17, 2026) was a French singer-songwriter, pianist and composer known for his French chansons and classical-crossover works. His death was announced on December 17, 2026, at age 80; his cause of death was not publicly confirmed.',
   facts=['职业：创作歌手、作曲家、钢琴家', '国籍：法国', '享年：80 岁'],
   factsEn=['French singer-songwriter and composer', 'Died at age 80'],
   source='dead-people.com（2026-12-17）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/william-sheller', level='资料汇编·媒体节选'),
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
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-gap1221-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    print('构建', len(records), '条')

    at = (BASE/'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    assert len(add) == len(records), '存在重复 id，请检查候选人物'
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE/'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-21 dead-people 遗漏补录；按日期降序）\n'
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
