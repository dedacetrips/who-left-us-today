#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-21/20/19 过世人物与近日发布的中外讣告。

数据源：
1) dead-people.com 12-21（3 位）、12-20（16 位）、12-19 补充（6 位）详情页；
2) 中文维基/机构讣告：安雯（12-20 87版红楼梦晴雯，乳腺癌）、
   应名洪（12-20 上海申通地铁原董事长）、郝赫（12-20 沈阳评书传承人）、
   李圭白（12-20 中国工程院院士、哈工大水处理专家）、
   樋口阳一（12-21 日本宪法学者，误嚥性肺炎）。

去重：三路（slug id / 中文名 / 原名）比对 archive 2026，均为新人物。
  安雯 slug 子串误匹配 wang-wenxue 等，非同一人。
敏感人物规则：剔除林俊竹（台湾黑道角头）。其余 29 位符合纪念性收录标准。
  纳萨尔领袖 Shanti Munda、毒贩 Guy Fisher 等此前已剔除，不再纳入。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ==================== 12-21 国际人物 ====================
 dict(id='20261221-higuchi-yoichi', date='2026-12-21', name='樋口阳一', nameOrig='Higuchi Yoichi', country='日本', age=92,
   fields=['学术','社科'], identity='日本宪法学者、东北大学与东京大学名誉教授', identityCN='日本宪法学者、名誉教授',
   identityEn='Japanese constitutional law scholar, professor emeritus',
   summary='Japanese constitutional law scholar and professor emeritus, died of aspiration pneumonia at age 92.',
   summaryCN='日本宪法学学者、东北大学与东京大学名誉教授樋口阳一因误嚥性肺炎于 2026 年 12 月 21 日逝世，享年 92 岁。',
   bio='樋口阳一（Higuchi Yoichi，1934 年—2026 年 12 月 21 日），出生于仙台，日本宪法学学者，东北大学与东京大学名誉教授。\n\n他就读于仙台第一高中与东北大学，长期从事宪法学研究，是日本学界的重要学者。据中文维基百科 2026 年 12 月逝世人物列表，他因误嚥性肺炎于 12 月 21 日逝世，享年 92 岁。',
   bioEn='Higuchi Yoichi (1934 – December 21, 2026) was a Japanese constitutional law scholar and professor emeritus at Tohoku University and the University of Tokyo, born in Sendai. He died of aspiration pneumonia on December 21, 2026, at age 92.',
   facts=['职业：宪法学学者', '职务：东北大学・东京大学名誉教授', '出生地：仙台', '死因：误嚥性肺炎'],
   factsEn=['Japanese constitutional law scholar', 'Professor emeritus, Tohoku & Tokyo Universities', 'Born in Sendai', 'Died of aspiration pneumonia'],
   source='中文维基百科·2026年12月逝世人物列表／dead-people.com（2026-12-21）', causeOfDeath='误嚥性肺炎', causeCategory='疾病', wikipedia='https://zh.wikipedia.org/wiki/2026年12月逝世人物列表', level='资料汇编·媒体节选'),

 dict(id='20261221-chavalit-yongchaiyudh', date='2026-12-21', name='差瓦立·永猜裕', nameOrig='Chavalit Yongchaiyudh', country='泰国', age=95,
   fields=['军政'], identity='泰国将军、前总理', identityCN='泰国前总理、陆军总司令',
   identityEn='Thai general and former Prime Minister of Thailand',
   summary='Thai general and politician who served as Prime Minister of Thailand from 1996 to 1997, died at age 95.',
   summaryCN='泰国将军、政治人物、前总理差瓦立·永猜裕（绰号"Big Jiew"）于 2026 年 12 月 21 日逝世，享年 95 岁。',
   bio='差瓦立·永猜裕（Chavalit Yongchaiyudh，1932 年 5 月 15 日—2026 年 12 月 21 日），出生于暖武里府，泰国将军、政治人物，绰号"Big Jiew"。\n\n他长期服役于泰国陆军，曾任陆军总司令，1996 至 1997 年出任泰国第 22 任总理。据 dead-people.com，他于 12 月 21 日在朱拉隆功医院去世，死因未公开。',
   bioEn='Chavalit Yongchaiyudh (born May 15, 1932 – December 21, 2026), nicknamed "Big Jiew," was a Thai general and politician who served as the 22nd Prime Minister of Thailand from 1996 to 1997. He died on December 21, 2026, at King Chulalongkorn Memorial Hospital; his cause of death was not publicly confirmed.',
   facts=['职业：将军、政治人物', '职务：泰国第 22 任总理（1996—1997）', '绰号：Big Jiew', '享年：95 岁'],
   factsEn=['Thai general and politician', '22nd Prime Minister of Thailand', 'Nicknamed "Big Jiew"', 'Died at age 95'],
   source='dead-people.com／中文维基百科（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/chavalit-yongchaiyudh', level='资料汇编·媒体节选'),

 dict(id='20261221-yoon-dong-yoon', date='2026-12-21', name='尹东润', nameOrig='Yoon Dong-yoon', country='韩国', age=88,
   fields=['军政'], identity='韩国政治人物、前通信部长官', identityCN='韩国前通信部长官',
   identityEn='South Korean politician, former minister of communication',
   summary='South Korean politician who served as minister of communication in the 1990s, died at age 88.',
   summaryCN='韩国政治人物尹东润曾任通信部长官（1993—1994），于 2026 年 12 月 21 日逝世，享年 88 岁。',
   bio='尹东润（Yoon Dong-yoon，1938 年—2026 年 12 月 21 日），出生于釜山，韩国政治人物。\n\n他毕业于釜山高中与首尔大学，1993 至 1994 年出任韩国通信部长官。据 dead-people.com，其死讯于 12 月 21 日发布，死因未公开。',
   bioEn='Yoon Dong-yoon (1938 – December 21, 2026) was a South Korean politician born in Busan. A graduate of Busan High School and Seoul National University, he served as South Korea\'s minister of communication from 1993 to 1994. His death was announced on December 21, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：政治人物', '职务：韩国通信部长官（1993—1994）', '出生地：釜山', '享年：88 岁'],
   factsEn=['South Korean politician', 'Minister of Communication 1993–1994', 'Born in Busan', 'Died at age 88'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/', level='资料汇编·媒体节选'),

 # ==================== 12-20 国内人物 ====================
 dict(id='20261220-an-wen', date='2026-12-20', name='安雯', nameOrig='An Wen', country='中国', age=58,
   fields=['影视','文艺'], identity='中国演员、歌手，87 版《红楼梦》晴雯扮演者', identityCN='中国演员、歌手、"晴雯"扮演者',
   identityEn='Chinese actress and singer, known for portraying Qingwen in Dream of the Red Chamber',
   summary='Chinese actress and singer best known as Qingwen in the 1987 Dream of the Red Chamber, died of breast cancer at age 58.',
   summaryCN='中国演员、歌手安雯（原名张静林）因在 87 版《红楼梦》中饰演晴雯家喻户晓，因乳腺癌扩散于 2026 年 12 月 20 日逝世，享年 58 岁。',
   bio='安雯（原名张静林，1968 年 5 月 25 日—2026 年 12 月 20 日），出生于天津，中国内地女演员、歌手。\n\n她 10 岁进入中国戏曲学院，师从京剧大师张君秋，主攻青衣、刀马旦。1985 年参演《四世同堂》进入影视圈，1987 年在央视版《红楼梦》中饰演晴雯，"晴雯撕扇""病补雀金裘"成为经典片段。她也是歌手，首唱《黄土高坡》，并著有《坦荡地活》。据北京日报，她因乳腺癌扩散逝世，享年 58 岁。',
   bioEn='An Wen (born Zhang Jinglin, May 25, 1968 – December 20, 2026) was a Chinese actress and singer born in Tianjin. Trained in Peking opera under Zhang Junqiu, she became a household name as Qingwen in the 1987 TV adaptation of Dream of the Red Chamber, with scenes of Qingwen tearing a fan and mending a peacock-feather cape becoming classics. She was also the original singer of the hit song Huangtu Gaopo. She died of metastatic breast cancer at age 58.',
   facts=['职业：演员、歌手', '代表：87 版《红楼梦》晴雯、《黄土高坡》', '原名：张静林', '死因：乳腺癌扩散'],
   factsEn=['Chinese actress and singer', 'Known as Qingwen in Dream of the Red Chamber (1987)', 'Born Zhang Jinglin', 'Died of breast cancer at age 58'],
   source='北京日报／北京青年报（2026-12-20）', causeOfDeath='乳腺癌扩散', causeCategory='疾病', wikipedia='https://baike.baidu.com/item/安雯', level='媒体讣告'),

 dict(id='20261220-ying-minghong', date='2026-12-20', name='应名洪', nameOrig='Ying Minghong', country='中国', age=75,
   fields=['军政','商业'], identity='上海申通地铁集团原党委书记、董事长', identityCN='上海申通地铁集团原董事长、全国人大代表',
   identityEn='Former chairman of Shanghai Metro and National People\'s Congress deputy',
   summary='Former chairman of Shanghai Shentong Metro Group and National People\'s Congress deputy, died at age 75.',
   summaryCN='上海申通地铁集团原党委书记、董事长应名洪（第十、十一届全国人大代表）于 2026 年 12 月 20 日在上海逝世，享年 75 岁。',
   bio='应名洪（1951 年 7 月—2026 年 12 月 20 日），同济大学城市道路和桥梁专业毕业，教授级高级工程师。\n\n他曾任上海市政管理局局长，2004 年出任重组后的上海申通地铁集团党委书记、董事长，带领团队在世博会前五年多新建线路 330 公里，是上海城市轨道交通网络化建设的重要开拓者。据上海申通地铁集团讣告，他因病医治无效，于 12 月 20 日上午 6 时 02 分在上海逝世，享年 75 岁。',
   bioEn='Ying Minghong (July 1951 – December 20, 2026) was a senior engineer and former chairman of Shanghai Shentong Metro Group. A graduate of Tongji University, he led the expansion of Shanghai\'s metro network, building over 330 kilometers of new lines in the five years before the 2010 World Expo. He died in Shanghai on December 20, 2026, at age 75.',
   facts=['职业：市政工程与轨道交通专家', '职务：上海申通地铁集团原董事长', '身份：第十、十一届全国人大代表', '享年：75 岁'],
   factsEn=['Urban transit expert', 'Former chairman of Shanghai Shentong Metro', 'NPC deputy', 'Died at age 75'],
   source='上海申通地铁集团讣告／腾讯新闻（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://baike.baidu.com/item/应名洪', level='媒体讣告'),

 dict(id='20261220-hao-he', date='2026-12-20', name='郝赫', nameOrig='Hao He', country='中国', age=84,
   fields=['文艺'], identity='中国曲艺作家、沈阳评书代表性传承人', identityCN='曲艺作家、沈阳评书传承人',
   identityEn='Chinese quyi writer and inheritor of Shenyang storytelling',
   summary='Chinese quyi writer and representative inheritor of Shenyang storytelling, died at age 84.',
   summaryCN='沈阳曲艺团一级编剧、曲艺作家郝赫（沈阳评书代表性传承人）于 2026 年 12 月 20 日在沈阳逝世，享年 84 岁。',
   bio='郝赫（1942 年—2026 年 12 月 20 日），生于西河大鼓世家，中国曲艺作家、沈阳曲艺团一级编剧，非遗项目"沈阳评书"代表性传承人。\n\n他 1955 年开始学艺，1959 年沈阳曲艺团建团时成为最年轻的伴奏员，1965 年调入创作组，陆续创作八百多篇曲艺作品，出版《郝赫唱词选》，编著《杨香武三盗九龙杯》《康熙三侠》等多部长篇书曲。据中国曲艺家协会，他于 12 月 20 日 19 时 28 分在沈阳安详辞世，享年 84 岁。',
   bioEn='Hao He (1942 – December 20, 2026) was a Chinese quyi (folk performing arts) writer and a representative inheritor of Shenyang storytelling, a intangible cultural heritage. Born into a Xihe dagu family, he wrote over 800 works and authored many long-form storytelling books. He died peacefully in Shenyang on December 20, 2026, at age 84.',
   facts=['职业：曲艺作家、一级编剧', '身份：沈阳评书代表性传承人', '作品：《郝赫唱词选》《康熙三侠》', '享年：84 岁'],
   factsEn=['Chinese quyi writer', 'Inheritor of Shenyang storytelling', 'Author of Hao He Libretto Selection', 'Died at age 84'],
   source='中国曲艺家协会／腾讯新闻（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://baike.baidu.com/item/12月20日', level='媒体讣告'),

 dict(id='20261220-li-guibai', date='2026-12-20', name='李圭白', nameOrig='Li Guibai', country='中国', age=95,
   fields=['科技','学术'], identity='中国工程院院士、市政工程与水处理技术专家', identityCN='中国工程院院士、哈工大教授',
   identityEn='Chinese Academy of Engineering academician and water treatment expert',
   summary='Chinese Academy of Engineering academician and pioneer of water treatment technology, died at age 95.',
   summaryCN='中国工程院院士、哈尔滨工业大学环境学院教授李圭白因病于 2026 年 12 月 20 日在三亚逝世，享年 95 岁。',
   bio='李圭白（1931 年 9 月 25 日—2026 年 12 月 20 日），生于沈阳，原籍河南偃师，中国工程院院士、我国市政工程与水处理技术专家，哈尔滨工业大学环境学院教授。\n\n他 1955 年毕业于哈工大给水排水专业研究生班并留校任教，1995 年当选院士。他是我国地下水除铁除锰技术和高浊度水处理技术的奠基人之一，在高锰酸盐除污染、流动电流混凝控制、第三代饮用水处理技术等方面取得国际领先成果，成果纳入国家设计规范与高校教材。据哈工大讣告，他因病医治无效，于 12 月 20 日 12 时 57 分在海南三亚逝世，享年 95 岁。',
   bioEn='Li Guibai (September 25, 1931 – December 20, 2026) was a Chinese Academy of Engineering academician and a founding figure of China\'s municipal engineering and water treatment technology, professor at Harbin Institute of Technology. He pioneered groundwater iron and manganese removal and high-turbidity water treatment, with achievements incorporated into national design codes and textbooks. He died in Sanya, Hainan, on December 20, 2026, at age 95.',
   facts=['职业：水处理技术专家、教授', '荣誉：中国工程院院士（1995）', '贡献：地下水除铁除锰技术奠基人', '享年：95 岁'],
   factsEn=['Water treatment expert and professor', 'CAE academician (1995)', 'Pioneer of groundwater iron/manganese removal', 'Died at age 95'],
   source='哈尔滨工业大学讣告（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://baike.baidu.com/item/李圭白', level='官方发布·媒体节选'),

 # ==================== 12-20 国际人物（dead-people） ====================
 dict(id='20261220-frankie-valli', date='2026-12-20', name='弗兰基·瓦利', nameOrig='Frankie Valli', country='美国', age=92,
   fields=['文艺'], identity='美国歌手、The Four Seasons 主唱', identityCN='美国歌手、四季乐队主唱',
   identityEn='American singer, lead vocalist of The Four Seasons',
   summary='American singer and lead vocalist of The Four Seasons, known for "Sherry" and "December, 1963", died at age 92.',
   summaryCN='美国歌手、The Four Seasons（四季乐队）主唱弗兰基·瓦利以《Sherry》《December, 1963》等名曲闻名，于 2026 年 12 月 20 日逝世，享年 92 岁。',
   bio='弗兰基·瓦利（Frankie Valli，原名 Francesco Stephen Castelluccio，1934 年 5 月 3 日—2026 年 12 月 20 日），出生于纽瓦克，美国歌手、演员。\n\n他 1951 年开始职业生涯，作为 The Four Seasons 主唱，以强有力的高音假声（countertenor）著称，代表作包括《Sherry》《Big Girls Don\'t Cry》《December, 1963 (Oh, What a Night)》及个人单曲《Grease》。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Frankie Valli (born Francesco Stephen Castelluccio, May 3, 1934 – December 20, 2026) was an American singer born in Newark, New Jersey. Beginning his career in 1951, he became lead vocalist of The Four Seasons, renowned for his powerful countertenor falsetto on hits including "Sherry," "Big Girls Don\'t Cry" and "December, 1963 (Oh, What a Night)." His cause of death was not publicly confirmed.',
   facts=['职业：歌手、演员', '乐队：The Four Seasons 主唱', '代表作：《Sherry》《December, 1963》', '享年：92 岁'],
   factsEn=['American singer', 'Lead vocalist of The Four Seasons', 'Known for "Sherry" and "December, 1963"', 'Died at age 92'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/frankie-valli', level='资料汇编·媒体节选'),

 dict(id='20261220-lance-henriksen', date='2026-12-20', name='兰斯·亨利克森', nameOrig='Lance Henriksen', country='美国', age=86,
   fields=['影视'], identity='美国演员、画家', identityCN='美国演员（《异形》《千年》）',
   identityEn='American actor and painter',
   summary='American actor known for the Alien film series and TV series Millennium, died at age 86.',
   summaryCN='美国演员兰斯·亨利克森因在《异形》系列与电视剧《千年》中的角色闻名，于 2026 年 12 月 20 日逝世，享年 86 岁。',
   bio='兰斯·亨利克森（Lance Henriksen，1940 年 5 月 5 日—2026 年 12 月 20 日），出生于纽约市，美国演员、配音演员与画家。\n\n他 1961 年开始演艺生涯，曾在演员工作室学习，因在《异形》（Alien）中饰演人造人 Ash、在《异形 3》中饰演 Bishop，以及主演电视剧《Millennium》中的 Frank Black 而广为人知，出演影视作品逾百部。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Lance Henriksen (May 5, 1940 – December 20, 2026) was an American actor and painter born in New York City. Beginning his acting career in 1961 and trained at the Actors Studio, he was best known as the android Ash in Alien, Bishop in Aliens 3, and FBI agent Frank Black in the TV series Millennium, with over a hundred film and television credits. His cause of death was not publicly confirmed.',
   facts=['职业：演员、画家', '代表：《异形》Ash、《Millennium》', '作品：逾百部影视', '享年：86 岁'],
   factsEn=['American actor and painter', 'Known for Alien and Millennium', 'Over 100 screen credits', 'Died at age 86'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/lance-henriksen', level='资料汇编·媒体节选'),

 dict(id='20261220-solomon-snyder', date='2026-12-20', name='所罗门·斯奈德', nameOrig='Solomon H. Snyder', country='美国', age=87,
   fields=['医药','学术'], identity='美国神经科学家、约翰斯·霍普金斯大学教授', identityCN='美国神经科学家',
   identityEn='American neuroscientist at Johns Hopkins University',
   summary='American neuroscientist who made pioneering discoveries in neurotransmitters, died at age 87.',
   summaryCN='美国神经科学家所罗门·斯奈德因在神经递质领域的开创性发现闻名，于 2026 年 12 月 20 日逝世，享年 87 岁。',
   bio='所罗门·斯奈德（Solomon H. Snyder，1938 年 12 月 26 日—2026 年 12 月 20 日），出生于华盛顿特区，美国神经科学家。\n\n他先后就读于乔治城大学与约翰斯·霍普金斯大学医学院，长期在约翰斯·霍普金斯从事研究，在神经递质与药物作用机制领域做出开创性贡献，是该领域被引用最多的科学家之一。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Solomon H. Snyder (December 26, 1938 – December 20, 2026) was an American neuroscientist born in Washington, D.C. Educated at Georgetown and the Johns Hopkins University School of Medicine, he spent his career at Johns Hopkins and made pioneering discoveries in neurotransmitters and drug mechanisms, becoming one of the most cited scientists in his field. His cause of death was not publicly confirmed.',
   facts=['职业：神经科学家', '机构：约翰斯·霍普金斯大学', '贡献：神经递质研究先驱', '享年：87 岁'],
   factsEn=['American neuroscientist', 'Johns Hopkins University', 'Pioneer in neurotransmitter research', 'Died at age 87'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/solomon-h-snyder', level='资料汇编·媒体节选'),

 dict(id='20261220-thokozani-khupe', date='2026-12-20', name='托科扎尼·库佩', nameOrig='Thokozani Khupe', country='津巴布韦', age=63,
   fields=['军政'], identity='津巴布韦政治人物、前副总理、工运人士', identityCN='津巴布韦前副总理、工运领袖',
   identityEn='Zimbabwean politician, former Deputy Prime Minister and trade unionist',
   summary='Zimbabwean politician and trade unionist who served as Deputy Prime Minister, died of cancer at age 63.',
   summaryCN='津巴布韦政治人物、前副总理托科扎尼·库佩因癌症于 2026 年 12 月 20 日逝世，享年 63 岁。',
   bio='托科扎尼·库佩（Thokozani Khupe，1963 年 11 月 18 日—2026 年 12 月 20 日），出生于马科科巴，津巴布韦政治人物、工会活动家。\n\n她曾出任津巴布韦副总理，长期活跃于政坛与工会运动。据 dead-people.com，她因癌症于 12 月 20 日去世，享年 63 岁。',
   bioEn='Thokozani Khupe (November 18, 1963 – December 20, 2026) was a Zimbabwean politician and trade unionist born in Makokoba. She served as Deputy Prime Minister of Zimbabwe and was a prominent figure in the country\'s labor movement. She died of cancer on December 20, 2026, at age 63.',
   facts=['职业：政治人物、工运人士', '职务：津巴布韦前副总理', '出生地：马科科巴', '死因：癌症'],
   factsEn=['Zimbabwean politician and trade unionist', 'Former Deputy Prime Minister', 'Born in Makokoba', 'Died of cancer at age 63'],
   source='dead-people.com（2026-12-20）', causeOfDeath='癌症', causeCategory='疾病', wikipedia='https://www.dead-people.com/thokozani-khupe', level='资料汇编·媒体节选'),

 dict(id='20261220-socorro-ramos', date='2026-12-20', name='索科罗·拉莫斯', nameOrig='Socorro Ramos', country='菲律宾', age=103,
   fields=['商业'], identity='菲律宾女商人、National Book Store 联合创始人', identityCN='菲律宾书业企业家',
   identityEn='Filipina businesswoman, co-founder of National Book Store',
   summary='Filipina businesswoman and co-founder of National Book Store, died at age 103.',
   summaryCN='菲律宾女商人、National Book Store 联合创始人索科罗·拉莫斯于 2026 年 12 月 20 日逝世，享年 103 岁。',
   bio='索科罗·拉莫斯（Socorro Ramos，1923 年 9 月 23 日—2026 年 12 月 20 日），出生于拉古纳省圣克鲁斯，菲律宾女商人、书商。\n\n她成长于经商家庭，与家人共同创立菲律宾最大的连锁书店 National Book Store，被誉为菲律宾书业的重要企业家。据 dead-people.com，她于 12 月 20 日去世，享年 103 岁。',
   bioEn='Socorro Ramos (September 23, 1923 – December 20, 2026) was a Filipina businesswoman and bookseller born in Santa Cruz, Laguna. Raised in a merchant family, she co-founded National Book Store, the Philippines\' largest bookstore chain. She died on December 20, 2026, at age 103.',
   facts=['职业：企业家、书商', '企业：National Book Store 联合创始人', '出生地：菲律宾拉古纳', '享年：103 岁'],
   factsEn=['Filipina businesswoman', 'Co-founder of National Book Store', 'Born in Laguna', 'Died at age 103'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/socorro-ramos', level='资料汇编·媒体节选'),

 dict(id='20261220-kazem-al-haeri', date='2026-12-20', name='卡齐姆·哈伊里', nameOrig='Kazem al-Haeri', country='伊拉克', age=88,
   fields=['宗教'], identity='伊拉克什叶派大阿亚图拉、神学家', identityCN='什叶派大阿亚图拉、宗教权威',
   identityEn='Iraqi-Iranian ayatollah and Shia cleric',
   summary='Iraqi-Iranian ayatollah and Twelver Shia religious authority, died in Qom at age 88.',
   summaryCN='伊拉克裔伊朗什叶派大阿亚图拉卡齐姆·哈伊里于 2026 年 12 月 20 日在库姆逝世，享年 88 岁。',
   bio='卡齐姆·哈伊里（Kazem al-Haeri，1938 年—2026 年 12 月 20 日），出生于卡尔巴拉，伊拉克裔伊朗什叶派大阿亚图拉、神学家。\n\n他曾在纳杰夫神学院学习，后在伊拉克参与宗教与政治生活，是十二伊玛目派的重要宗教权威。据 dead-people.com，他于 12 月 20 日在伊朗库姆去世，死因未公开。',
   bioEn='Kazem al-Haeri (1938 – December 20, 2026) was an Iraqi-Iranian ayatollah and Twelver Shia theologian born in Karbala. Educated at the Najaf seminary, he was a prominent religious authority. He died in Qom, Iran, on December 20, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：大阿亚图拉、神学家', '出生地：卡尔巴拉', '逝世地：伊朗库姆', '享年：88 岁'],
   factsEn=['Iraqi-Iranian ayatollah', 'Born in Karbala', 'Died in Qom', 'Died at age 88'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/kazem-al-haeri', level='资料汇编·媒体节选'),

 dict(id='20261220-psarantonis', date='2026-12-20', name='普萨兰多尼斯', nameOrig='Psarantonis', country='希腊', age=89,
   fields=['文艺'], identity='希腊音乐家、作曲家、里拉琴演奏家', identityCN='希腊克里特民谣音乐家',
   identityEn='Greek composer, singer and Cretan lyra player',
   summary='Greek composer, singer and Cretan lyra virtuoso, died at age 89.',
   summaryCN='希腊作曲家、歌手、克里特里拉琴演奏家普萨兰多尼斯（本名 Antonios Xylouris）于 2026 年 12 月 20 日逝世，享年 89 岁。',
   bio='普萨兰多尼斯（Psarantonis，本名 Antonios "Antonis" Xylouris，1937 年 9 月 6 日—2026 年 12 月 20 日），出生于阿诺吉亚，希腊作曲家、歌手与克里特里拉琴（lyra）演奏家。\n\n他 1961 年开始职业生涯，以独特嗓音与里拉琴演奏风格闻名，是克里特传统音乐的重要代表。据 dead-people.com，他于 12 月 20 日在阿诺吉亚去世，死因未公开。',
   bioEn='Psarantonis (born Antonios "Antonis" Xylouris, September 6, 1937 – December 20, 2026) was a Greek composer, singer and Cretan lyra virtuoso born in Anogia. Beginning his career in 1961, he was renowned for his distinctive voice and lyra style, a key figure in Cretan traditional music. He died on December 20, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：作曲家、歌手、里拉琴演奏家', '本名：Antonios Xylouris', '出生地：克里特阿诺吉亚', '享年：89 岁'],
   factsEn=['Greek composer and lyra player', 'Born Antonios Xylouris', 'From Anogia, Crete', 'Died at age 89'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/psarantonis', level='资料汇编·媒体节选'),

 dict(id='20261220-daniel-jenky', date='2026-12-20', name='丹尼尔·詹基', nameOrig='Daniel R. Jenky', country='美国', age=79,
   fields=['宗教'], identity='美国罗马天主教主教、皮奥里亚教区主教', identityCN='美国天主教主教',
   identityEn='American Roman Catholic bishop of Peoria',
   summary='American Roman Catholic bishop who served as bishop of Peoria, died at age 79.',
   summaryCN='美国罗马天主教主教丹尼尔·詹基曾任皮奥里亚教区主教，于 2026 年 12 月 20 日逝世，享年 79 岁。',
   bio='丹尼尔·詹基（Daniel R. Jenky，1947 年 3 月 3 日—2026 年 12 月 20 日），出生于芝加哥，美国罗马天主教高级教士。\n\n他曾任韦恩堡—南本德教区辅理主教与皮奥里亚教区主教。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Daniel R. Jenky (March 3, 1947 – December 20, 2026) was an American Roman Catholic prelate born in Chicago. He served as auxiliary bishop of Fort Wayne–South Bend and as bishop of Peoria. His cause of death was not publicly confirmed.',
   facts=['职业：天主教主教', '职务：皮奥里亚教区主教', '出生地：芝加哥', '享年：79 岁'],
   factsEn=['Roman Catholic bishop', 'Bishop of Peoria', 'Born in Chicago', 'Died at age 79'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/daniel-r-jenky', level='资料汇编·媒体节选'),

 dict(id='20261220-jacques-peyrat', date='2026-12-20', name='雅克·佩拉', nameOrig='Jacques Peyrat', country='法国', age=95,
   fields=['军政'], identity='法国政治人物、参议员、尼斯市长', identityCN='法国前参议员、尼斯市长',
   identityEn='French politician, senator and former mayor of Nice',
   summary='French politician, senator and former mayor of Nice, died at age 95.',
   summaryCN='法国政治人物、参议员、前尼斯市长雅克·佩拉于 2026 年 12 月 20 日在尼斯逝世，享年 95 岁。',
   bio='雅克·佩拉（Jacques Peyrat，1931 年 10 月 18 日—2026 年 12 月 20 日），出生于贝尔福，法国政治人物、律师。\n\n他曾在尼斯学习法律与文学，后进入政界，曾任法国参议员与尼斯市长。据 dead-people.com，他于 12 月 20 日在尼斯去世，死因未公开。',
   bioEn='Jacques Peyrat (October 18, 1931 – December 20, 2026) was a French politician and lawyer born in Belfort. Educated in Nice, he served as a French senator and mayor of Nice. He died in Nice on December 20, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：政治人物、律师', '职务：法国参议员、尼斯市长', '出生地：贝尔福', '享年：95 岁'],
   factsEn=['French politician and lawyer', 'Senator and mayor of Nice', 'Born in Belfort', 'Died at age 95'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/jacques-peyrat', level='资料汇编·媒体节选'),

 dict(id='20261220-ioannis-loverdos', date='2026-12-20', name='约安尼斯·洛夫多斯', nameOrig='Ioannis Loverdos', country='希腊', age=67,
   fields=['军政','传媒'], identity='希腊记者、政治人物、前外交部副部长', identityCN='希腊前外交部副部长',
   identityEn='Greek journalist and politician, former deputy foreign minister',
   summary='Greek journalist and politician who served as deputy foreign minister, died of cardiac arrest at age 67.',
   summaryCN='希腊记者、政治人物、前外交部副部长约安尼斯·洛夫多斯因心脏骤停于 2026 年 12 月 20 日在雅典逝世，享年 67 岁。',
   bio='约安尼斯·洛夫多斯（Ioannis Loverdos，1959 年 4 月 10 日—2026 年 12 月 20 日），出生于维罗纳斯，希腊记者、政治人物。\n\n他 2019 年起任希腊议会议员，2025 年 3 月起任外交部副部长。据 dead-people.com，他因心脏骤停于 12 月 20 日在雅典去世，享年 67 岁。',
   bioEn='Ioannis Loverdos (April 10, 1959 – December 20, 2026) was a Greek journalist and politician born in Vyronas. He served as a member of parliament from 2019 and as deputy foreign minister from March 2025. He died of cardiac arrest in Athens on December 20, 2026, at age 67.',
   facts=['职业：记者、政治人物', '职务：希腊前外交部副部长', '出生地：雅典维罗纳斯', '死因：心脏骤停'],
   factsEn=['Greek journalist and politician', 'Former deputy foreign minister', 'Born in Vyronas', 'Died of cardiac arrest'],
   source='dead-people.com（2026-12-20）', causeOfDeath='心脏骤停', causeCategory='疾病', wikipedia='https://www.dead-people.com/ioannis-loverdos', level='资料汇编·媒体节选'),

 dict(id='20261220-eneida-de-leon', date='2026-12-20', name='埃内达·德莱昂', nameOrig='Eneida de León', country='乌拉圭', age=83,
   fields=['军政'], identity='乌拉圭建筑师、前住房部长', identityCN='乌拉圭前住房部长、建筑师',
   identityEn='Uruguayan architect and former housing minister',
   summary='Uruguayan architect and politician who served as housing minister, died at age 83.',
   summaryCN='乌拉圭建筑师、政治人物、前住房部长埃内达·德莱昂于 2026 年 12 月 20 日逝世，享年 83 岁。',
   bio='埃内达·德莱昂（Eneida de León，1943 年—2026 年 12 月 20 日），出生于塔拉，乌拉圭建筑师、政治人物，广泛阵线（Broad Front）成员。\n\n她曾任乌拉圭住房部长。据 dead-people.com，她于 12 月 20 日去世，死因未公开。',
   bioEn='Eneida de León (1943 – December 20, 2026) was a Uruguayan architect and politician born in Tala, a member of the Broad Front coalition. She served as Uruguay\'s housing minister. Her cause of death was not publicly confirmed.',
   facts=['职业：建筑师、政治人物', '职务：乌拉圭前住房部长', '政党：广泛阵线', '享年：83 岁'],
   factsEn=['Uruguayan architect and politician', 'Former housing minister', 'Broad Front member', 'Died at age 83'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/eneida-de-leon', level='资料汇编·媒体节选'),

 dict(id='20261220-nicolae-alexei', date='2026-12-20', name='尼古拉·阿列克谢', nameOrig='Nicolae Alexei', country='摩尔多瓦', age=78,
   fields=['军政'], identity='摩尔多瓦将军、政治人物、独立宣言签署者', identityCN='摩尔多瓦将军、独立宣言签署者',
   identityEn='Moldovan general and politician, signatory of independence declaration',
   summary='Moldovan general and politician, a signatory of the independence declaration, died by suicide at age 78.',
   summaryCN='摩尔多瓦将军、政治人物、独立宣言签署者尼古拉·阿列克谢于 2026 年 12 月 20 日自杀身亡，享年 78 岁。',
   bio='尼古拉·阿列克谢（Nicolae Alexei，1948 年 8 月 9 日—2026 年 12 月 20 日），出生于雷恰，摩尔多瓦将军与政治人物，是摩尔多瓦独立宣言签署者之一。据 dead-people.com，他于 12 月 20 日自杀身亡，享年 78 岁。',
   bioEn='Nicolae Alexei (August 9, 1948 – December 20, 2026) was a Moldovan general and politician born in Recea, one of the signatories of Moldova\'s declaration of independence. He died by suicide on December 20, 2026, at age 78.',
   facts=['职业：将军、政治人物', '身份：摩尔多瓦独立宣言签署者', '出生地：雷恰', '死因：自杀'],
   factsEn=['Moldovan general and politician', 'Signatory of independence declaration', 'Born in Recea', 'Died by suicide'],
   source='dead-people.com（2026-12-20）', causeOfDeath='自杀', causeCategory='其他', wikipedia='https://www.dead-people.com/nicolae-alexei', level='资料汇编·媒体节选'),

 dict(id='20261220-petr-novacek', date='2026-12-20', name='彼得·诺瓦切克', nameOrig='Petr Nováček', country='捷克', age=80,
   fields=['社科','传媒'], identity='捷克历史学家、政治评论员', identityCN='捷克历史学家、政治评论员',
   identityEn='Czech historian and political commentator',
   summary='Czech historian and political commentator, died at age 80.',
   summaryCN='捷克历史学家、政治评论员彼得·诺瓦切克于 2026 年 12 月 20 日逝世，享年 80 岁。',
   bio='彼得·诺瓦切克（Petr Nováček，1946 年 7 月 15 日—2026 年 12 月 20 日），出生于大舍诺夫，捷克历史学家与政治评论员。\n\n他曾在查理大学学习历史，后进入新闻界工作。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Petr Nováček (July 15, 1946 – December 20, 2026) was a Czech historian and political commentator born in Velký Šenov. He studied history at Charles University and later worked in journalism. His cause of death was not publicly confirmed.',
   facts=['职业：历史学家、政治评论员', '教育：查理大学', '出生地：大舍诺夫', '享年：80 岁'],
   factsEn=['Czech historian and commentator', 'Charles University', 'Born in Velký Šenov', 'Died at age 80'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/petr-novacek', level='资料汇编·媒体节选'),

 dict(id='20261220-bobby-barth', date='2026-12-20', name='鲍比·巴思', nameOrig='Bobby Barth', country='美国', age=74,
   fields=['文艺'], identity='美国音乐人、歌手兼词曲作者', identityCN='美国摇滚音乐人',
   identityEn='American singer-songwriter and musician',
   summary='American singer-songwriter associated with the band Blackfoot, died at age 74.',
   summaryCN='美国音乐人、歌手兼词曲作者鲍比·巴思（曾效力 Blackfoot 乐队）于 2026 年 12 月 20 日逝世，享年 74 岁。',
   bio='鲍比·巴思（Bobby Barth，1952 年 12 月 5 日—2026 年 12 月 20 日），出生于堪萨斯州科菲维尔，美国歌手兼词曲作者。\n\n他 1969 年开始音乐生涯，最初打鼓后转吉他，曾与南方摇滚乐队 Blackfoot 合作。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Bobby Barth (December 5, 1952 – December 20, 2026) was an American singer-songwriter born in Coffeyville, Kansas. Beginning his musical career in 1969 as a drummer before switching to guitar, he was associated with the Southern rock band Blackfoot. His cause of death was not publicly confirmed.',
   facts=['职业：歌手、词曲作者', '乐队：Blackfoot', '出生地：堪萨斯州', '享年：74 岁'],
   factsEn=['American singer-songwriter', 'Associated with Blackfoot', 'Born in Kansas', 'Died at age 74'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/bobby-barth', level='资料汇编·媒体节选'),

 dict(id='20261220-joseph-azar', date='2026-12-20', name='约瑟夫·阿扎尔', nameOrig='Joseph Azar', country='黎巴嫩', age=83,
   fields=['文艺'], identity='黎巴嫩歌手、表演者', identityCN='黎巴嫩歌手、演员',
   identityEn='Lebanese singer and performer',
   summary='Lebanese singer and performer, died at age 83.',
   summaryCN='黎巴嫩歌手、表演者约瑟夫·阿扎尔于 2026 年 12 月 20 日逝世，享年 83 岁。',
   bio='约瑟夫·阿扎尔（Joseph Azar，1942 年—2026 年 12 月 20 日），出生于杰津，黎巴嫩歌手与表演者。\n\n他受父亲影响早年便开始歌唱，是四个儿子中最小的一个，长期活跃于黎巴嫩演艺界。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Joseph Azar (1942 – December 20, 2026) was a Lebanese singer and performer born in Jezzine. Influenced by his father, he began singing at a young age and remained active in Lebanon\'s entertainment scene. His cause of death was not publicly confirmed.',
   facts=['职业：歌手、表演者', '出生地：黎巴嫩杰津', '享年：83 岁'],
   factsEn=['Lebanese singer and performer', 'Born in Jezzine', 'Died at age 83'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/joseph-azar', level='资料汇编·媒体节选'),

 dict(id='20261220-ralphe-armstrong', date='2026-12-20', name='拉尔夫·阿姆斯特朗', nameOrig='Ralphe Armstrong', country='美国', age=70,
   fields=['文艺'], identity='美国爵士融合与 R&B 贝斯手', identityCN='美国爵士贝斯手',
   identityEn='American jazz-fusion and R&B bassist',
   summary='American jazz-fusion and R&B bassist who worked with Mahavishnu Orchestra and Aretha Franklin, died at age 70.',
   summaryCN='美国爵士融合与 R&B 贝斯手拉尔夫·阿姆斯特朗曾与 Mahavishnu Orchestra、Aretha Franklin 合作，于 2026 年 12 月 20 日逝世，享年 70 岁。',
   bio='拉尔夫·阿姆斯特朗（Ralphe Armstrong，1956 年 5 月 17 日—2026 年 12 月 20 日），出生于底特律，美国爵士融合与 R&B 贝斯手。\n\n他曾与 Mahavishnu Orchestra、Jean-Luc Ponty 及 Aretha Franklin 等音乐人合作。据 dead-people.com，他于 12 月 20 日去世，死因未公开。',
   bioEn='Ralphe Armstrong (May 17, 1956 – December 20, 2026) was an American jazz-fusion and R&B bassist born in Detroit. He collaborated with the Mahavishnu Orchestra, Jean-Luc Ponty and Aretha Franklin. His cause of death was not publicly confirmed.',
   facts=['职业：爵士贝斯手', '合作：Mahavishnu Orchestra、Aretha Franklin', '出生地：底特律', '享年：70 岁'],
   factsEn=['American jazz-fusion bassist', 'Worked with Mahavishnu Orchestra', 'Born in Detroit', 'Died at age 70'],
   source='dead-people.com（2026-12-20）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ralphe-armstrong', level='资料汇编·媒体节选'),

 # ==================== 12-19 补充（dead-people / 维基） ====================
 dict(id='20261219-peter-assmann', date='2026-12-19', name='彼得·阿斯曼', nameOrig='Peter Assmann', country='奥地利', age=63,
   fields=['文艺'], identity='奥地利艺术史学家、作家、策展人', identityCN='奥地利艺术史学家、作家',
   identityEn='Austrian art historian, writer and curator',
   summary='Austrian art historian, writer and curator, died in Linz at age 63.',
   summaryCN='奥地利艺术史学家、作家、策展人彼得·阿斯曼于 2026 年 12 月 19 日在林茨逝世，享年 63 岁。',
   bio='彼得·阿斯曼（Peter Assmann，1963 年 8 月 28 日—2026 年 12 月 19 日），出生于蒂罗尔州扎姆斯，奥地利艺术史学家、作家、画家与策展人。\n\n他曾在因斯布鲁克大学学习艺术史、历史与德国研究，长期活跃于奥地利文化界。据 dead-people.com，他于 12 月 19 日在林茨去世，死因未公开。',
   bioEn='Peter Assmann (August 28, 1963 – December 19, 2026) was an Austrian art historian, writer, painter and curator born in Zams, Tyrol. He studied art history at the University of Innsbruck and was active in Austria\'s cultural scene. He died in Linz on December 19, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：艺术史学家、作家、策展人', '教育：因斯布鲁克大学', '逝世地：林茨', '享年：63 岁'],
   factsEn=['Austrian art historian and writer', 'University of Innsbruck', 'Died in Linz', 'Died at age 63'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/peter-assmann', level='资料汇编·媒体节选'),

 dict(id='20261219-gilbert-padilla', date='2026-12-19', name='吉尔伯特·帕迪利亚', nameOrig='Gilbert Padilla', country='美国', age=98,
   fields=['军政'], identity='美国劳工领袖、民权活动家', identityCN='美国劳工领袖、民权活动家',
   identityEn='American labor leader and civil rights activist',
   summary='American labor leader and civil rights activist, died of complications of dementia at age 98.',
   summaryCN='美国劳工领袖、民权活动家吉尔伯特·帕迪利亚因痴呆并发症于 2026 年 12 月 19 日逝世，享年 98 岁。',
   bio='吉尔伯特·帕迪利亚（Gilbert Padilla，1927 年—2026 年 12 月 19 日），出生于加州洛斯巴诺斯，美国劳工领袖与民权活动家。\n\n他在劳工营地长大，长期投身工会运动与民权事业。据 dead-people.com，他因痴呆并发症于 12 月 19 日去世，享年 98 岁。',
   bioEn='Gilbert Padilla (1927 – December 19, 2026) was an American labor leader and civil rights activist born in Los Banos, California. Raised in labor camps, he dedicated his life to the union movement and civil rights. He died of complications of dementia on December 19, 2026, at age 98.',
   facts=['职业：劳工领袖、民权活动家', '出生地：加州洛斯巴诺斯', '死因：痴呆并发症', '享年：98 岁'],
   factsEn=['American labor leader and civil rights activist', 'Born in Los Banos, California', 'Died of dementia complications', 'Died at age 98'],
   source='dead-people.com（2026-12-19）', causeOfDeath='痴呆并发症', causeCategory='疾病', wikipedia='https://www.dead-people.com/gilbert-padilla', level='资料汇编·媒体节选'),

 dict(id='20261219-mykhailo-popov', date='2026-12-19', name='米哈伊洛·波波夫', nameOrig='Mykhailo Popov', country='乌克兰', age=41,
   fields=['体育'], identity='乌克兰残奥乒乓球运动员', identityCN='乌克兰残奥乒乓球运动员',
   identityEn='Ukrainian para table tennis player',
   summary='Ukrainian para table tennis player and international master of sport, died at age 41.',
   summaryCN='乌克兰残奥乒乓球运动员、国际级运动大师米哈伊洛·波波夫于 2026 年 12 月 19 日逝世，享年 41 岁。',
   bio='米哈伊洛·波波夫（Mykhailo Popov，1985 年—2026 年 12 月 19 日），乌克兰残奥乒乓球运动员、乌克兰国际级运动大师。\n\n他曾在残奥会、世锦赛、欧锦赛及多项国际赛事中获奖。据 dead-people.com，其死讯于 12 月 19 日发布，死因未公开。',
   bioEn='Mykhailo Popov (1985 – December 19, 2026) was a Ukrainian para table tennis player and International Master of Sport of Ukraine. He won medals at the Paralympics, world and European championships and various international events. His death was announced on December 19, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：残奥乒乓球运动员', '荣誉：乌克兰国际级运动大师', '参赛：残奥会、世锦赛、欧锦赛', '享年：41 岁'],
   factsEn=['Ukrainian para table tennis player', 'International Master of Sport', 'Paralympic and world medalist', 'Died at age 41'],
   source='dead-people.com（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/popov-mikhailo-oleksandrovich', level='资料汇编·媒体节选'),

 dict(id='20261219-pam-kilborn-ryan', date='2026-12-19', name='帕姆·基尔伯恩·瑞安', nameOrig='Pam Kilborn Ryan', country='澳大利亚', age=87,
   fields=['体育'], identity='澳大利亚跨栏运动员、教练', identityCN='澳大利亚跨栏运动员、教练',
   identityEn='Australian hurdler and coach',
   summary='Australian hurdler and coach, died at age 87.',
   summaryCN='澳大利亚跨栏运动员、教练帕姆·基尔伯恩·瑞安于 2026 年 12 月 19 日逝世，享年 87 岁。',
   bio='帕姆·基尔伯恩·瑞安（Pam Kilborn Ryan，1939 年—2026 年 12 月 19 日），澳大利亚跨栏运动员与教练。据中文维基百科 2026 年 12 月逝世人物列表，其死讯于 12 月 19 日发布，享年 87 岁。',
   bioEn='Pam Kilborn Ryan (1939 – December 19, 2026) was an Australian hurdler and coach. Her death was announced on December 19, 2026, at age 87.',
   facts=['职业：跨栏运动员、教练', '国籍：澳大利亚', '享年：87 岁'],
   factsEn=['Australian hurdler and coach', 'Died at age 87'],
   source='中文维基百科·2026年12月逝世人物列表（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://zh.wikipedia.org/wiki/2026年12月逝世人物列表', level='资料汇编·媒体节选'),

 dict(id='20261219-antti-niemi', date='2026-12-19', name='安蒂·涅米', nameOrig='Antti Niemi', country='芬兰', age=43,
   fields=['体育'], identity='芬兰冰球守门员', identityCN='芬兰冰球守门员',
   identityEn='Finnish ice hockey goaltender',
   summary='Finnish ice hockey goaltender, died at age 43.',
   summaryCN='芬兰冰球守门员安蒂·涅米于 2026 年 12 月 19 日在万塔逝世，享年 43 岁。',
   bio='安蒂·涅米（Antti Niemi，1983 年 8 月 29 日—2026 年 12 月 19 日），出生于万塔，芬兰冰球守门员。据 dead-people.com，他于 12 月 19 日在万塔去世，死因未公开。',
   bioEn='Antti Niemi (August 29, 1983 – December 19, 2026) was a Finnish ice hockey goaltender born in Vantaa. He died in Vantaa on December 19, 2026; his cause of death was not publicly confirmed.',
   facts=['职业：冰球守门员', '出生地：芬兰万塔', '享年：43 岁'],
   factsEn=['Finnish ice hockey goaltender', 'Born in Vantaa', 'Died at age 43'],
   source='dead-people.com／中文维基百科（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/antti-niemi-ice-hockey', level='资料汇编·媒体节选'),

 dict(id='20261219-sergey-balandin', date='2026-12-19', name='谢尔盖·巴兰金', nameOrig='Sergey Balandin', country='俄罗斯', age=44,
   fields=['体育','军政'], identity='俄罗斯冬季两项运动员、教练', identityCN='俄罗斯冬季两项世界冠军',
   identityEn='Russian biathlete and coach, world and European champion',
   summary='Russian biathlete and coach, world and European champion, died at age 44.',
   summaryCN='俄罗斯冬季两项运动员、教练谢尔盖·巴兰金（世界冠军、欧洲冠军）于 2026 年 12 月 19 日逝世，享年 44 岁。',
   bio='谢尔盖·巴兰金（Sergey Balandin，1982 年 7 月 11 日—2026 年 12 月 19 日），出生于摩尔曼斯克，俄罗斯冬季两项运动员与教练，曾获世界冠军与欧洲冠军。据 dead-people.com，其死讯于 12 月 19 日发布，享年 44 岁。',
   bioEn='Sergey Balandin (July 11, 1982 – December 19, 2026) was a Russian biathlete and coach born in Murmansk, a world champion and European champion. His death was announced on December 19, 2026, at age 44.',
   facts=['职业：冬季两项运动员、教练', '荣誉：世界冠军、欧洲冠军', '出生地：摩尔曼斯克', '享年：44 岁'],
   factsEn=['Russian biathlete and coach', 'World and European champion', 'Born in Murmansk', 'Died at age 44'],
   source='dead-people.com／中文维基百科（2026-12-19）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/balandin-sergei-aleksandrovich', level='资料汇编·媒体节选'),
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
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-daily1221-' + ts))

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
        '// 2026 年逝世人物（12-21 增量更新；按日期降序）\n'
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
