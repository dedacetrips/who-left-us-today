#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 12-22/12-21/12-20 近期过世人物 19 位及讣告。

来源：中文网络媒体讣告（央视新闻、宁夏音乐家协会、南开大学、东北师大、每日经济新闻、
      极目新闻等）+ dead-people.com 详情页（抓取于 2026-12-22）。
三路去重（slug/中文名/英文名）确认 19 位均为本站新人物。
国内 6 位：王雨蓬、徐曼、邓星明、温金珂、曲秉春、何亚峰。
国际 13 位：Tri Tharyat、Samanta Bardini、Pari Amir Hamze、Paulo Amaral Vasconcelos、
  Oleksandr Lysenko、Nariman Abdul Karim、Mohamed Mounir、Yaroslav Kikot、
  Jack Bicknell、Ian Ure、Kim Il-ju、Carlo Scognamiglio、Andrew Cowan。
全部为正常公众人物（政治、体育、艺术、学术、传媒、企业），符合纪念性收录标准。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 # ==================== 12-22 国际 ====================
 dict(id='20261222-tri-tharyat', date='2026-12-22', name='特里·塔里亚特', nameOrig='Tri Tharyat', country='印度尼西亚', age=60,
   fields=['军政'], identity='印度尼西亚外交官、前驻欧盟大使', identityCN='印尼前驻欧盟大使',
   identityEn='Indonesian diplomat, former ambassador to the EU',
   summary='Indonesian diplomat, former ambassador to the European Union, died at age 60.',
   summaryCN='印度尼西亚外交官、前驻欧盟大使特里·塔里亚特于 2026 年 12 月 22 日逝世，享年 60 岁。',
   bio='特里·塔里亚特（Tri Tharyat，1966 年—2026 年 12 月 22 日），印度尼西亚外交官，曾任印度尼西亚驻欧盟大使。\n\n他长期服务于印尼外交部，从事对外事务与外交谈判工作。据 dead-people.com，其死讯于 12 月 22 日发布，享年 60 岁，死因未公开。',
   bioEn='Tri Tharyat (1966 – December 22, 2026) was an Indonesian diplomat who served as Indonesia\'s ambassador to the European Union. He spent his career in the Indonesian foreign service. His death was announced on December 22, 2026, at age 60; his cause of death was not publicly confirmed.',
   facts=['职业：外交官', '职务：前驻欧盟大使', '国籍：印度尼西亚', '享年：60 岁'],
   factsEn=['Indonesian diplomat', 'Former ambassador to the EU', 'Died at age 60'],
   source='dead-people.com（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/tri-tharyat', level='资料汇编·媒体节选'),

 # ==================== 12-21 国内 ====================
 dict(id='20261221-wang-yupeng', date='2026-12-21', name='王雨蓬', nameOrig='Wang Yupeng', country='中国', age=78,
   fields=['科技'], identity='龙源技术创始人、上市公司老领导', identityCN='龙源技术创始人',
   identityEn='Founder of Longyuan Technology',
   summary='Founder of listed company Longyuan Technology, died at age 78.',
   summaryCN='龙源技术创始人、公司老领导王雨蓬于 2026 年 12 月 21 日在北京逝世，享年 78 岁。',
   bio='王雨蓬（1948 年—2026 年 12 月 21 日），龙源技术（300105）创始人、公司老领导。\n\n龙源技术成立于 1998 年，隶属于国家能源集团，2010 年在深交所创业板上市，是专注低碳节能与综合能源技术研发的国家高新技术企业、国家级专精特新“小巨人”。据公司 12 月 22 日发布的讣告，王雨蓬因病于 12 月 21 日上午十时许在北京逝世，享年 78 岁。',
   bioEn='Wang Yupeng (1948 – December 21, 2026) was the founder of Longyuan Technology (Shenzhen: 300105), a low-carbon energy technology company under China Energy Engineering Group. According to an obituary released by the company, he died of illness in Beijing on the morning of December 21, 2026, at age 78.',
   facts=['职业：企业家', '身份：龙源技术创始人', '享年：78 岁', '逝世地：北京'],
   factsEn=['Chinese entrepreneur', 'Founder of Longyuan Technology', 'Died at age 78 in Beijing'],
   source='每日经济新闻·龙源技术讣告（2026-12-22）', causeOfDeath='因病', causeCategory='疾病', wikipedia='', level='官方发布·媒体节选'),

 dict(id='20261221-deng-xingming', date='2026-12-21', name='邓星明', nameOrig='Deng Xingming', country='中国', age=60,
   fields=['文艺'], identity='一级演员、民族男高音歌唱家', identityCN='民族男高音歌唱家',
   identityEn='Chinese tenor singer and first-class actor',
   summary='Chinese folk tenor singer, first-class actor known as the "Western Song King", died at age 60.',
   summaryCN='一级演员、民族男高音歌唱家邓星明于 2026 年 12 月 21 日在银川逝世，享年 60 岁，被观众誉为“西部歌王”。',
   bio='邓星明（1966 年—2026 年 12 月 21 日），中国共产党党员，一级演员、民族男高音歌唱家，中国音乐家协会会员、宁夏音乐家协会理事、声乐专业委员会副主任。\n\n他长期从事民族声乐演唱与舞台表演，曾获中央电视台全国青年歌手电视大奖赛民族唱法优秀奖、中国西部民歌（花儿）歌会金奖，代表作有《牧羊哥哥上了山》《羊皮筏子打浪的桨》《水墨中国》，被观众誉为“西部歌王”。据宁夏音乐家协会讣告，他因病医治无效于 12 月 21 日凌晨 1 时在银川逝世。',
   bioEn='Deng Xingming (1966 – December 21, 2026) was a Chinese folk tenor and first-class actor, known as the "Western Song King." A member of the Chinese Musicians Association, he won national singing awards and was famous for songs such as Muyang Gege Shanglai Shan. He died of illness in Yinchuan on December 21, 2026, at age 60.',
   facts=['职业：民族男高音歌唱家', '职称：一级演员', '荣誉：西部歌王', '享年：60 岁'],
   factsEn=['Chinese folk tenor', 'First-class actor', 'Known as the "Western Song King"', 'Died at age 60'],
   source='宁夏音乐家协会讣告·腾讯新闻（2026-12-21）', causeOfDeath='因病', causeCategory='疾病', wikipedia='', level='官方发布·媒体节选'),

 dict(id='20261221-wen-jinke', date='2026-12-21', name='温金珂', nameOrig='Wen Jinke', country='中国', age=96,
   fields=['科技'], identity='南开大学物理科学学院教授、晶体物理专家', identityCN='南开大学物理教授',
   identityEn='Professor of physics at Nankai University',
   summary='Professor of physics at Nankai University, died at age 96.',
   summaryCN='南开大学物理科学学院教授温金珂于 2026 年 12 月 21 日逝世，享年 96 岁。',
   bio='温金珂（1930 年—2026 年 12 月 21 日），女，南开大学物理学院（原物理系）教授、中共党员。\n\n1952 年毕业于天津大学冶金系物理冶金专业，曾在北京钢铁学院任教，1957 年调入南开大学，1990 年晋升教授。她长期从事晶体物理与材料物理领域的教学、科研及研究生培养，承担国家级科研项目 6 项，发表论文 20 余篇，研究成果曾获国家教委科技进步二等奖等。据南开大学物理科学学院讣告，她于 12 月 21 日 7 时 4 分逝世。',
   bioEn='Wen Jinke (1930 – December 21, 2026) was a professor of physics at Nankai University specializing in crystal physics and materials physics. A graduate of Tianjin University, she joined Nankai in 1957 and published over 20 papers. She died on December 21, 2026, at age 96.',
   facts=['职业：大学教授', '专业：晶体物理、材料物理', '单位：南开大学', '享年：96 岁'],
   factsEn=['Professor of physics', 'Crystal and materials physics', 'Nankai University', 'Died at age 96'],
   source='南开大学物理科学学院讣告（2026-12-22）', causeOfDeath='', causeCategory='', wikipedia='', level='官方发布·媒体节选'),

 # ==================== 12-20 国内 ====================
 dict(id='20261220-qu-bingchun', date='2026-12-20', name='曲秉春', nameOrig='Qu Bingchun', country='中国', age=51,
   fields=['教育'], identity='东北师范大学经济与管理学院副院长、教授', identityCN='东北师大经管学院副院长',
   identityEn='Professor and vice dean at Northeast Normal University',
   summary='Professor and vice dean at Northeast Normal University, died at age 51.',
   summaryCN='东北师范大学经济与管理学院副院长、教授曲秉春于 2026 年 12 月 20 日在长春逝世，享年 51 岁。',
   bio='曲秉春（1975 年—2026 年 12 月 20 日），东北师范大学经济与管理学院副院长、教授。\n\n1995 年考入东北师范大学，本科毕业后在该校攻读硕士、博士学位，2002 年留校工作，从教二十多年，历任讲师、副教授、教授。他是东北师范大学 MBA 事业的奠基者与引领者，曾获校教学成果一等奖、省级教学成果三等奖，原创教学案例入选中国百篇优秀管理案例。据学院讣告，他于 12 月 20 日在长春逝世。',
   bioEn='Qu Bingchun (1975 – December 20, 2026) was a professor and vice dean of the School of Economics and Management at Northeast Normal University, a founder of its MBA program. He died in Changchun on December 20, 2026, at age 51.',
   facts=['职业：大学教授', '职务：经管学院副院长', '单位：东北师范大学', '享年：51 岁'],
   factsEn=['Professor and vice dean', 'Northeast Normal University', 'MBA program founder', 'Died at age 51'],
   source='东北师范大学讣告·极目新闻（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='', level='官方发布·媒体节选'),

 dict(id='20261220-he-yafeng', date='2026-12-20', name='何亚峰', nameOrig='He Yafeng', country='中国', age=52,
   fields=['公益'], identity='河南周口曙光救援队队长、公益救援志愿者', identityCN='周口曙光救援队队长',
   identityEn='Captain of the Zhoukou Dawn Rescue Team, volunteer rescuer',
   summary='Captain of a volunteer rescue team in Zhoukou, died during a rescue mission at age 52.',
   summaryCN='河南周口曙光救援队队长何亚峰于 2026 年 12 月 20 日在协助救援任务中不幸辞世，年仅 52 岁。',
   bio='何亚峰（1974 年—2026 年 12 月 20 日），河南周口曙光救援队队长。\n\n他长期投身公益应急救援事业，常年参与抢险救援，并自费贴补救援队装备。据救援队 12 月 21 日发布的讣告，12 月 20 日 18 时许他在商水县黄寨镇协助搜寻落水人员时，因天气寒冷、水面寒风凛冽突然昏迷，经抢救无效不幸辞世，年仅 52 岁。',
   bioEn='He Yafeng (1974 – December 20, 2026) was the captain of the Zhoukou Dawn Rescue Team, a volunteer emergency rescue organization in Henan. He died during a water rescue mission in Shangshui County on December 20, 2026, at age 52.',
   facts=['职业：公益救援志愿者', '职务：周口曙光救援队队长', '因公殉职：救援任务中', '享年：52 岁'],
   factsEn=['Volunteer rescuer', 'Captain of Zhoukou Dawn Rescue Team', 'Died during a rescue mission', 'Aged 52'],
   source='周口曙光救援队讣告·澎湃新闻（2026-12-21）', causeOfDeath='救援中突发疾病（猝死）', causeCategory='疾病', wikipedia='', level='官方发布·媒体节选'),

 # ==================== 12-17 国内（近日讣告补录）====================
 dict(id='20261217-xu-man', date='2026-12-17', name='徐曼', nameOrig='Xu Man', country='中国', age=86,
   fields=['传媒'], identity='中央人民广播电台著名主持人、中国第一个广播节目主持人', identityCN='中国第一位广播节目主持人',
   identityEn='Chinese broadcaster, the first radio host in China',
   summary='China\'s first radio program host, died at age 86.',
   summaryCN='原中央人民广播电台记者、著名主持人徐曼于 2026 年 12 月 17 日在北京逝世，享年 86 岁，她是中国第一个广播节目主持人。',
   bio='徐曼（1940 年—2026 年 12 月 17 日），中央广播电视总台退休干部、原中央人民广播电台记者、著名主持人，中国共产党党员。\n\n1981 年她担任对台湾广播《空中之友》节目主持人，成为中国第一个广播节目主持人。她以平实语调、谈话方式做节目，注重为台胞服务，深受听众喜爱，被誉为“和平的使者”“知心的大姐”。据央视新闻，她因病医治无效于 12 月 17 日 19 时 06 分在北京逝世。',
   bioEn='Xu Man (1940 – December 17, 2026) was a renowned Chinese broadcaster and the first radio program host in China. In 1981 she hosted "Kong Zhong Zhi You" for broadcasts to Taiwan and was affectionately known as the "messenger of peace." She died of illness in Beijing on December 17, 2026, at age 86.',
   facts=['职业：广播主持人', '荣誉：中国第一位广播节目主持人', '单位：中央人民广播电台', '享年：86 岁'],
   factsEn=['Chinese radio host', 'China\'s first radio program host', 'China National Radio', 'Died at age 86'],
   source='央视新闻·中国妇女网（2026-12-21）', causeOfDeath='因病', causeCategory='疾病', wikipedia='', level='官方发布·媒体节选'),

 # ==================== 12-21 国际 ====================
 dict(id='20261221-samanta-bardini', date='2026-12-21', name='萨曼塔·巴尔迪尼', nameOrig='Samanta Bardini', country='意大利', age=49,
   fields=['体育'], identity='意大利奥运垒球运动员', identityCN='意大利垒球运动员',
   identityEn='Italian Olympic softball player',
   summary='Italian Olympic softball player, died at age 49.',
   summaryCN='意大利奥运垒球运动员萨曼塔·巴尔迪尼于 2026 年 12 月 21 日逝世，享年 49 岁。',
   bio='萨曼塔·巴尔迪尼（1977 年—2026 年 12 月 21 日），意大利垒球运动员，曾代表意大利参加奥运会。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 49 岁，死因未公开。',
   bioEn='Samanta Bardini (1977 – December 21, 2026) was an Italian softball player who represented Italy at the Olympic Games. Her death was announced on December 21, 2026, at age 49; her cause of death was not publicly confirmed.',
   facts=['职业：垒球运动员', '国籍：意大利', '享年：49 岁'],
   factsEn=['Italian Olympic softball player', 'Died at age 49'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/samanta-bardini', level='资料汇编·媒体节选'),

 dict(id='20261221-pari-amir-hamze', date='2026-12-21', name='帕里·阿米尔·哈姆扎', nameOrig='Pari Amir Hamze', country='伊朗', age=91,
   fields=['文艺'], identity='伊朗女演员', identityCN='伊朗女演员',
   identityEn='Iranian actress',
   summary='Iranian actress, died at age 91.',
   summaryCN='伊朗女演员帕里·阿米尔·哈姆扎于 2026 年 12 月 21 日逝世，享年 91 岁。',
   bio='帕里·阿米尔·哈姆扎（1935 年—2026 年 12 月 21 日），伊朗女演员。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 91 岁，死因未公开。',
   bioEn='Pari Amir Hamze (1935 – December 21, 2026) was an Iranian actress. Her death was announced on December 21, 2026, at age 91; her cause of death was not publicly confirmed.',
   facts=['职业：演员', '国籍：伊朗', '享年：91 岁'],
   factsEn=['Iranian actress', 'Died at age 91'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/pry-myrhmzh', level='资料汇编·媒体节选'),

 dict(id='20261221-paulo-amaral-vasconcelos', date='2026-12-21', name='保罗·阿马拉尔·瓦斯康塞洛斯', nameOrig='Paulo Amaral Vasconcelos', country='巴西', age=90,
   fields=['学术'], identity='巴西经济学家', identityCN='巴西经济学家',
   identityEn='Brazilian economist',
   summary='Brazilian economist, died at age 90.',
   summaryCN='巴西经济学家保罗·阿马拉尔·瓦斯康塞洛斯于 2026 年 12 月 21 日逝世，享年 90 岁。',
   bio='保罗·阿马拉尔·瓦斯康塞洛斯（1936 年—2026 年 12 月 21 日），巴西经济学家。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 90 岁，死因未公开。',
   bioEn='Paulo Amaral Vasconcelos (1936 – December 21, 2026) was a Brazilian economist. His death was announced on December 21, 2026, at age 90; his cause of death was not publicly confirmed.',
   facts=['职业：经济学家', '国籍：巴西', '享年：90 岁'],
   factsEn=['Brazilian economist', 'Died at age 90'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/paulo-amaral-vasconcelos', level='资料汇编·媒体节选'),

 dict(id='20261221-oleksandr-lysenko', date='2026-12-21', name='亚历山大·利先科', nameOrig='Oleksandr Lysenko', country='乌克兰', age=70,
   fields=['体育'], identity='苏联／乌克兰足球运动员、教练', identityCN='乌克兰足球运动员',
   identityEn='Soviet-Ukrainian footballer and coach',
   summary='Soviet-Ukrainian footballer and coach, died at age 70.',
   summaryCN='苏联／乌克兰足球运动员、教练亚历山大·利先科于 2026 年 12 月 21 日逝世，享年 70 岁。',
   bio='亚历山大·利先科（1956 年—2026 年 12 月 21 日），苏联／乌克兰足球运动员及教练。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 70 岁，死因未公开。',
   bioEn='Oleksandr Lysenko (1956 – December 21, 2026) was a Soviet-Ukrainian footballer and coach. His death was announced on December 21, 2026, at age 70; his cause of death was not publicly confirmed.',
   facts=['职业：足球运动员、教练', '国籍：苏联／乌克兰', '享年：70 岁'],
   factsEn=['Soviet-Ukrainian footballer and coach', 'Died at age 70'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/oleksandr-lysenko', level='资料汇编·媒体节选'),

 dict(id='20261221-nariman-abdul-karim', date='2026-12-21', name='纳里曼·阿卜杜勒·卡里姆', nameOrig='Nariman Abdul Karim', country='约旦', age=56,
   fields=['文艺'], identity='约旦女演员', identityCN='约旦女演员',
   identityEn='Jordanian actress',
   summary='Jordanian actress, died of cancer at age 56.',
   summaryCN='约旦女演员纳里曼·阿卜杜勒·卡里姆因癌症于 2026 年 12 月 21 日逝世，享年 56 岁。',
   bio='纳里曼·阿卜杜勒·卡里姆（1970 年—2026 年 12 月 21 日），约旦女演员。\n\n据 dead-people.com，她因癌症于 12 月 21 日逝世，享年 56 岁。',
   bioEn='Nariman Abdul Karim (1970 – December 21, 2026) was a Jordanian actress. She died of cancer on December 21, 2026, at age 56.',
   facts=['职业：演员', '国籍：约旦', '死因：癌症', '享年：56 岁'],
   factsEn=['Jordanian actress', 'Died of cancer', 'Aged 56'],
   source='dead-people.com（2026-12-21）', causeOfDeath='癌症', causeCategory='疾病', wikipedia='https://www.dead-people.com/nrymn-bd-lkrym', level='资料汇编·媒体节选'),

 dict(id='20261221-mohamed-mounir', date='2026-12-21', name='穆罕默德·穆尼尔', nameOrig='Mohamed Mounir', country='埃及', age=72,
   fields=['文艺'], identity='埃及歌手、演员、作曲家', identityCN='埃及歌手、演员',
   identityEn='Egyptian singer, actor and composer',
   summary='Egyptian singer and actor known for Nubian classics, died at age 72.',
   summaryCN='埃及歌手、演员穆罕默德·穆尼尔于 2026 年 12 月 21 日逝世，享年 72 岁，以努比亚经典歌曲闻名。',
   bio='穆罕默德·穆尼尔（Mohamed Mounir，1954 年 10 月 10 日—2026 年 12 月 21 日），埃及歌手、演员、作曲家，出生于阿斯旺的努比亚家庭。\n\n他自 1977 年起活跃于乐坛，风格涵盖埃及流行、努比亚经典、蓝调、爵士与雷鬼，代表作广为流传。据 dead-people.com，其死讯于 12 月 21 日发布，享年 72 岁，死因未公开。',
   bioEn='Mohamed Mounir (October 10, 1954 – December 21, 2026) was an Egyptian singer, actor and composer from a Nubian family in Aswan. Active since 1977, he blended Egyptian pop, Nubian classics, blues, jazz and reggae. His death was announced on December 21, 2026, at age 72; his cause of death was not publicly confirmed.',
   facts=['职业：歌手、演员、作曲家', '出生地：阿斯旺', '国籍：埃及', '享年：72 岁'],
   factsEn=['Egyptian singer and actor', 'Born in Aswan', 'Nubian classics', 'Died at age 72'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/mohamed-mounir', level='资料汇编·媒体节选'),

 dict(id='20261221-yaroslav-kikot', date='2026-12-21', name='雅罗斯拉夫·基科特', nameOrig='Yaroslav Kikot', country='乌克兰', age=77,
   fields=['体育'], identity='乌克兰足球运动员', identityCN='乌克兰足球运动员',
   identityEn='Ukrainian footballer',
   summary='Ukrainian footballer, died at age 77.',
   summaryCN='乌克兰足球运动员雅罗斯拉夫·基科特于 2026 年 12 月 21 日逝世，享年 77 岁。',
   bio='雅罗斯拉夫·基科特（1949 年—2026 年 12 月 21 日），乌克兰足球运动员。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 77 岁，死因未公开。',
   bioEn='Yaroslav Kikot (1949 – December 21, 2026) was a Ukrainian footballer. His death was announced on December 21, 2026, at age 77; his cause of death was not publicly confirmed.',
   facts=['职业：足球运动员', '国籍：乌克兰', '享年：77 岁'],
   factsEn=['Ukrainian footballer', 'Died at age 77'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/kikot-iaroslav-grigorovich', level='资料汇编·媒体节选'),

 dict(id='20261221-jack-bicknell', date='2026-12-21', name='杰克·比克内尔', nameOrig='Jack Bicknell', country='美国', age=88,
   fields=['体育'], identity='美国橄榄球运动员、教练', identityCN='美国橄榄球教练',
   identityEn='American football player and coach',
   summary='American football coach who led Maine, Boston College and Barcelona Dragons, died at age 88.',
   summaryCN='美国橄榄球运动员、教练杰克·比克内尔于 2026 年 12 月 21 日逝世，享年 88 岁。',
   bio='杰克·比克内尔（Jack Bicknell，1938 年 2 月 20 日—2026 年 12 月 21 日），美国橄榄球运动员及教练，出生于新泽西州北普兰菲尔德。\n\n他球员时期任四分卫，后获罗格斯大学奖学金。教练生涯先后执教缅因大学黑熊队（1976—1980）、波士顿学院老鹰队与巴塞罗那龙队。据 dead-people.com，其死讯于 12 月 21 日发布，享年 88 岁，死因未公开。',
   bioEn='Jack Bicknell (February 20, 1938 – December 21, 2026) was an American football player and coach born in North Plainfield, New Jersey. A former quarterback, he coached the Maine Black Bears (1976–1980), Boston College Eagles and Barcelona Dragons. His death was announced on December 21, 2026, at age 88; his cause of death was not publicly confirmed.',
   facts=['职业：橄榄球运动员、教练', '执教：缅因大学、波士顿学院', '国籍：美国', '享年：88 岁'],
   factsEn=['American football player and coach', 'Coached Maine and Boston College', 'Died at age 88'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/jack-bicknell', level='资料汇编·媒体节选'),

 dict(id='20261221-ian-ure', date='2026-12-21', name='伊恩·尤尔', nameOrig='Ian Ure', country='英国', age=87,
   fields=['体育'], identity='苏格兰足球运动员、教练', identityCN='苏格兰足球运动员',
   identityEn='Scottish footballer and manager',
   summary='Scottish footballer and manager, died at age 87.',
   summaryCN='苏格兰足球运动员、教练伊恩·尤尔于 2026 年 12 月 21 日逝世，享年 87 岁。',
   bio='伊恩·尤尔（Ian Ure，1939 年—2026 年 12 月 21 日），苏格兰足球运动员及教练。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 87 岁，死因未公开。',
   bioEn='Ian Ure (1939 – December 21, 2026) was a Scottish footballer and manager. His death was announced on December 21, 2026, at age 87; his cause of death was not publicly confirmed.',
   facts=['职业：足球运动员、教练', '国籍：苏格兰／英国', '享年：87 岁'],
   factsEn=['Scottish footballer and manager', 'Died at age 87'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ian-ure', level='资料汇编·媒体节选'),

 dict(id='20261221-kim-il-ju', date='2026-12-21', name='金日柱', nameOrig='Kim Il-ju', country='韩国', age=93,
   fields=['军政'], identity='韩国国会议员、政治家', identityCN='韩国前国会议员',
   identityEn='South Korean politician, former member of the National Assembly',
   summary='South Korean politician and former member of the National Assembly, died at age 93.',
   summaryCN='韩国国会议员、政治家金日柱于 2026 年 12 月 21 日逝世，享年 93 岁。',
   bio='金日柱（1933 年—2026 年 12 月 21 日），韩国政治家，曾任国会议员。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 93 岁，死因未公开。',
   bioEn='Kim Il-ju (1933 – December 21, 2026) was a South Korean politician who served as a member of the National Assembly. His death was announced on December 21, 2026, at age 93; his cause of death was not publicly confirmed.',
   facts=['职业：政治家', '职务：国会议员', '国籍：韩国', '享年：93 岁'],
   factsEn=['South Korean politician', 'Member of the National Assembly', 'Died at age 93'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/gimilju', level='资料汇编·媒体节选'),

 dict(id='20261221-carlo-scognamiglio', date='2026-12-21', name='卡洛·斯科尼亚米利奥', nameOrig='Carlo Scognamiglio', country='意大利', age=82,
   fields=['军政','学术'], identity='意大利政治家、经济学家、大学教授', identityCN='意大利政治家、经济学家',
   identityEn='Italian politician, economist and university professor',
   summary='Italian politician, economist and university professor, died at age 82.',
   summaryCN='意大利政治家、经济学家、大学教授卡洛·斯科尼亚米利奥于 2026 年 12 月 21 日逝世，享年 82 岁。',
   bio='卡洛·斯科尼亚米利奥（1944 年—2026 年 12 月 21 日），意大利政治家、经济学家及大学教授。\n\n据 dead-people.com，其死讯于 12 月 21 日发布，享年 82 岁，死因未公开。',
   bioEn='Carlo Scognamiglio (1944 – December 21, 2026) was an Italian politician, economist and university professor. His death was announced on December 21, 2026, at age 82; his cause of death was not publicly confirmed.',
   facts=['职业：政治家、经济学家、教授', '国籍：意大利', '享年：82 岁'],
   factsEn=['Italian politician and economist', 'University professor', 'Died at age 82'],
   source='dead-people.com（2026-12-21）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/carlo-scognamiglio', level='资料汇编·媒体节选'),

 dict(id='20261221-andrew-cowan', date='2026-12-21', name='安德鲁·考恩', nameOrig='Andrew Cowan', country='英国', age=65,
   fields=['文艺'], identity='英国小说家、作家、大学教师', identityCN='英国小说家',
   identityEn='British novelist and writer',
   summary='British novelist, died of colon cancer at age 65.',
   summaryCN='英国小说家安德鲁·考恩因结肠癌于 2026 年 12 月 21 日逝世，享年 65 岁。',
   bio='安德鲁·考恩（Andrew Cowan，1961 年—2026 年 12 月 21 日），英国小说家、作家及大学教师。\n\n据 dead-people.com，他因结肠癌于 12 月 21 日逝世，享年 65 岁。',
   bioEn='Andrew Cowan (1961 – December 21, 2026) was a British novelist, writer and university teacher. He died of colon cancer on December 21, 2026, at age 65.',
   facts=['职业：小说家、作家', '国籍：英国', '死因：结肠癌', '享年：65 岁'],
   factsEn=['British novelist', 'Died of colon cancer', 'Aged 65'],
   source='dead-people.com（2026-12-21）', causeOfDeath='结肠癌', causeCategory='疾病', wikipedia='https://www.dead-people.com/andrew-cowan-writer', level='资料汇编·媒体节选'),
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
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-1222-' + ts))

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
        '// 2026 年逝世人物（12-22 近期补录；按日期降序）\n'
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
