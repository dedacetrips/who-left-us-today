#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-12 / 12-13 过世人物与近两日发布的讣告。

数据源：
1) dead-people.com 12-12 详情页 10 条；
2) 12-13 发布的中外讣告 6 条：魏纪中、特奥·雷德尔、李·梅杰斯、
   维杰·加特莱瓦尔、黄琦、肖德明。
已存在人物：梁杰财、张铨、阮定东、陈钢等，不重复补录。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')

PEOPLE = [
 dict(id='20261213-wei-jizhong', date='2026-12-13', name='魏纪中', nameOrig='Wei Jizhong', country='中国', age=90,
   fields=['体育'], identity='中国、体育官员、国际排联终身名誉主席', identityCN='中国、体育官员、国际排联终身名誉主席',
   identityEn='Chinese sports official, life honorary president of the FIVB and former secretary-general of the Chinese Olympic Committee',
   summary='Chinese sports official and life honorary president of the FIVB, who died at age 90.',
   summaryCN='国际排联终身名誉主席、亚奥理事会终身名誉副主席、中国奥委会原秘书长魏纪中于 2026 年 12 月 13 日逝世，享年 90 岁。',
   bio='魏纪中（1936 年 11 月 12 日—2026 年 12 月 13 日），出生于上海，祖籍浙江余姚，中国体育界重要代表人物。1954 年考入南京大学法国文学专业，在校期间入选校排球队和江苏省排球队，1958 年毕业分配进国家体委国际司。\n\n他见证并参与了新中国恢复在国际奥委会合法席位的历史进程，长期深耕体育外交与体育产业。1986 年至 1997 年任中国奥委会秘书长，1997 年奉命组建中体产业集团并出任董事长，被称作“中国体育奥运产业之父”。2008 年至 2012 年任国际排球联合会主席，是首位担任该职务的中国人，卸任后获授终身名誉主席。他还曾任亚奥理事会执委及终身名誉副主席、全球电子竞技联合会副主席、世界跆拳道联合会执委，并深度参与北京 2008 年奥运会申办与筹办。',
   bioEn='Wei Jizhong (November 12, 1936 – December 13, 2026) was a Chinese sports official and a key figure in Chinese sport. He served as secretary-general of the Chinese Olympic Committee from 1986 to 1997, founded China Sports Industry Group, and was president of the FIVB from 2008 to 2012. He helped restore China’s lawful seat in the IOC and played a major role in Beijing’s 2008 Olympic bid and preparations.',
   facts=['职业：体育官员、体育产业推动者', '职务：国际排联终身名誉主席', '职务：中国奥委会原秘书长', '享年：90 岁'],
   factsEn=['Chinese sports official', 'Life honorary president of the FIVB', 'Former secretary-general of the Chinese Olympic Committee'],
   source='新华社 / 北京改革和发展研究会讣告（2026-12-13）', causeOfDeath='', causeCategory='', wikipedia='https://news.qq.com/rain/a/20261213A0AU3D00', level='媒体讣告'),

 dict(id='20261213-theo-redder', date='2026-12-13', name='特奥·雷德尔', nameOrig='Theo Redder', country='德国', age=85,
   fields=['体育'], identity='德国足球运动员、多特蒙德名宿', identityCN='德国足球运动员、多特蒙德名宿',
   identityEn='German footballer and Borussia Dortmund legend',
   summary='German footballer and Borussia Dortmund legend, a winner of the 1966 European Cup Winners’ Cup, who died at age 85.',
   summaryCN='多特蒙德名宿特奥·雷德尔在长期患病后于 2026 年 12 月 13 日去世，享年 85 岁，曾随队夺得 1966 年欧洲优胜者杯冠军。',
   bio='特奥·雷德尔（Theo Redder，1941 年 11 月 19 日—2026 年 12 月 13 日），出生于德国韦尔，前多特蒙德足球运动员。1961 年，19 岁的他从普鲁士韦尔加盟多特蒙德，1962 年 9 月首次进入一线队。\n\n他随多特蒙德夺得 1962/63 赛季德国足球锦标赛冠军、1964/65 赛季德国杯冠军和 1965/66 赛季欧洲优胜者杯冠军，是 1966 年格拉斯哥 2 比 1 加时击败利物浦、成为首支赢得欧洲俱乐部赛事冠军的德国球队的一员。1964 年他首次也是唯一一次代表德国国家队出场，那场比赛是主帅塞普·赫尔贝格的告别战。退役后他接手家族面包店并取得高级面包师资格，此后带领多特蒙德元老队长达 18 年，并担任元老委员会副主席。多特蒙德官方称，俱乐部失去了一位真正伟大的多特人。',
   bioEn='Theo Redder (November 19, 1941 – December 13, 2026) was a German footballer and a Borussia Dortmund legend. He joined Dortmund in 1961 and won the German championship, DFB-Pokal and the 1966 European Cup Winners’ Cup. After retiring he ran his family bakery and led Dortmund’s veterans’ team for 18 years.',
   facts=['职业：足球运动员', '俱乐部：多特蒙德', '荣誉：1966 年欧洲优胜者杯冠军', '死因：长期患病'],
   factsEn=['German footballer', 'Borussia Dortmund legend', '1966 European Cup Winners’ Cup winner', 'Died after a long illness'],
   source='多特蒙德官方 / 直播吧（2026-12-13）', causeOfDeath='长期患病', causeCategory='疾病', wikipedia='https://m.zhibo8.com/news/web/zuqiu/2026-12-13/6b1e9bc636d1dnative.htm', level='官方发布·媒体节选'),

 dict(id='20261212-lee-majors', date='2026-12-12', name='李·梅杰斯', nameOrig='Lee Majors', country='美国', age=87,
   fields=['影视'], identity='美国演员', identityCN='美国演员',
   identityEn='American actor best known for The Six Million Dollar Man and The Fall Guy',
   summary='American actor best known as the star of The Six Million Dollar Man and The Fall Guy, who died at age 87.',
   summaryCN='美国演员李·梅杰斯因主演电视剧《无敌金刚》和《替身》闻名，于 2026 年 12 月 12 日逝世，享年 87 岁。',
   bio='李·梅杰斯（Lee Majors，1939 年—2026 年 12 月 12 日），美国演员，因在电视剧《无敌金刚》（The Six Million Dollar Man）中饰演仿生宇航员史蒂夫·奥斯汀、在《替身》（The Fall Guy）中饰演特技演员兼赏金猎人科尔·西弗斯而广为人知。\n\n他早年出演西部剧《大峡谷》，两部代表作均播出五季，《无敌金刚》曾在 70 个国家播出并衍生出《无敌女金刚》。他获金球奖提名，演艺生涯延续至八九十岁，2024 年仍在电影版《替身》中露面。其妻费丝向《人物》杂志证实，他于 12 月 12 日在家人陪伴下安详离世。',
   bioEn='Lee Majors (1939 – December 12, 2026) was an American actor best known as bionic astronaut Steve Austin in The Six Million Dollar Man and stuntman Colt Seavers in The Fall Guy. Both series ran for five seasons. His wife Faith told People that he died peacefully, surrounded by love.',
   facts=['职业：演员', '代表作：《无敌金刚》《替身》', '荣誉：金球奖提名', '享年：87 岁'],
   factsEn=['American actor', 'Star of The Six Million Dollar Man and The Fall Guy', 'Golden Globe nominee'],
   source='People / The Star / Yahoo（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.thestar.com.my/lifestyle/entertainment/2026/12/13/039the-six-million-dollar-man039-actor-lee-majors-dies-at-87', level='资料汇编·媒体节选'),

 dict(id='20261212-vijay-gatlewar', date='2026-12-12', name='维杰·加特莱瓦尔', nameOrig='Vijay Gatlewar', country='印度', age=49,
   fields=['文艺'], identity='印度歌手', identityCN='印度歌手',
   identityEn='Indian Marathi singer known for the title track of Taarak Mehta Ka Ooltah Chashmah',
   summary='Indian Marathi singer known for the title track of Taarak Mehta Ka Ooltah Chashmah, who died at age 49 after a stroke.',
   summaryCN='印度马拉地语歌手维杰·加特莱瓦尔因演唱情景喜剧《Taarak Mehta Ka Ooltah Chashmah》主题曲知名，于 2026 年 12 月 12 日因中风去世，享年 49 岁。',
   bio='维杰·加特莱瓦尔（Vijay Gatlewar，1977 年—2026 年 12 月 12 日），印度马拉地语歌手，因演唱长寿情景喜剧《Taarak Mehta Ka Ooltah Chashmah》的片头曲而广为人知。他还参加过歌唱选秀节目《Sa Re Ga Ma Pa》。\n\n2026 年 12 月 12 日，他在中风后去世，享年 49 岁。该剧创始人阿西特·库马尔·莫迪发文悼念称，他的声音将长存。',
   bioEn='Vijay Gatlewar (1977 – December 12, 2026) was an Indian Marathi singer best known for singing the title track of the long-running sitcom Taarak Mehta Ka Ooltah Chashmah. He also appeared on the reality show Sa Re Ga Ma Pa. He died after a stroke at age 49.',
   facts=['职业：歌手', '语言：马拉地语', '代表作：《Taarak Mehta Ka Ooltah Chashmah》主题曲', '死因：中风'],
   factsEn=['Indian Marathi singer', 'Sang the title track of Taarak Mehta Ka Ooltah Chashmah', 'Died after a stroke'],
   source='Free Press Journal / Inshorts（2026-12-12）', causeOfDeath='中风', causeCategory='疾病', wikipedia='https://inshorts.com/en/news/-taarak-mehta-ka-ooltah-chashmah--singer-vijay-gatlewar-passes-away-at-49-1797097071351', level='资料汇编·媒体节选'),

 dict(id='20261212-jiri-vlcek', date='2026-12-12', name='伊日·弗尔切克', nameOrig='Jiří Vlček', country='捷克', age=78,
   fields=['体育'], identity='捷克足球教练', identityCN='捷克足球教练',
   identityEn='Czech football coach long associated with SK Dynamo České Budějovice',
   summary='Czech football coach long associated with the youth academy of SK Dynamo České Budějovice, who died at age 78.',
   summaryCN='长期执教捷克布杰约维采迪纳摩青训的足球教练伊日·弗尔切克于 2026 年 12 月 12 日逝世，享年 78 岁。',
   bio='伊日·弗尔切克（Jiří Vlček，1948 年 7 月 19 日—2026 年 12 月 12 日），出生于捷克布杰约维采附近的弗切尔纳，捷克足球教练。他球员时代因膝伤早早退役，随后转向青训执教。\n\n他长期在 Koh-i-noor České Budějovice 和 Dynamo 青训体系工作，在 Dynamo 青训营执教三十余年，曾担任捷克 U17 国家队助理教练，2001 年获评年度最佳教练，2013 年入选俱乐部名人堂。2024 年后他转向球探与青训监督工作，并在附近的 Roudné 继续执教青年队七个赛季。',
   bioEn='Jiří Vlček (July 19, 1948 – December 12, 2026) was a Czech football coach. A knee injury ended his playing career and led him into youth coaching. He spent more than three decades with SK Dynamo České Budějovice’s academy, was named Coach of the Year in 2001 and entered the club hall of fame in 2013.',
   facts=['职业：足球教练', '长期效力：SK Dynamo České Budějovice 青训', '荣誉：2001 年年度最佳教练', '享年：78 岁'],
   factsEn=['Czech football coach', 'Long associated with Dynamo České Budějovice youth academy', 'Coach of the Year in 2001'],
   source='dead-people.com（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/jiri-vlcek-fotbalista-1948', level='资料汇编·媒体节选'),

 dict(id='20261212-cino-ricci', date='2026-12-12', name='奇诺·里奇', nameOrig='Cino Ricci', country='意大利', age=92,
   fields=['体育'], identity='意大利游艇手、水手', identityCN='意大利游艇手、水手',
   identityEn='Italian yachtsman and sailor who skippered Azzurra in the America’s Cup',
   summary='Italian yachtsman and sailor who led Azzurra in the 1983 and 1987 Louis Vuitton Cup campaigns, who died at age 92.',
   summaryCN='意大利游艇手奇诺·里奇曾率领 Azzurra 参加 1983 年和 1987 年路易威登杯，于 2026 年 12 月 12 日逝世，享年 92 岁。',
   bio='奇诺·里奇（Cino Ricci，1934 年 9 月 4 日—2026 年 12 月 12 日），出生于意大利里米尼，早年在渔船和旅游船上工作，1965 年转入职业帆船运动。\n\n1982 年，詹尼·阿涅利邀请他领导意大利首次正式冲击美洲杯的 Azzurra 项目。他于 1983 年和 1987 年两度担任 Azzurra 的船长参加路易威登杯；1983 年该队在 49 场比赛中赢得 24 场。他还著有《Odiavo i velisti》一书。',
   bioEn='Cino Ricci (September 4, 1934 – December 12, 2026) was an Italian yachtsman and sailor. He began working at sea on fishing and tourist boats before entering professional sailing in 1965. He skippered Azzurra, Italy’s first serious America’s Cup challenge, in the 1983 and 1987 Louis Vuitton Cup campaigns.',
   facts=['职业：游艇手、水手', '项目：Azzurra 美洲杯挑战', '代表年份：1983、1987 路易威登杯', '享年：92 岁'],
   factsEn=['Italian yachtsman and sailor', 'Skipper of Azzurra', 'Led Italy’s America’s Cup bid'],
   source='dead-people.com（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/cino-ricci', level='资料汇编·媒体节选'),

 dict(id='20261212-avner-yashar', date='2026-12-12', name='阿夫纳·亚沙尔', nameOrig='Avner Yashar', country='以色列', age=70,
   fields=['其他'], identity='以色列建筑师', identityCN='以色列建筑师',
   identityEn='Israeli architect and owner of Yashar Architects',
   summary='Israeli architect and owner of Yashar Architects, who died at age 70.',
   summaryCN='以色列建筑师、Yashar Architects 创始人阿夫纳·亚沙尔于 2026 年 12 月 12 日逝世，享年 70 岁。',
   bio='阿夫纳·亚沙尔（Avner Yashar，1956 年 6 月 13 日—2026 年 12 月 12 日），出生于特拉维夫，以色列建筑师。父亲伊扎克·亚沙尔是设计特拉维夫艺术博物馆等建筑的知名建筑师，母亲雷玛·萨姆索诺夫是歌剧演唱家、表演艺术学校教授。\n\n他早年先在特拉维夫大学学习心理学和哲学，1980 年转入耶路撒冷贝扎雷艺术与设计学院学习建筑，后在海法理工学院继续学业，1986 年毕业并开始职业建筑师生涯。他曾在父亲的事务所工作，后创办 Yashar Architects。',
   bioEn='Avner Yashar (June 13, 1956 – December 12, 2026) was an Israeli architect and owner of Yashar Architects. Born in Tel Aviv into a family of architects and performers, he studied architecture at Bezalel Academy and the Technion, graduating in 1986.',
   facts=['职业：建筑师', '事务所：Yashar Architects', '出生地：特拉维夫', '享年：70 岁'],
   factsEn=['Israeli architect', 'Owner of Yashar Architects', 'Graduated from the Technion in 1986'],
   source='dead-people.com（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/avner-yashar', level='资料汇编·媒体节选'),

 dict(id='20261212-erzsi-pasztor', date='2026-12-12', name='埃尔齐·帕斯托尔', nameOrig='Erzsi Pásztor', country='匈牙利', age=90,
   fields=['影视'], identity='匈牙利女演员、配音演员', identityCN='匈牙利女演员、配音演员',
   identityEn='Hungarian actress and voice actor who appeared in more than 100 films',
   summary='Hungarian actress and voice actor with a career spanning more than 100 films, who died at age 90.',
   summaryCN='匈牙利女演员、配音演员埃尔齐·帕斯托尔于 2026 年 12 月 12 日逝世，享年 90 岁，一生参演逾百部影片。',
   bio='埃尔齐·帕斯托尔（Erzsi Pásztor，原名 Erzsébet Pápay，1936 年 9 月 24 日—2026 年 12 月 12 日），出生于布达佩斯，匈牙利女演员、配音演员。她毕业于戏剧与电影艺术学院，自 1959 年起从事电影表演，职业生涯延续至 2026 年，参演超过 100 部影片，代表作包括《Rain and Shine》《Sweet Emma, Dear Böbe》《American Rhapsody》。\n\n她同时长期从事配音工作，曾获 Jászai Mari 奖、匈牙利电影评论家奖、Béla Balázs 奖、Kossuth 奖等多项荣誉。',
   bioEn='Erzsi Pásztor (September 24, 1936 – December 12, 2026) was a Hungarian actress and voice actor. She studied at the University of Theatre and Film Arts and appeared in more than 100 films from 1959 to 2026. Her honours included the Kossuth Prize and Jászai Mari Prize.',
   facts=['职业：演员、配音演员', '参演影片：逾 100 部', '代表作品：《Rain and Shine》', '荣誉：Kossuth 奖、Jászai Mari 奖'],
   factsEn=['Hungarian actress and voice actor', 'Appeared in more than 100 films', 'Winner of the Kossuth Prize'],
   source='dead-people.com（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/erzsi-pasztor', level='资料汇编·媒体节选'),

 dict(id='20261212-pravin-bhatt', date='2026-12-12', name='普拉文·巴特', nameOrig='Pravin Bhatt', country='印度', age=90,
   fields=['影视'], identity='印度电影摄影师、导演、编剧', identityCN='印度电影摄影师、导演、编剧',
   identityEn='Indian film cinematographer, director and screenwriter',
   summary='Indian film cinematographer known for Umrao Jaan, Arth and Masoom, who died at age 90.',
   summaryCN='印度电影摄影师普拉文·巴特因《Umrao Jaan》《Arth》《Masoom》等作品知名，于 2026 年 12 月 12 日逝世，享年 90 岁。',
   bio='普拉文·巴特（Pravin Bhatt，1936 年—2026 年 12 月 12 日），印度电影摄影师、导演和编剧，导演维杰·巴特之子、导演维克拉姆·巴特之父。他 1960 年以《Maa Baap》摄影师身份入行，1965 年在父亲执导的《Himalay Ki Godmein》中首次独立担任摄影。\n\n自 1979 年《Lahu Ke Do Rang》起，他与导演马赫什·巴特长期合作，拍摄了《Arth》《Aashiqui》等影片；代表作还包括《Umrao Jaan》《Masoom》《Agneepath》《Raaz》。1984 年他执导处女作《Bhavna》，女主角获得 Filmfare 最佳女主角奖。',
   bioEn='Pravin Bhatt (1936 – December 12, 2026) was an Indian film cinematographer, director and screenwriter. His credits included Umrao Jaan, Arth, Masoom and Agneepath. He worked extensively with director Mahesh Bhatt and directed Bhavna in 1984.',
   facts=['职业：电影摄影师、导演、编剧', '代表作：《Umrao Jaan》《Arth》《Masoom》', '合作导演：Mahesh Bhatt', '享年：90 岁'],
   factsEn=['Indian cinematographer and director', 'Known for Umrao Jaan, Arth and Masoom', 'Long collaboration with Mahesh Bhatt'],
   source='dead-people.com（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/pravin-bhatt', level='资料汇编·媒体节选'),

 dict(id='20261212-rabeya-chowdhury', date='2026-12-12', name='拉贝亚·乔杜里', nameOrig='Begum Rabeya Chowdhury', country='孟加拉国', age=91,
   fields=['军政'], identity='孟加拉国政治家、孟加拉国民族主义党副主席', identityCN='孟加拉国政治家、孟加拉国民族主义党副主席',
   identityEn='Bangladeshi politician and senior Bangladesh Nationalist Party leader',
   summary='Bangladeshi politician and former MP who served as central vice-chairman of the BNP, who died at age 91.',
   summaryCN='孟加拉国民族主义党前中央副主席、前议员拉贝亚·乔杜里于 2026 年 12 月 12 日在库米拉医院逝世，享年 91 岁。',
   bio='拉贝亚·乔杜里（Begum Rabeya Chowdhury，1935 年—2026 年 12 月 12 日），出生于孟加拉国库米拉地区，孟加拉国民族主义党（BNP）资深政治家。她曾任该党中央副主席、库米拉南区党部主席，并三度以女性保留席位当选国会议员。\n\n她父亲阿什拉夫丁·艾哈迈德·乔杜里是政治家，母亲拉齐亚·哈通·乔杜拉尼是诗人。2026 年 12 月 12 日下午，她在库米拉一家医院重症监护室因病情恶化去世。总理塔里克·拉赫曼发表悼念声明，称她毕生致力于民主事业和孟加拉国民族主义理念。',
   bioEn='Begum Rabeya Chowdhury (1935 – December 12, 2026) was a Bangladeshi politician and senior Bangladesh Nationalist Party leader. She served as central vice-chairman of the BNP and as a member of parliament from a reserved women’s seat. She died in a hospital in Cumilla at age 91.',
   facts=['职业：政治家', '政党：孟加拉国民族主义党', '职务：中央副主席、前议员', '享年：91 岁'],
   factsEn=['Bangladeshi politician', 'BNP central vice-chairman', 'Former member of parliament'],
   source='dead-people.com / The Business Standard（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/rabeya-chowdhury', level='资料汇编·媒体节选'),

 dict(id='20261212-peter-butler', date='2026-12-12', name='彼得·巴特勒', nameOrig='Peter Butler', country='英国', age=60,
   fields=['体育'], identity='英格兰足球运动员、教练', identityCN='英格兰足球运动员、教练',
   identityEn='English footballer and manager who played over 450 league games and coached internationally',
   summary='English footballer and manager who died of cancer at age 60 after a career spanning England, Australia and national teams.',
   summaryCN='英格兰足球运动员、教练彼得·巴特勒因癌症于 2026 年 12 月 12 日逝世，享年 60 岁。',
   bio='彼得·巴特勒（Peter James Butler，1966 年 8 月 27 日—2026 年 12 月 12 日），出生于哈利法克斯，英格兰足球运动员、教练，球员时代主要司职中场，在英格兰足球联赛和英超联赛出场逾 450 次，效力过哈德斯菲尔德、剑桥联、伯里、绍森德、西汉姆联、诺茨郡、格里姆斯比、西布罗姆维奇等球队。\n\n2000 年退役后，他先后在澳大利亚、新加坡、马来西亚、印度尼西亚和英格兰执教，曾执教博茨瓦纳国家队（2014—2017），并于 2024 至 2026 年任孟加拉国女足主教练。他持有欧足联职业教练证书。据公开资料，死因为癌症。',
   bioEn='Peter Butler (August 27, 1966 – December 12, 2026) was an English footballer and manager. He made more than 450 Football League and Premier League appearances, then coached in Australia, Singapore, Malaysia and Indonesia. He managed Botswana from 2014 to 2017 and Bangladesh women from 2024 to 2026. He died of cancer.',
   facts=['职业：足球运动员、教练', '球员出场：逾 450 场', '执教：博茨瓦纳国家队、孟加拉国女足', '死因：癌症'],
   factsEn=['English footballer and manager', 'Over 450 league appearances', 'Managed Botswana and Bangladesh women', 'Died of cancer'],
   source='dead-people.com（2026-12-12）', causeOfDeath='癌症', causeCategory='疾病', wikipedia='https://www.dead-people.com/peter-butler-footballer-born-1966', level='资料汇编·媒体节选'),

 dict(id='20261212-ducu-bertzi', date='2026-12-12', name='杜库·贝尔齐', nameOrig='Ducu Bertzi', country='罗马尼亚', age=71,
   fields=['文艺'], identity='罗马尼亚民谣歌手、作曲家', identityCN='罗马尼亚民谣歌手、作曲家',
   identityEn='Romanian folk singer and composer',
   summary='Romanian folk singer and composer active from 1976 to 2026, who died at age 71.',
   summaryCN='罗马尼亚民谣歌手、作曲家杜库·贝尔齐于 2026 年 12 月 12 日在布加勒斯特逝世，享年 71 岁。',
   bio='杜库·贝尔齐（Ducu Bertzi，1955 年 9 月 21 日—2026 年 12 月 12 日），出生于罗马尼亚锡盖图马尔马采伊，民谣歌手、作曲家。中学前学习小提琴八年，九年级时与朋友组建 Mi bemol 摇滚乐队，后来从电吉他转向木吉他。\n\n1976 年，他加入 Cenaclul Flacăra 民谣舞台，职业歌手生涯由此开始。1979 年，他首次在电台录制歌曲《Cînd s-o-mpărțit norocu’》，此后以自创歌曲和罗马尼亚民谣为核心曲目，活跃至 2026 年。家人通过社交媒体确认，他于 12 月 12 日凌晨在布加勒斯特弗洛雷亚斯卡急救医院去世，死因未公开。',
   bioEn='Ducu Bertzi (September 21, 1955 – December 12, 2026) was a Romanian folk singer and composer. He began his career in 1976 with the Cenaclul Flacăra folk stage and first recorded for radio in 1979. He died in Bucharest at age 71; his cause of death was not made public.',
   facts=['职业：民谣歌手、作曲家', '出道：1976 年 Cenaclul Flacăra', '首次电台录音：1979 年', '享年：71 岁'],
   factsEn=['Romanian folk singer and composer', 'Career began in 1976', 'First radio recording in 1979'],
   source='dead-people.com / Libertatea（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/ducu-bertzi', level='资料汇编·媒体节选'),

 dict(id='20261212-jean-christophe-mitterrand', date='2026-12-12', name='让-克里斯托夫·密特朗', nameOrig='Jean-Christophe Mitterrand', country='法国', age=79,
   fields=['军政'], identity='法国政治顾问、记者、商人', identityCN='法国政治顾问、记者、商人',
   identityEn='French political adviser, journalist and businessman, son of President François Mitterrand',
   summary='French political adviser and journalist, son of François Mitterrand, who died of an infection at age 79.',
   summaryCN='法国前总统弗朗索瓦·密特朗之子、政治顾问让-克里斯托夫·密特朗因感染于 2026 年 12 月 12 日在巴黎逝世，享年 79 岁。',
   bio='让-克里斯托夫·密特朗（Jean-Christophe Mitterrand，1946 年 12 月 19 日—2026 年 12 月 12 日），出生于布洛涅-比扬古，法国记者、商人和政治顾问，法国前总统弗朗索瓦·密特朗之子。\n\n1975 年，他作为法新社记者派驻毛里塔尼亚。1986 年至 1992 年，他担任父亲非洲事务顾问，负责与非洲领导人保持联系，在非洲被称为“Papamadit”（意为“爸爸告诉我”）。他因安哥拉军售案（Angolagate）受到公众关注。据公开资料，他因突发感染在巴黎第十区去世。',
   bioEn='Jean-Christophe Mitterrand (December 19, 1946 – December 12, 2026) was a French journalist, businessman and political adviser, and the son of President François Mitterrand. He worked as an AFP correspondent in Mauritania and advised his father on African affairs from 1986 to 1992. He was associated with the Angolagate affair and died of a sudden infection in Paris.',
   facts=['职业：政治顾问、记者、商人', '身份：法国前总统弗朗索瓦·密特朗之子', '职务：非洲事务顾问（1986—1992）', '死因：感染'],
   factsEn=['French political adviser and journalist', 'Son of François Mitterrand', 'Adviser on African affairs, 1986–1992', 'Died of an infection'],
   source='dead-people.com（2026-12-12）', causeOfDeath='感染', causeCategory='疾病', wikipedia='https://www.dead-people.com/jean-christophe-mitterrand', level='资料汇编·媒体节选'),

 dict(id='20261212-muhammad-syarifuddin', date='2026-12-12', name='穆罕默德·谢里夫丁', nameOrig='Muhammad Syarifuddin', country='印度尼西亚', age=72,
   fields=['军政'], identity='印度尼西亚法学家、最高法院前首席大法官', identityCN='印度尼西亚法学家、最高法院前首席大法官',
   identityEn='Indonesian jurist and former chief justice of the Supreme Court',
   summary='Indonesian jurist who served as chief justice of the Supreme Court from 2020 to 2024, who died at age 72.',
   summaryCN='印度尼西亚最高法院前首席大法官穆罕默德·谢里夫丁于 2026 年 12 月 12 日在雅加达逝世，享年 72 岁。',
   bio='穆罕默德·谢里夫丁（Muhammad Syarifuddin，1954 年 10 月 17 日—2026 年 12 月 12 日），出生于巴图拉贾，印度尼西亚法学家。他毕业于印度尼西亚伊斯兰大学法学专业，1981 年进入司法系统，1984 年首次出任库塔卡内地方法院法官。\n\n他先后在卢布克林高、南雅加达等地方法院任职，曾任万隆地方法院副院长、最高法院监督机构负责人和负责司法事务的副院长。2020 年 4 月 30 日，他出任印度尼西亚最高法院第 14 任首席大法官，任期至 2024 年 10 月 16 日。',
   bioEn='Muhammad Syarifuddin (October 17, 1954 – December 12, 2026) was an Indonesian jurist who served as the 14th chief justice of the Supreme Court of Indonesia from 2020 to 2024. He began his judicial career in 1984 and held senior court posts before leading the Supreme Court.',
   facts=['职业：法学家、法官', '职务：印度尼西亚最高法院第 14 任首席大法官', '任期：2020—2024', '享年：72 岁'],
   factsEn=['Indonesian jurist', '14th chief justice of the Supreme Court', 'Served from 2020 to 2024'],
   source='dead-people.com（2026-12-12）', causeOfDeath='', causeCategory='', wikipedia='https://www.dead-people.com/muhammad-syarifuddin', level='资料汇编·媒体节选'),

 dict(id='20261210-huang-qi', date='2026-12-10', name='黄琦', nameOrig='Huang Qi', country='中国', age=70,
   fields=['文艺'], identity='中国女高音歌唱家、一级演员', identityCN='中国女高音歌唱家、一级演员',
   identityEn='Chinese soprano and first-class performer, retired teacher at Zhejiang Vocational Academy of Art',
   summary='Chinese soprano, first-class performer and vocal music educator, who died at age 70 after an illness.',
   summaryCN='女高音歌唱家、一级演员、浙江艺术职业学院退休教师黄琦因病于 2026 年 12 月 10 日逝世，享年 70 岁。',
   bio='黄琦（1957 年—2026 年 12 月 10 日），中共党员，女高音歌唱家、一级演员、副教授、浙江省教学名师，浙江艺术职业学院退休教师，中国音乐家协会会员，浙江省音乐家协会声乐专业委员会顾问。\n\n1976 年，她考入新疆南疆军区任独唱演员，1980 年获军区文艺汇演最佳演员奖，1982 年获军区文艺汇演声乐比赛一等奖。1986 年转业到浙江艺术学校（浙江艺术职业学院前身）任教，1997 年获浙江省教育厅首届声乐教师专业组比赛金奖，1998 年获浙江省第五届音乐舞蹈节声乐美声组一等奖。她多次担任浙江省金钟奖、青年歌手大赛等赛事评委，几十次获“优秀指导教师”奖，从教近四十年，为多所高等艺术院校输送近百名学生。2026 年 12 月 10 日 10 时 47 分，她在浙江大学医学院附属第一医院因病逝世。',
   bioEn='Huang Qi (1957 – December 10, 2026) was a Chinese soprano, first-class performer and vocal music educator. She joined the Xinjiang Southern Xinjiang Military Region as a solo singer in 1976 and began teaching at Zhejiang Art School in 1986. She trained nearly a hundred students for major music conservatories and died in Hangzhou after an illness at age 70.',
   facts=['职业：女高音歌唱家、一级演员', '任职：浙江艺术职业学院退休教师', '荣誉：浙江省教学名师', '死因：因病'],
   factsEn=['Chinese soprano and first-class performer', 'Retired teacher at Zhejiang Vocational Academy of Art', 'Died after an illness'],
   source='澎湃新闻 / 中国新闻网（2026-12-13）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://news.qq.com/rain/a/20261213A09H8L00', level='媒体讣告'),

 dict(id='20261209-xiao-deming', date='2026-12-09', name='肖德明', nameOrig='Xiao Deming', country='中国', age=92,
   fields=['学术'], identity='中山大学中文系退休教授', identityCN='中山大学中文系退休教授',
   identityEn='Chinese professor of Chinese literature at Sun Yat-sen University, specializing in writing studies',
   summary='Chinese professor of Chinese literature at Sun Yat-sen University, who died at age 92 after an illness.',
   summaryCN='中山大学中国语言文学系退休教师肖德明教授因病于 2026 年 12 月 9 日在广州逝世，享年 92 岁。',
   bio='肖德明（1935 年 8 月 21 日—2026 年 12 月 9 日），女，广东云浮人，中山大学中国语言文学系退休教授。1957 年 9 月考入广西师范学院中文系，1961 年本科毕业后分配到广西教育学院任教；1974 年 10 月调入中山大学中文系任资料员，1983 年 6 月任中文系资料室主任，1988 年 1 月晋升副教授，1995 年 5 月晋升教授，同年 11 月退休。\n\n她主要从事写作学的教学与研究工作，著有《范柏祥新闻作品选评》《大学生写作能力的培养》《范仲淹选集》（合著）等。中山大学中文系发布讣告称，对她的去世表示深切哀悼，遗体告别仪式定于 2026 年 12 月 17 日在广州银河园举行。',
   bioEn='Xiao Deming (August 21, 1935 – December 9, 2026) was a Chinese professor in the Department of Chinese Language and Literature at Sun Yat-sen University. She specialized in writing studies and taught at the university from 1974 until her retirement in 1995. She died in Guangzhou after an illness at age 92.',
   facts=['职业：中文系教授', '任职：中山大学中文系', '研究方向：写作学', '死因：因病'],
   factsEn=['Chinese professor of Chinese literature', 'Taught at Sun Yat-sen University', 'Specialized in writing studies', 'Died after an illness'],
   source='中山大学中文系讣告 / 楚天都市报（2026-12-13）', causeOfDeath='因病', causeCategory='疾病', wikipedia='https://news.qq.com/rain/a/20261213A0C91F00', level='媒体讣告'),
]

CN_DATE = re.compile(r'(\d{4})-(\d{2})-(\d{2})')
def cn_date(date):
    m = CN_DATE.match(str(date or ''))
    return f'{m.group(1)} 年 {int(m.group(2))} 月 {int(m.group(3))} 日' if m else '2026 年'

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
        shutil.copy2(BASE/f, Path(str(BASE/f) + '.before-daily1213-' + ts))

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
        '// 2026 年逝世人物（12-12/13 增量更新；按日期降序）\n'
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
