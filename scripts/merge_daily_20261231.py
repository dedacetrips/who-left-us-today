#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-28 ~ 12-31 逝世人物及中英双语讣告（对齐 Dead-People、Wikipedia 与各大平台）。

来源：Dead-People.com（today / yesterday / Deaths-in-December-2026）、英文维基
《Deaths in 2026》、中文维基《2026年12月逝世人物列表》、中国科学院古脊椎动物与
古人类研究所讣告、复旦大学计算与智能创新学院讣告、台达集团声明、澎湃新闻、
中国青年报、腾讯新闻、中时新闻网、四川省音乐家协会、新疆艺术剧院等（检索于 2026-12-31）。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')
DP = 'https://www.dead-people.com/'


def P(id, date, name, orig, country, age, fields, identity, identityEn,
      desc, descEn, source, level='资料汇编·媒体节选', cause='', wiki='',
      facts=None, factsEn=None, summary=None, summaryEn=None):
    m, d = date.split('-')[1:]
    who_cn = identity if identity.startswith(country) else country + identity
    age_cn = f'{age} 岁' if age else '年龄未公开'
    age_en = f'aged {age}' if age else ''
    cn = f'{name}（{orig}，{age_cn}），{who_cn}，于 2026 年 {int(m)} 月 {int(d)} 日逝世。\n\n{desc}'
    en = f"{orig} ({str(age) if age else 'age not disclosed'}), {identityEn}, died on December {int(d)}, 2026{', ' + age_en if age else ''}.\n\n{descEn}"
    return dict(
        id=id, date=date, name=name, nameOrig=orig, country=country, age=age,
        fields=fields, identity=identity, identityCN=identity, identityEn=identityEn,
        summary=summary or f'{who_cn}{name}（{orig}），{age_cn}。',
        summaryCN=summary or f'{who_cn}{name}于 2026 年 12 月 {int(d)} 日逝世，{age_cn}。',
        summaryEn=summaryEn or f'{identityEn}, died on December {int(d)}, 2026{", " + age_en if age else ""}.',
        bio=cn, bioEn=en,
        facts=facts or ['身份：' + identity, '国籍：' + country, '享年：' + age_cn],
        factsEn=factsEn or [identityEn, country] + ([f'Died at age {age}'] if age else []),
        source=source, causeOfDeath=cause, causeCategory='', wikipedia=wiki,
        level=level,
    )


PEOPLE = [
    # ==================== 12-31 ====================
    P('20261231-zhang-miman', '2026-12-31', '张弥曼', 'Zhang Miman', '中国', 90,
      ['科技', '学术'], '中国科学院院士、古生物学家、古鱼类学中国学派奠基人',
      'Chinese paleontologist and academician of the Chinese Academy of Sciences',
      '1936 年 4 月生于江苏南京，原籍浙江嵊县，1955 年赴莫斯科大学学习，1982 年获瑞典斯德哥尔摩大学博士学位。长期致力于古鱼类学、比较形态学、古地理学与演化生物学研究，曾任中国科学院古脊椎动物与古人类研究所第三、四任所长。她对云南曲靖早泥盆世肉鳍鱼类杨氏鱼的研究证实其不具内鼻孔，有力质疑了「总鳍鱼为四足动物直系祖先」的传统理论，推动学界重新审视脊椎动物登陆过程。曾获罗美尔—辛普森终身成就奖、世界杰出女科学家奖，2021 年获小行星命名。2026 年 12 月 31 日 7 时 04 分因病在北京逝世。',
      'Born in Nanjing in April 1936 with ancestral roots in Shengxian, Zhejiang, she studied at Moscow State University from 1955 and earned a PhD from Stockholm University in 1982. She served as director of the Chinese Academy of Sciences’ Institute of Vertebrate Paleontology and Paleoanthropology and founded the Chinese school of paleoichthyology. Her study of the Early Devonian lobe-finned fish Youngolepis from Qujing, Yunnan, showed it lacked internal nostrils, challenging the long-standing textbook account of how vertebrates moved onto land. She received the Romer-Simpson Lifetime Achievement Award and the L’Oréal-UNESCO Award for Women in Science, and had an asteroid named after her in 2021. She died in Beijing on December 31, 2026.',
      source='中国科学院古脊椎动物与古人类研究所讣告／澎湃新闻／中国青年报（2026-12-31）',
      cause='因病医治无效',
      facts=['职业：古生物学家、古鱼类学家', '荣誉：中国科学院院士、瑞典皇家科学院外籍院士', '代表研究：杨氏鱼与脊椎动物登陆', '享年：90 岁']),

    P('20261231-he-yongbao', '2026-12-31', '何永保', 'He Yongbao', '中国', 93,
      ['科技', '教育'], '中国计算机科学家、复旦大学计算机科学系首任系主任',
      'Chinese computer scientist and founding chair of Fudan University’s Department of Computer Science',
      '1933 年生于上海，中共党员，1958 年毕业于复旦大学物理系并留校任教。1959 年任复旦大学上海市第一个微波实验室主任，1969 年带领师生深入上钢三厂开展自动控制技术革新。1975 年负责筹建复旦大学计算机科学系并任第一、二届系主任，先后选派教师赴卡内基梅隆、麻省理工等校访学，奠定复旦计算机学科在全国高校中的领先地位。长期从事模式识别、智能控制与计算智能研究，曾获国家教委科技进步二等奖。2026 年 12 月 31 日 3 时 43 分在上海新华医院逝世，遵照遗愿丧事从简。',
      'Born in Shanghai in 1933, he graduated in physics from Fudan University in 1958 and remained there to teach. He led the city’s first microwave laboratory at Fudan from 1959 and later worked on automatic control at Shanghai No. 3 Iron and Steel Works. In 1975 he founded Fudan’s Department of Computer Science and served as its first two chairmen, sending faculty to Carnegie Mellon and MIT and building one of China’s leading computer science programs. His research covered pattern recognition, intelligent control and computational intelligence. He died at Xinhua Hospital in Shanghai on December 31, 2026.',
      source='复旦大学计算与智能创新学院讣告／澎湃新闻（2026-12-31）',
      cause='因病医治无效',
      facts=['职业：计算机科学家、教授、博士生导师', '职务：复旦大学计算机科学系首任系主任', '享年：93 岁']),

    P('20261231-pham-tuyen', '2026-12-31', '范宣', 'Phạm Tuyên', '越南', 96,
      ['文艺'], '越南作曲家、越南之声广播电台音乐工作者',
      'Vietnamese composer and radio broadcaster',
      '1930 年 1 月 12 日生于越南平江，父亲为著名报人、学者范琼。1949 年入读陈国峻陆军学校，次年任越南军事儿童学校连长，在军校期间开始作曲，许多早期作品源于军旅生活。越南战争期间主持越南之声广播电台音乐部门，创作大量脍炙人口的歌曲，获胡志明奖。2026 年 12 月 31 日在河内逝世。',
      'Born on January 12, 1930, in Bình Giang, he was the son of the prominent journalist and scholar Phạm Quỳnh. He entered the Trần Quốc Tuấn military school in 1949 and began composing during his years in military schools, drawing on those experiences for many early songs. During the Vietnam War he led music programming at the Voice of Vietnam and became a celebrated songwriter, receiving the Hồ Chí Minh Prize. He died in Hanoi on December 31, 2026.',
      source='Dead-People.com／中文维基百科／越南媒体（2026-12-31）', wiki=DP + 'pham-tuyen',
      facts=['职业：作曲家、广播音乐编辑', '荣誉：胡志明奖', '享年：96 岁']),

    P('20261231-stefka-kucan', '2026-12-31', '什特芙卡·库钱', 'Štefka Kučan', '斯洛文尼亚', 83,
      ['军政'], '斯洛文尼亚前第一夫人（1991—2002）',
      'Slovenian first lady (1991–2002)',
      '斯洛文尼亚首任总统米兰·库钱（Milan Kučan）之妻，1991 年斯洛文尼亚独立后至 2002 年担任第一夫人，长期参与人道主义与公共文化事务。死因未公开，2026 年 12 月 31 日逝世。',
      'Wife of Milan Kučan, Slovenia’s first president, she served as first lady from independence in 1991 until 2002 and was active in humanitarian and cultural causes. Her cause of death was not publicly confirmed. She died on December 31, 2026.',
      source='英文维基百科《Deaths in 2026》／斯洛文尼亚媒体（2026-12-31）',
      facts=['身份：斯洛文尼亚前第一夫人', '任期：1991—2002 年', '享年：83 岁']),

    P('20261231-s-choudhary', '2026-12-31', 'S·乔杜里', 'S. Choudhary', '印度', 78,
      ['体育'], '印度板球裁判',
      'Indian cricket umpire',
      '长期执裁印度国内甲级板球赛事，1993 至 1999 年间 9 次担任一日赛（ODI）国际裁判，其执法经历涵盖男子一级板球与国际限制轮数比赛。死因未公开，2026 年 12 月 31 日逝世。',
      'He umpired first-class cricket in India and stood in nine One Day Internationals between 1993 and 1999. His career spanned domestic first-class cricket and international limited-overs matches. His cause of death was not publicly confirmed; he died on December 31, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-31）', wiki=DP + 's-choudhary',
      facts=['职业：板球裁判', '国际执法：9 场 ODI（1993—1999）', '享年：78 岁']),

    P('20261231-denis-hutchinson', '2026-12-31', '丹尼斯·哈钦森', 'Denis Hutchinson', '南非', 94,
      ['体育'], '南非职业高尔夫球手',
      'South African professional golfer',
      '原名 Denis John Hutchinson，1932 年 3 月 14 日生于南罗得西亚乌姆塔利（今津巴布韦穆塔雷），成年后移居南非。曾代表南非参加英联邦锦标赛与艾森豪威尔杯等业余大赛，1953 年以南非业余赛medianist身份获 Proudfoot 奖杯，并在仍为业余身份时夺得 1959 年南非公开赛冠军，随后转为职业球手。死讯于 2026 年 12 月 31 日公布。',
      'Born Denis John Hutchinson on March 14, 1932, in Umtali, Southern Rhodesia (now Mutare, Zimbabwe), he moved to South Africa as a young adult. He represented South Africa in the Commonwealth Tournament and Eisenhower Trophy, won the Proudfoot Trophy in 1953, and captured the 1959 South African Open while still an amateur before turning professional. His death was announced on December 31, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-31）', wiki=DP + 'denis-hutchinson',
      facts=['职业：高尔夫球手', '代表成绩：1959 年南非公开赛冠军', '享年：94 岁']),

    P('20261231-dabwitso-nkhoma', '2026-12-31', '达布维措·恩科马', 'Dabwitso Nkhoma', '赞比亚', 49,
      ['体育'], '赞比亚足球运动员、前锋',
      'Zambian footballer (striker)',
      '1977 年 7 月 8 日出生，司职前锋，曾效力津巴布韦 Highlanders、赞比亚 Zanaco 等俱乐部，并代表赞比亚国家队出战，退役后仍活跃于赞比亚足坛。死因未公开，2026 年 12 月 31 日逝世。',
      'Born on July 8, 1977, he played as a striker for Highlanders and Zanaco and represented the Zambian national team. His cause of death was not publicly confirmed; he died on December 31, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-31）', wiki=DP + 'dabwitso-nkhoma',
      facts=['职业：足球运动员（前锋）', '效力：Highlanders、Zanaco、赞比亚国家队', '享年：49 岁']),

    # ==================== 12-30 ====================
    P('20261230-bora-cosic', '2026-12-30', '波拉·乔西奇', 'Bora Ćosić', '塞尔维亚', 94,
      ['文艺'], '塞尔维亚—克罗地亚小说家、散文家、翻译家与异议人士',
      'Serbian-Croatian novelist, essayist, translator and dissident',
      '1932 年 4 月 5 日生于萨格勒布，1937 年随家迁居贝尔格莱德，就读于贝尔格莱德大学哲学系，青年时期翻译俄罗斯未来主义诗人，后主编《Mlada kultura》等报刊。自 1962 年起写作约 50 部作品与多部剧本，1970 年以《我的家族在世界革命中的角色》获 NIN 年度小说奖。1990 年代公开批评米洛舍维奇与塞尔维亚民族主义，1992 年移居柏林。曾获施特凡·海姆国际奖、莱比锡欧洲理解图书奖等。死因未公开。',
      'Born in Zagreb on April 5, 1932, he moved to Belgrade in 1937 and studied philosophy at the University of Belgrade. Across a career beginning in 1962 he wrote some 50 books and several plays; his novel The Role of My Family in the World Revolution won the NIN Prize in 1970. An outspoken critic of Slobodan Milošević and Serbian nationalism, he left Belgrade for Berlin in 1992 and later received the Stefan Heym International Award and the Leipzig Book Award for European Understanding. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-30）', wiki=DP + 'bora-cosic',
      facts=['职业：小说家、散文家、翻译家', '代表作：《我的家族在世界革命中的角色》', '享年：94 岁']),

    P('20261230-paula-jacques', '2026-12-30', '宝拉·雅克', 'Paula Jacques', '法国', 77,
      ['文艺', '传媒'], '埃及出生的法国小说家、记者与电台制作人',
      'Egyptian-born French novelist, journalist and radio producer',
      '原名 Paula Abadi，1949 年 5 月 8 日生于开罗。1957 年纳赛尔时期国有化运动中全家被逐出埃及，曾迁居以色列基布兹三年，1961 年赴法国。长期任职法国广播电台与 France Inter，主持文化节目《Cosmopolitaine》，同时创作多部小说，获费米娜奖与皮埃尔·贝努瓦奖。死因未公开。',
      'Born Paula Abadi in Cairo on May 8, 1949, her family was expelled from Egypt during the 1957 nationalizations, lived on an Israeli kibbutz for three years, and moved to France in 1961. She worked as a writer and radio producer for Radio France and France Inter, hosting Cosmopolitaine, and won the Prix Femina and Prix Pierre Benoit. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-30）', wiki=DP + 'paula-jacques',
      facts=['职业：小说家、记者、电台主持人', '任职：France Inter', '享年：77 岁']),

    P('20261230-ron-keeley', '2026-12-30', '罗恩·基利', 'Ron Keeley', '澳大利亚', 82,
      ['文艺'], '澳大利亚摇滚乐队 Radio Birdman 创团鼓手',
      'Australian drummer and founding member of Radio Birdman',
      '1944 年生于珀斯苏比亚科，早年学习古典钢琴，1963 年加入澳大利亚皇家海军后转打鼓。1974 年在悉尼与歌手 Rob Younger、美国吉他手 Deniz Tek 等人共同创立 Radio Birdman，担任鼓手，参与首张专辑《Radios Appear》（1977）；乐队被视为澳大利亚朋克与车库摇滚先驱，2007 年入选 ARIA 名人堂。他还先后参与 The Visitors、The Hitmen，1996 至 2004 年重返 Radio Birdman。晚年居住英国萨里郡，死因未公开。',
      'Born in Subiaco, Perth, in 1944, he trained on piano before switching to drums after joining the Royal Australian Navy in 1963. In Sydney in 1974 he co-founded Radio Birdman with Rob Younger and Deniz Tek, playing on the landmark debut Radios Appear (1977); the band was inducted into the ARIA Hall of Fame in 2007. He also played in The Visitors and The Hitmen and rejoined Radio Birdman from 1996 to 2004. He had been living in Surrey, England; his cause of death was not publicly confirmed.',
      source='Dead-People.com／7NEWS／澳联社／英文维基百科（2026-12-30）',
      facts=['职业：鼓手、乐队创团成员', '乐队：Radio Birdman、The Visitors、The Hitmen', '享年：82 岁']),

    P('20261230-marsden-madoka', '2026-12-30', '马森·马多卡', 'Marsden Madoka', '肯尼亚', 83,
      ['军政'], '肯尼亚政治家、前外交部长、国会议员',
      'Kenyan politician, former Minister of Foreign Affairs and MP',
      '原名 Marsden Herman Madoka，1943 年 3 月 15 日生于姆瓦塔特，早年服役于肯尼亚陆军并晋升少校，1966 年成为首任总统乔莫·肯雅塔的副官。1997—2007 年任国民议会议员，2001—2003 年任外交部长，此前曾任省级行政国务部长，兼具军旅、政务与商界经历。死因未公开。',
      'Born Marsden Herman Madoka in Mwatate on March 15, 1943, he rose to the rank of major in the Kenya Army and became the first aide-de-camp to President Jomo Kenyatta in 1966. He served in Parliament from 1997 to 2007 and as Minister of Foreign Affairs from 2001 to 2003, combining public service with business. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-30）', wiki=DP + 'marsden-madoka',
      facts=['职业：政治家、军人、商人', '职务：国会议员（1997—2007）、外交部长（2001—2003）', '享年：83 岁']),

    P('20261230-bohumil-rohrich', '2026-12-30', '博胡米尔·勒德里赫', 'Bohumil Röhrich', '捷克', 91,
      ['文艺', '传媒'], '捷克流浪民谣歌手、词曲作者与电台主持人',
      'Czech tramp singer-songwriter and radio host',
      '1935 年 11 月 23 日生于比尔森地区多布尔扎尼，在什科达工厂当过车床工，后投身以露营、漫游为主题的捷克「tramp」民谣创作与广播主持，是这一本土音乐文化的重要代表人物。死因未公开。',
      'Born on November 23, 1935, in Dobřany in the Plzeň region, he trained as a lathe operator at Škoda before becoming a prominent voice of Czech tramp music—a folk tradition of camping and wandering—as a singer-songwriter and radio host. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-30）', wiki=DP + 'bohumil-rohrich',
      facts=['职业：民谣歌手、词曲作者、电台主持人', '文化领域：捷克 tramp 民谣', '享年：91 岁']),

    P('20261230-gunvant-shah', '2026-12-30', '贡万特·沙阿', 'Gunvant Shah', '印度', 89,
      ['文艺', '教育'], '印度古吉拉特语作家、专栏作家与教育家',
      'Indian Gujarati writer, columnist and educationist',
      '1937 年 3 月 12 日生于古吉拉特邦苏拉特兰德尔，1957 年获化学学士学位，1959 年于巴罗达玛哈拉贾·萨亚吉拉奥大学获教育学学士，曾任该校教授及密歇根大学教职。毕生以古吉拉特语写作散文与专栏，2008 年获印度莲花士勋章（Padma Shri）及 Ranjitram 金月奖。死因未公开。',
      'Born on March 12, 1937, in Rander, Surat, he earned a B.Sc. in chemistry in 1957 and a B.Ed. from Maharaja Sayajirao University of Baroda in 1959, later teaching there and at the University of Michigan. A prolific Gujarati essayist and columnist, he received the Padma Shri and the Ranjitram Suvarna Chandrak. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-30）', wiki=DP + 'gunvant-shah',
      facts=['职业：作家、专栏作家、教育家', '荣誉：莲花士勋章（Padma Shri）', '享年：89 岁']),

    P('20261230-jerzy-strzelczyk', '2026-12-30', '耶日·斯特热尔奇克', 'Jerzy Strzelczyk', '波兰', 85,
      ['学术'], '波兰中世纪史学家、波兹南亚当·密茨凯维奇大学教授',
      'Polish medieval historian and professor at Adam Mickiewicz University',
      '1941 年 12 月 24 日生于波兹南，长期任教于亚当·密茨凯维奇大学，研究聚焦波兰国家起源与原罗马帝国疆域上兴起的蛮族王国，著述与教学并重。曾获波兰科学基金会奖、扬·德乌戈什奖及波兰复兴勋章军官级。死因未公开。',
      'Born in Poznań on December 24, 1941, he studied and taught at Adam Mickiewicz University. His research focused on the origins of the Polish state and the barbarian kingdoms that emerged on former Roman territory. He received the Foundation for Polish Science Prize, the Jan Długosz Award and the Officer’s Cross of the Order of Polonia Restituta. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-30）', wiki=DP + 'jerzy-strzelczyk',
      facts=['职业：中世纪史学家、大学教授', '研究：波兰国家起源、蛮族王国', '享年：85 岁']),

    P('20261230-eduardo-vassoura', '2026-12-30', '爱德华多·瓦苏拉', 'Eduardo Vassoura', '巴西', 68,
      ['体育'], '巴西弗拉门戈俱乐部前足球总监、体育高管',
      'Brazilian sports director at CR Flamengo',
      '本名爱德华多·莫赖斯·德·卡瓦略（Eduardo Moraes de Carvalho），人称「瓦苏拉」。2003 年在埃利奥·费拉斯任内出任弗拉门戈足球总监，2010—2012 年在帕特里夏·阿莫林任内担任主席顾问兼筹款总监，2012 年协助俱乐部结清与票务合作方的 1240 万雷亚尔债务。近年来与癌症斗争，家人未公布具体死因，2026 年 12 月 30 日在巴西逝世。',
      'Born Eduardo Moraes de Carvalho and known as Vassoura, he served as Flamengo’s football director in 2003 and later as advisor and fundraising director from 2010 to 2012, helping the club settle a 12.4 million reais ticketing debt in 2012. He had fought cancer in recent years; his family did not disclose a specific cause of death. He died on December 30, 2026.',
      source='腾讯新闻／巴西《环球体育》／英文维基百科（2026-12-30）',
      facts=['职业：足球俱乐部高管', '效力：弗拉门戈（足球总监、主席顾问）', '享年：68 岁']),

    P('20261230-gene-yoon', '2026-12-30', '尹润洙', 'Gene Yoon', '韩国', 81,
      ['商业'], '韩国企业家、Fila 与 Misto Holdings 掌门人',
      'South Korean businessman, CEO of Fila and honorary chairman of Misto Holdings',
      '原名 윤윤수（Yoon Yoon-su），1945 年 9 月 9 日生于华城，毕业于韩国外国语大学政治外交系。早年在韩国航运公司、JC Penney 与和成公司任职，1980 年代起接手 Fila 韩国业务并将其发展为全球运动品牌，长期担任 Fila CEO 与 Misto Holdings 名誉董事长，被视为韩国「工薪族传奇」式的企业家。死因未公开。',
      'Born Yoon Yoon-su in Hwaseong on September 9, 1945, he graduated from Hankuk University of Foreign Studies and worked at Korea Shipping Corporation and JC Penney before taking charge of Fila’s Korean business in the 1980s. He built Fila into a global sportswear brand and served as CEO and later honorary chairman of Misto Holdings. His cause of death was not publicly confirmed.',
      source='Dead-People.com／中文维基百科／英文维基百科（2026-12-30）', wiki=DP + 'gene-yoon',
      facts=['职业：企业家、投资人', '职务：Fila CEO、Misto Holdings 名誉董事长', '享年：81 岁']),

    P('20261230-cheng-chonghua', '2026-12-30', '郑崇华', 'Cheng Chong-hua', '中国台湾', 92,
      ['商业', '公益'], '中国台湾企业家、台达电子创办人暨荣誉董事长',
      'Taiwan, China businessman and founder of Delta Electronics',
      '生于福建建瓯，1949 年赴中国台湾，1959 年毕业于成功大学电机系，曾任职亚洲航空与美商精密电子公司。1971 年以 15 名员工在台北县新庄创立台达电子，从电视线圈、交换式电源供应器起步，发展为全球电源管理与散热解决方案龙头，2002 年成为全球交换式电源供应器市占第一。他将「环保、节能、爱地球」定为经营使命，1990 年设立台达电子文教基金会，推动能源教育与绿建筑，被称为「环保教父」。2026 年 12 月 30 日在亲人陪伴下安详辞世，遵照遗愿不发讣闻、不办公祭。',
      'Born in Jian’ou, Fujian, he moved to Taiwan, China in 1949 and graduated in electrical engineering from National Cheng Kung University in 1959. He founded Delta Electronics in 1971 with 15 employees in Xinzhuang, building it from television coils and switching power supplies into a global leader in power management and thermal solutions. He championed the mission “Environmental Protection, Energy Saving, Earth Care,” established the Delta Electronics Foundation in 1990, and was widely known as the “godfather of environmentalism” in Taiwan, China. He died peacefully on December 30, 2026, surrounded by family.',
      source='台达集团声明／中时新闻网／经济日报（2026-12-30）',
      facts=['职业：企业家、台达电子创办人', '理念：环保、节能、爱地球', '享年：92 岁']),

    # ==================== 12-29 ====================
    P('20261229-felipe-arizmendi', '2026-12-29', '费利佩·阿里斯门第·埃斯基维尔', 'Felipe Arizmendi Esquivel', '墨西哥', 86,
      ['宗教'], '墨西哥罗马天主教枢机、圣克里斯托瓦尔-德拉斯卡萨斯教区荣休主教',
      'Mexican Roman Catholic cardinal and bishop emeritus of San Cristóbal de Las Casas',
      '1940 年 5 月 1 日生于墨西哥州科阿特佩克-哈里纳斯，1991 年任塔帕丘拉教区主教，2000 年调任恰帕斯州圣克里斯托瓦尔-德拉斯卡萨斯教区主教，2017 年荣休，以关注原住民权益与牧灵工作著称。2020 年 11 月 28 日由教宗方济各擢升为枢机，亦著有多部宗教著作。死因未公开。',
      'Born on May 1, 1940, in Chiltepec de Hidalgo, Mexico State, he was bishop of Tapachula from 1991 to 2000 and bishop of San Cristóbal de Las Casas from 2000 to 2017, known for his advocacy for Indigenous communities. Pope Francis elevated him to the cardinalate on November 28, 2020. He was also the author of several pastoral books. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-29）', wiki=DP + 'felipe-arizmendi-esquivel',
      facts=['身份：天主教枢机主教', '职务：圣克里斯托瓦尔-德拉斯卡萨斯主教（2000—2017）', '享年：86 岁']),

    P('20261229-s-k-bansal', '2026-12-29', 'S·K·班萨尔', 'S. K. Bansal', '印度', 86,
      ['体育'], '印度板球裁判',
      'Indian cricket umpire',
      '原名 Shyam Kumar Bansal，1940 年 7 月 7 日生于德里。1993—2001 年执裁 6 场男子测试赛与 30 场男子一日赛，另执法 1 场女子测试赛与 2 场女子一日赛，国际赛事执法总计 39 场，亦长期活跃于印度国内板球。因中风并发症逝世（英文维基列为 12 月 29 日，Dead-People 列为 12 月 30 日）。',
      'Born Shyam Kumar Bansal in Delhi on July 7, 1940, he officiated six men’s Test matches and 30 men’s One Day Internationals from 1993 to 2001, plus one women’s Test and two women’s ODIs, for 39 international appointments in total. He died from complications of a stroke; Wikipedia lists December 29 while Dead-People.com reports December 30, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-29/30）', wiki=DP + 's-k-bansal',
      cause='中风并发症', facts=['职业：板球裁判', '国际执法：39 场（含 6 场测试赛）', '享年：86 岁']),

    P('20261229-sitara-begum', '2026-12-29', '西塔拉·贝古姆', 'Sitara Begum', '孟加拉国', 80,
      ['军政', '医药'], '孟加拉国医生、陆军军官、1971 年独立战争老兵',
      'Bangladeshi physician, army officer and 1971 Liberation War veteran',
      '1946 年 9 月 5 日生于加尔各答，毕业于达卡圣十字学院与达卡医学院，1970 年获委任为巴基斯坦陆军医疗队中尉，派驻科米拉军营。1971 年孟加拉国独立战争期间投身战地救护，是仅有的两位获「Bir Protik」英勇勋章的女性之一，战后继续从事医疗与军旅服务。死因未公开。',
      'Born in Kolkata on September 5, 1946, she graduated from Holy Cross College and Dhaka Medical College and was commissioned a lieutenant in the Pakistan Army Medical Corps in 1970. She served in the 1971 Liberation War and was one of only two women awarded the Bir Protik gallantry honour. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'sitara-begum',
      facts=['职业：医生、陆军军官', '荣誉：Bir Protik 勋章', '享年：80 岁']),

    P('20261229-diogenes', '2026-12-29', '迪奥杰内斯', 'Diógenes', '巴西', 25,
      ['体育'], '巴西足球运动员、桑托斯队门将',
      'Brazilian footballer and Santos goalkeeper',
      '原名 Diógenes Vinicius da Silva，2001 年 1 月 6 日生于圣保罗州伊塔佩塞里卡-达塞拉，青训曾效力塔博昂-达塞拉、国际与阿瓦伊，最初司职中后卫后改任门将，2020 年加盟桑托斯。2026 年 12 月 29 日在阿马桑杜斯布济乌斯（Armação dos Búzios）快艇事故中失踪，当日 12 时 37 分确认身亡，事故另致三人遇难。',
      'Born Diógenes Vinicius da Silva on January 6, 2001, in Itapecerica da Serra, São Paulo, he began as a centre-back before converting to goalkeeper, playing youth football for Taboão da Serra, Internacional and Avaí before joining Santos in 2020. He died following a speedboat accident in Armação dos Búzios on December 29, 2026, which also claimed three other lives.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-29）', wiki=DP + 'diogenes-footballer-born-2001',
      cause='快艇事故', facts=['职业：足球运动员（门将）', '效力：桑托斯', '死因：快艇事故', '享年：25 岁']),

    P('20261229-julian-herranz-casado', '2026-12-29', '胡利安·埃兰斯·卡萨多', 'Julián Herranz Casado', '西班牙', 96,
      ['宗教'], '西班牙罗马天主教枢机、教廷立法文书部荣休主席',
      'Spanish Roman Catholic cardinal and former president of the Dicastery for Legislative Texts',
      '1930 年 3 月 31 日生于西班牙巴埃纳，1949 年加入主业会，获巴塞罗那大学与纳瓦拉大学医学博士及圣托马斯·阿奎那宗座大学教会法博士学位，1955 年晋铎。长期在罗马教廷任职，1994—2007 年任教廷立法文书部（原法典解释委员会）主席，2003 年擢升枢机，以教会法学识著称。死因未公开。',
      'Born in Baena on March 31, 1930, he joined Opus Dei in 1949, earned doctorates in medicine from the Universities of Barcelona and Navarre and in canon law from the Pontifical University of Saint Thomas Aquinas, and was ordained in 1955. He served as president of the Dicastery for Legislative Texts from 1994 to 2007 and was made a cardinal in 2003. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-29）', wiki=DP + 'julian-herranz-casado',
      facts=['身份：天主教枢机主教', '职务：教廷立法文书部主席（1994—2007）', '享年：96 岁']),

    P('20261229-jaime-eulert', '2026-12-29', '海梅·尤莱尔特', 'Jaime Eulert', '秘鲁', 74,
      ['体育'], '秘鲁残奥游泳冠军',
      'Peruvian Paralympic champion swimmer',
      '原名 Jaime Allan Eulert Pinto，人称「Jimmy」，1952 年 1 月 1 日生于玻利维亚拉巴斯。青年时因在乔里约斯区骑摩托车被汽车撞伤致四肢瘫痪，此后转战残疾人游泳，代表秘鲁参加国际赛事，在 1996 年亚特兰大与 2000 年悉尼两届残奥会夺冠，被誉为秘鲁最成功的残奥运动员。死因未公开。',
      'Born Jaime Allan Eulert Pinto in La Paz, Bolivia, on January 1, 1952, and known as “Jimmy,” he became quadriplegic after a motorcycle collision in Chorrillos. He went on to compete in para swimming for Peru and won Paralympic gold in 1996 and 2000, becoming his country’s most decorated Paralympian. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'jaime-eulert',
      facts=['职业：残奥游泳运动员', '成绩：1996、2000 年残奥会冠军', '享年：74 岁']),

    P('20261229-malcolm-greenslade', '2026-12-29', '马尔科姆·格林斯莱德', 'Malcolm Greenslade', '澳大利亚', 78,
      ['体育'], '澳大利亚澳式足球运动员',
      'Australian rules footballer',
      '1948 年 6 月 17 日出生，就读于昂利高中，先后效力南澳联赛（SANFL）的 Sturt、Glenelg 与维州联赛（VFL）的 Richmond。在 Jack Oatey 执教下随 Sturt 三夺总冠军，七次荣膺队内最佳射手，四次代表南澳出战；1969 年 SANFL 总决赛独进 9 球，追平赛事纪录。死讯于 2026 年 12 月 29 日公布。',
      'Born on June 17, 1948, he played for Sturt and Glenelg in the SANFL and Richmond in the VFL. Under coach Jack Oatey he won three premierships with Sturt, led the club’s goalkicking seven times, represented South Australia four times, and kicked nine goals in the 1969 SANFL Grand Final, equalling the competition record. His death was announced on December 29, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'malcolm-greenslade',
      facts=['职业：澳式足球运动员', '效力：Sturt、Glenelg、Richmond', '享年：78 岁']),

    P('20261229-alain-jerome', '2026-12-29', '阿兰·热罗姆', 'Alain Jérôme', '法国', 90,
      ['传媒', '影视'], '法国记者、电视节目主持人',
      'French journalist and television presenter',
      '原名 Alain Philippe Jérôme，1936 年 3 月 17 日生于巴黎第九区，毕业于巴黎高等新闻学院，长期任职法国公共电视台 Antenne 2。以主持辩论节目《Les Dossiers de l’écran》与女性节目《Aujourd’hui Madame》闻名，是法国电视史上具代表性的公共广播主持人之一。因癌症在巴黎逝世。',
      'Born Alain Philippe Jérôme in Paris’s 9th arrondissement on March 17, 1936, he trained at the École supérieure de journalisme de Paris and worked for Antenne 2. He became known for hosting flagship public-television programmes Les Dossiers de l’écran and Aujourd’hui Madame. He died of cancer in Paris on December 29, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'alain-jerome',
      cause='癌症', facts=['职业：记者、电视主持人', '代表作：《Les Dossiers de l’écran》', '享年：90 岁']),

    P('20261229-paul-jorion', '2026-12-29', '保罗·约里昂', 'Paul Jorion', '比利时', 80,
      ['社科', '学术'], '比利时经济学家、人类学家与社会学家',
      'Belgian economist, anthropologist and sociologist',
      '1946 年 7 月 22 日生于布鲁塞尔伊克塞尔，就读于布鲁塞尔自由大学，研究横跨认知科学、人类学与经济社会问题，曾任职剑桥大学、联合国粮农组织、BT 集团、富国银行及布鲁塞尔自由大学等。著有七部关于资本主义经济的著作，以较早预警 2008 年金融危机著称，长期在法国撰写财经博客。死因未公开。',
      'Born in Ixelles on July 22, 1946, he studied at the Université libre de Bruxelles and worked across cognitive science, anthropology and economic sociology, with appointments at Cambridge, the UN Food and Agriculture Organization, BT Group and Wells Fargo. He wrote seven books on capitalist economics and was noted for anticipating the 2008 financial crisis. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'paul-jorion',
      facts=['职业：经济学家、人类学家、社会学家', '观点：较早预警 2008 年金融危机', '享年：80 岁']),

    P('20261229-sidney-kimmel', '2026-12-29', '西德尼·金梅尔', 'Sidney Kimmel', '美国', 98,
      ['影视', '商业'], '美国电影制片人、企业家与慈善家',
      'American film producer, businessman and philanthropist',
      '1928 年 1 月 16 日生于费城出租车司机家庭，曾就读天普大学，后投身服装业并创立 Jones New York，同时以 Sidney Kimmel Entertainment 参与电影投资与制片，作品包括《纽约提喻法》《赴汤蹈火》《林肯律师》等，并长期资助癌症研究与教育。死因未公开。',
      'Born in Philadelphia on January 16, 1928, to a taxi driver, he attended Temple University before building a career in apparel with Jones New York and producing films through Sidney Kimmel Entertainment, including Synecdoche, New York, Hell or High Water and The Lincoln Lawyer. He was also a major philanthropist supporting cancer research and education. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-29）', wiki=DP + 'sidney-kimmel',
      facts=['职业：电影制片人、企业家、慈善家', '代表作：《纽约提喻法》《赴汤蹈火》', '享年：98 岁']),

    P('20261229-bill-landis', '2026-12-29', '比尔·兰迪斯', 'Bill Landis', '美国', 84,
      ['体育'], '美国职业棒球投手',
      'American professional baseball pitcher',
      '原名 William Henry Landis，1942 年 10 月 8 日生于加利福尼亚州汉福德，左投手，1961 年被堪萨斯城运动家队签下，1963 年完成大联盟首秀，1967—1969 年效力波士顿红袜，共出战 102 场大联盟比赛，此后继续在小联盟投球。死因未公开。',
      'Born William Henry Landis in Hanford, California, on October 8, 1942, he was a left-handed pitcher signed by the Kansas City Athletics in 1961. He made his major-league debut in 1963 and appeared in 102 MLB games, mainly with the Boston Red Sox from 1967 to 1969, before continuing in the minors. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'bill-landis',
      facts=['职业：MLB 投手', '效力：堪萨斯城运动家、波士顿红袜', '享年：84 岁']),

    P('20261229-philomena-lee', '2026-12-29', '菲洛梅娜·李', 'Philomena Lee', '爱尔兰', 93,
      ['公益', '社会'], '爱尔兰收养权利活动家、电影《菲洛梅娜》原型',
      'Irish adoption rights advocate and subject of the film Philomena',
      '原名 Annie Philomena Lee，1933 年 3 月 24 日生于爱尔兰利默里克郡纽卡斯尔韦斯特。年轻时在肖恩·罗斯修女院生下儿子迈克尔·赫斯，孩子被安排收养，她此后数十年寻子未果。2009 年记者 Martin Sixsmith 将她的经历写成《菲洛梅娜失散的孩子》，2013 年改编为电影《菲洛梅娜》，由朱迪·丹奇主演并获四项奥斯卡提名。她随后创立 The Philomena Project，推动收养法改革与历史真相公开。死因未公开。',
      'Born Annie Philomena Lee in Newcastle West, County Limerick, on March 24, 1933, she gave birth to Michael Hess at the Sean Ross Abbey mother-and-baby home, from which he was placed for adoption. Her decades-long search inspired Martin Sixsmith’s 2009 book The Lost Child of Philomena Lee and the 2013 film Philomena, starring Judi Dench, which earned four Academy Award nominations. She founded The Philomena Project to campaign for adoption-rights reform. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-29）', wiki=DP + 'philomena-lee',
      facts=['身份：收养权利活动家', '相关作品：《菲洛梅娜》（2013）', '享年：93 岁']),

    P('20261229-jonathan-massaquoi', '2026-12-29', '乔纳森·马萨奎', 'Jonathan Massaquoi', '利比里亚', 38,
      ['体育'], '美式橄榄球线卫、亚特兰大猎鹰队选中球员',
      'American football linebacker drafted by the Atlanta Falcons',
      '1988 年 5 月 11 日生于美国佐治亚州劳伦斯维尔，利比里亚裔，高中就读 Central Gwinnett，先后在巴特勒县社区学院与特洛伊大学打球，两个赛季贡献 128 次擒抱与 19.5 次擒杀。2012 年 NFL 选秀第五轮被亚特兰大猎鹰队选中。死因未公开。',
      'Born on May 11, 1988, in Lawrenceville, Georgia, of Liberian descent, he played at Central Gwinnett High School, Butler County Community College and Troy University, where he recorded 128 tackles and 19.5 sacks in two seasons. The Atlanta Falcons selected him in the fifth round of the 2012 NFL Draft. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'jonathan-massaquoi',
      facts=['职业：美式橄榄球线卫', '选秀：2012 年第五轮，亚特兰大猎鹰', '享年：38 岁']),

    P('20261229-hor-namhong', '2026-12-29', '贺·南洪', 'Hor Namhong', '柬埔寨', 91,
      ['军政'], '柬埔寨外交官、前副首相兼外交部长',
      'Cambodian diplomat, former Deputy Prime Minister and Minister of Foreign Affairs',
      '1935 年 11 月 15 日生于金边，毕业于柬埔寨皇家行政学院外交系，后获巴黎大学法学硕士及欧洲高等国际研究学院文凭。1967—1973 年任柬埔寨驻巴黎使馆外交官，长期主管外交事务，1998—2018 年任国会议员，2004—2023 年任副首相，并两度出任外交部长，是柬埔寨政坛任职最久的外交人物之一。死因未公开。',
      'Born in Phnom Penh on November 15, 1935, he studied diplomacy at Cambodia’s École royale d’administration before earning a law master’s in Paris. He served at the Cambodian embassy in Paris from 1967 to 1973, was a member of Parliament from 1998 to 2018, Deputy Prime Minister from 2004 to 2023, and twice Minister of Foreign Affairs. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-29）', wiki=DP + 'hor-namhong',
      facts=['职业：外交官、政治家', '职务：副首相（2004—2023）、外交部长', '享年：91 岁']),

    P('20261229-shigeru-saeki', '2026-12-29', '佐伯希格鲁', 'Shigeru Saeki', '日本', 57,
      ['体育', '传媒'], '日本综合格斗推广人、Deep 赛事总裁',
      'Japanese mixed martial arts promoter and president of Deep',
      '1969 年 6 月 24 日生于富山县，早年作为体育摄影记者任职多家媒体，后转入综合格斗推广。2001 年出任日本 MMA 赛事 Deep 总裁并长期执掌，2007 年 Dream Stage Entertainment 解散后继续领导 Deep，还曾任 Pride Bushido 公关总监。死因未公开。',
      'Born in Toyama Prefecture on June 24, 1969, he worked as a sports photojournalist before moving into mixed martial arts promotion. He became president of Deep in 2001 and continued leading the organization after Dream Stage Entertainment dissolved in 2007, also serving as public relations director for Pride Bushido. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'shigeru-saeki',
      facts=['职业：综合格斗推广人、体育记者', '职务：Deep 总裁', '享年：57 岁']),

    P('20261229-vadim-sharifijanov', '2026-12-29', '瓦季姆·沙里菲亚诺夫', 'Vadim Sharifijanov', '俄罗斯', 51,
      ['体育'], '俄罗斯冰球运动员、NHL 前锋',
      'Russian ice hockey player for the New Jersey Devils and Vancouver Canucks',
      '1975 年 12 月 23 日生于乌法，1992 年欧洲 U18 锦标赛 6 场攻入 8 球并入选最佳阵容，1994 年 NHL 选秀首轮第 25 顺位被新泽西魔鬼队选中，曾效力乌法萨拉瓦特、新泽西魔鬼与温哥华加人。因心脏骤停在中国香港逝世。',
      'Born in Ufa on December 23, 1975, he scored eight goals in six games at the 1992 European U18 Championships and was selected 25th overall by the New Jersey Devils in the 1994 NHL Draft. He played for Salavat Yulaev Ufa, the Devils and the Vancouver Canucks. He died of cardiac arrest in Hong Kong, China, on December 29, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'vadim-sharifijanov',
      cause='心脏骤停', facts=['职业：冰球运动员（右边锋）', '效力：新泽西魔鬼、温哥华加人、乌法萨拉瓦特', '死因：心脏骤停', '享年：51 岁']),

    P('20261229-joel-a-tarr', '2026-12-29', '乔尔·A·塔尔', 'Joel A. Tarr', '美国', 92,
      ['学术'], '美国城市与环境史学家、卡内基梅隆大学荣休教授',
      'American urban and environmental historian at Carnegie Mellon University',
      '1934 年生于新泽西州泽西城，罗格斯大学学士、硕士，1963 年获西北大学博士学位，1967 年加入卡内基梅隆大学历史系，1990 年任城市与环境历史及政策讲席教授，后荣休。研究聚焦城市基础设施、技术系统与生态环境的长期演变，著述影响美国环境史学科发展。死因未公开。',
      'Born in Jersey City, New Jersey, in 1934, he earned degrees from Rutgers and a doctorate from Northwestern in 1963 before joining Carnegie Mellon’s history faculty in 1967. He became the Richard S. Caliguiri University Professor of Urban and Environmental History and Policy in 1990, studying urban infrastructure, technological systems and environmental change. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'joel-a-tarr',
      facts=['职业：历史学家、大学教授', '研究：城市史、环境史', '享年：92 岁']),

    P('20261229-viktor-ugryumov', '2026-12-29', '维克托·乌格柳莫夫', 'Viktor Ugryumov', '俄罗斯', 87,
      ['体育'], '苏联马术运动员、1980 年奥运会盛装舞步团体金牌得主',
      'Soviet equestrian and 1980 Olympic team dressage champion',
      '1939 年 8 月 12 日生于哈巴罗夫斯克，1972—1981 年代表苏联参加盛装舞步比赛，1980 年莫斯科奥运会随苏联队夺得盛装舞步团体金牌，获苏联「荣誉体育大师」称号与人民友谊勋章，退役后曾任教练。死讯于 2026 年 12 月 29 日公布。',
      'Born in Khabarovsk on August 12, 1939, he competed in dressage from 1972 to 1981 and won team dressage gold for the Soviet Union at the 1980 Moscow Olympics. He was named Honoured Master of Sports of the USSR and received the Order of Friendship of Peoples. His death was announced on December 29, 2026.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-29）', wiki=DP + 'viktor-ugryumov',
      facts=['职业：盛装舞步骑手、教练', '荣誉：1980 年奥运会团体金牌', '享年：87 岁']),

    P('20261229-russ-winstanley', '2026-12-29', '拉斯·温斯坦利', 'Russ Winstanley', '英国', 74,
      ['文艺', '传媒'], '英国 DJ、Wigan Casino「北方灵魂乐」代表人物',
      'English DJ and radio presenter associated with Wigan Casino',
      '1952 年 10 月生于兰开夏郡威根，毕业于威根文法学校。1973 年 9 月 23 日策划 Wigan Casino 的「Soul Allnighters」通宵舞会并担任驻场 DJ，在其运营的八年间超过四百万人次到场，成为 Northern Soul 文化的核心地标。场馆关闭后继续活跃于广播界，先后主持 BBC GMR 与曼彻斯特 XFM 节目。死讯于 2026 年 12 月 29 日公布。',
      'Born in October 1952 in Beech Hill, Wigan, Lancashire, he devised the Soul Allnighters at Wigan Casino on September 23, 1973 and became its resident DJ. More than four million people attended before the venue closed in 1981, making him a central figure of Northern Soul. He later hosted programmes on BBC GMR and XFM Manchester. His death was announced on December 29, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'russ-winstanley',
      facts=['职业：DJ、电台主持人', '代表：Wigan Casino Northern Soul 通宵舞会', '享年：74 岁']),

    P('20261229-stanislovas-zvirgzdas', '2026-12-29', '斯坦尼斯洛瓦斯·日尔格兹达斯', 'Stanislovas Žvirgždas', '立陶宛', 85,
      ['文艺'], '立陶宛摄影师、摄影史学家',
      'Lithuanian photographer and photography historian',
      '1941 年 9 月 13 日生于巴尔比耶尔基斯，1960—1961 年就读维尔纽斯大学历史系，因参与升起被禁的立陶宛国旗被判服苦役，至 1965 年在莫尔多瓦 Dubravlag 劳改营服刑。1972 年在莫斯科大众艺术大学学习摄影，此后以风景摄影与摄影史研究知名，获立陶宛国家奖。死因未公开。',
      'Born in Balbieriškis on September 13, 1941, he studied history at Vilnius University before being sentenced to labour camps for participating in the raising of the banned Lithuanian flag, serving until 1965 in Mordovia. He studied photography in Moscow in 1972 and became known for landscape work and photography history, receiving the Lithuanian National Prize. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'stanislovas-zvirgzdas',
      facts=['职业：摄影师、摄影史学家', '荣誉：立陶宛国家奖', '享年：85 岁']),

    P('20261229-carmen-salvino', '2026-12-29', '卡门·萨尔维诺', 'Carmen Salvino', '美国', 93,
      ['体育'], '美国十瓶保龄球名将、PBA 创始成员',
      'American ten-pin bowler and founding member of the PBA',
      '1933 年 11 月 23 日生于芝加哥，11 岁因在街边见到一只球瓶而接触保龄球。作为职业保龄球协会（PBA）创始成员，以「PBA 原初表演家」著称，右手投球，共夺 17 个 PBA 巡回赛冠军，包括 1962 年击败唐·卡特夺冠的 PBA 全国锦标赛，另获两个 PBA 元老赛冠军。死因未公开。',
      'Born in Chicago on November 23, 1933, he discovered bowling at age 11 after spotting a pin outside a community centre. A founding member of the Professional Bowlers Association known as “PBA’s Original Showman,” he won 17 PBA Tour titles including the 1962 PBA National Championship, plus two Senior Tour titles. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-29）', wiki=DP + 'carmen-salvino',
      facts=['职业：职业保龄球运动员', '成绩：17 个 PBA 巡回赛冠军', '享年：93 岁']),

    P('20261229-zhang-long', '2026-12-29', '张龙', 'Zhang Long', '中国', 79,
      ['文艺'], '中国作曲家、四川省音乐家协会原副主席',
      'Chinese composer and former vice-chairman of the Sichuan Musicians Association',
      '1947 年 9 月生于吉林省吉林市，1969 年毕业于四川音乐学院管弦系，师从白天保，终身享受国务院政府特殊津贴。未满 17 岁即担任四川省庆祝新中国成立 15 周年 200 人管乐队总指挥，代表作《哈雷彗星，你好》《奋进腰鼓》《十子闹佛》多次获全国音乐作品评奖大奖。2026 年 12 月 29 日 16 时 50 分因病在成都逝世。',
      'Born in Jilin City, Jilin Province, in September 1947, he graduated from the Sichuan Conservatory of Music in 1969 and received a lifetime State Council special allowance. He conducted a 200-piece wind band for Sichuan’s National Day celebrations before turning 17, and won national awards for works including Hello, Halley’s Comet and Striding Waist Drum. He died in Chengdu on December 29, 2026.',
      source='四川省音乐家协会讣告／腾讯新闻（2026-12-30）', cause='因病',
      facts=['职业：作曲家、指挥', '职务：四川省音乐家协会原副主席', '享年：79 岁']),

    P('20261229-kurash-rejep', '2026-12-29', '库来西·热介甫', 'Kurash Rejep', '中国', 72,
      ['文艺'], '中国舞蹈表演艺术家、一级导演、新疆艺术剧院创作研究室原主任',
      'Chinese dance artist and first-class director at the Xinjiang Arts Theatre',
      '新疆艺术剧院创作研究室原主任、著名舞蹈表演艺术家、一级导演，享受国务院政府特殊津贴专家。2026 年 12 月 29 日突发疾病逝世，追悼会于 12 月 30 日在乌鲁木齐市花儿沟公墓告别厅举行。',
      'Former director of the creative research office of the Xinjiang Arts Theatre, he was a celebrated dance performer and first-class director who received a State Council special allowance. He died suddenly on December 29, 2026; a memorial service was held on December 30 in Urumqi.',
      source='新疆艺术剧院讣告／腾讯新闻（2026-12-29）', cause='突发疾病',
      facts=['职业：舞蹈表演艺术家、一级导演', '单位：新疆艺术剧院', '享年：72 岁']),

    P('20261229-jiang-dongheng', '2026-12-29', '江东恒', 'Kō Tōkō', '日本', 84,
      ['司法', '其他'], '日本死刑犯',
      'Japanese death-row inmate',
      '1997 年在大阪府堺市杀害一对商人夫妇，被判强盗杀人罪死刑，长期关押于大阪拘留所。2026 年 12 月 29 日在狱中因慢性心脏衰竭病逝。',
      'Sentenced to death for robbery-murder of a businessman and his wife in Sakai, Osaka Prefecture, in 1997, he died in custody of chronic heart failure on December 29, 2026.',
      source='中文维基百科《2026年12月逝世人物列表》／日本媒体（2026-12-29）',
      cause='慢性心脏衰竭', facts=['身份：死刑犯', '死因：慢性心脏衰竭', '享年：84 岁']),

    # ==================== 12-28 补充 ====================
    P('20261228-paddy-barry', '2026-12-28', '帕迪·巴里', 'Paddy Barry', '爱尔兰', 85,
      ['体育'], '爱尔兰板棍球运动员、实验室技术员',
      'Irish hurler and laboratory technician',
      '原名 Patrick Barry，1941 年 8 月 27 日生于科克 The Lough 区，17 岁进入科克青年队，1963 年以门将身份完成成年组冠军赛首秀。曾两夺全爱尔兰冠军、四夺芒斯特省冠军与四次全国板棍球联赛冠军，俱乐部效力 St. Vincent’s 并关联 Seandún。死讯于 2026 年 12 月 29 日公布。',
      'Born Patrick Barry in The Lough, Cork, on August 27, 1941, he made his senior championship debut as a goalkeeper in 1963 and won two All-Ireland medals, four Munster medals and four National Hurling League medals with Cork, plus an intermediate title with St. Vincent’s. His death was announced on December 29, 2026.',
      source='Dead-People.com／英文维基百科（2026-12-28/29）', wiki=DP + 'paddy-barry-st-vincents-hurler',
      facts=['职业：板棍球运动员（门将）', '荣誉：2 次全爱尔兰冠军', '享年：85 岁']),

    P('20261228-des-bell', '2026-12-28', '德斯·贝尔', 'Des Bell', '澳大利亚', 103,
      ['体育'], '澳大利亚澳式足球运动员、墨尔本俱乐部名宿',
      'Australian rules footballer for Melbourne',
      '原名 Desmond Clyde Bell，1923 年 5 月 23 日生于维多利亚州克雷斯威克，二战期间作为澳大利亚陆军炮兵海外服役，战后在 VFL 效力墨尔本足球俱乐部，2021 年时为该俱乐部在世最年长的退役球员。死因未公开。',
      'Born Desmond Clyde Bell in Creswick, Victoria, on May 23, 1923, he served overseas as a gunner in the Australian Army during the Second World War and played VFL football for Melbourne. By October 2021 he was the club’s oldest living past player. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-28）', wiki=DP + 'des-bell',
      facts=['职业：澳式足球运动员', '效力：墨尔本足球俱乐部', '享年：103 岁']),

    P('20261228-luis-alva-castro', '2026-12-28', '路易斯·阿尔瓦·卡斯特罗', 'Luis Alva Castro', '秘鲁', 84,
      ['军政'], '秘鲁经济学家、前总理、两任国会主席',
      'Peruvian economist and former Prime Minister',
      '1942 年 2 月 17 日生于特鲁希略，毕业于特鲁希略国立大学，为秘鲁阿普拉党重要人物。历任秘鲁第二副总统、1985—1987 年总理、两任国会主席及 2007—2008 年内政部长，在加西亚两届任内担任要职，获秘鲁太阳勋章大十字级。死因未公开。',
      'Born in Trujillo on February 17, 1942, he studied at the National University of Trujillo and became a leading figure of the Peruvian Aprista Party. He served as second vice president, prime minister from 1985 to 1987, twice as president of Congress, and interior minister from 2007 to 2008. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科／中文维基百科（2026-12-28）', wiki=DP + 'luis-alva-castro',
      facts=['职业：经济学家、政治家', '职务：秘鲁总理（1985—1987）', '享年：84 岁']),

    P('20261228-ana-pacatius', '2026-12-28', '安娜·帕卡蒂乌什', 'Ana Pacatiuș', '罗马尼亚', 87,
      ['文艺'], '罗马尼亚巴纳特民歌歌手',
      'Romanian folk singer from the Banat region',
      '1939 年 8 月 2 日生于罗马尼亚西部巴纳特地区亚布兰尼察，就读蒂米什瓦拉音乐高中，1970 年加入 Banatul 乐团并作为唯一独唱者赴中国、蒙古与苏联巡演，1973 年加入蒂米什瓦拉国家歌剧院并从事民间音乐教学。死因未公开。',
      'Born in Iablanița in the Banat region on August 2, 1939, she studied at the Timișoara Music High School and joined the Banatul Ensemble in 1970, touring China, Mongolia and the Soviet Union as its sole vocal soloist. She later joined the Timișoara State Opera and taught folk music. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-28）', wiki=DP + 'ana-pacatius',
      facts=['职业：民歌歌手、教师', '乐团：Banatul 乐团', '享年：87 岁']),

    P('20261228-gudrun-ritter', '2026-12-28', '古德伦·里特', 'Gudrun Ritter', '德国', 90,
      ['影视', '文艺'], '德国舞台与电影演员',
      'German stage and film actress',
      '1936 年 11 月 16 日生于马里恩贝格，1959 年起活跃于舞台与银幕，出演逾百部影片，代表作包括《昼夜之间》《Jadup 与 Boel》《回头看》等，曾获东德国家奖，是演员弗朗齐斯卡·里特之母。死因未公开。',
      'Born in Marienberg on November 16, 1936, she appeared on stage and in more than 100 films from 1959 onward, including Between Day and Night, Jadup and Boel and Look Who’s Back. She received the National Prize of East Germany and was the mother of actress Franziska Ritter. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-28）', wiki=DP + 'gudrun-ritter',
      facts=['职业：舞台剧与电影演员', '代表作：《回头看》《Jadup 与 Boel》', '享年：90 岁']),

    P('20261228-jorge-hernandez', '2026-12-28', '豪尔赫·埃尔南德斯', 'Jorge Hernández', '哥伦比亚', 78,
      ['体育'], '哥伦比亚奥运会自行车运动员',
      'Colombian Olympic cyclist',
      '原名 Jorge Hernández Jaramillo，1948 年 9 月 6 日生于安蒂奥基亚省圣费德安蒂奥基亚，曾两度代表哥伦比亚参加夏季奥运会：1968 年参加 1000 米计时赛，1976 年参加团体追逐赛，是哥伦比亚场地自行车老将。在美国迈阿密逝世，死因未公开。',
      'Born Jorge Hernández Jaramillo in Santa Fe de Antioquia on September 6, 1948, he competed at two Summer Olympics: the 1,000-metre time trial in 1968 and the team pursuit in 1976. He died in Miami, Florida; his cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-28）', wiki=DP + 'jorge-hernandez-cyclist',
      facts=['职业：场地自行车运动员', '参赛：1968、1976 年奥运会', '享年：78 岁']),

    P('20261228-branislav-tvarozek', '2026-12-28', '布拉尼斯拉夫·特瓦罗热克', 'Branislav Tvarožek', '斯洛伐克', 101,
      ['军政'], '斯洛伐克反纳粹抵抗运动参与者、政治受难者',
      'Slovak anti-Nazi resistance participant and political prisoner',
      '1925 年 12 月 2 日生于洛克（时属捷克斯洛伐克），曾参加斯洛伐克民族起义反抗纳粹，战后在共产党时期遭政治迫害并被监禁，职业为电工。获一级 Ľudovít Štúr 勋章、感恩奖章与「民族记忆」奖，是斯洛伐克20世纪历史的重要见证者。死因未公开。',
      'Born in Lok (then Czechoslovakia) on December 2, 1925, he took part in the Slovak National Uprising against Nazi rule and was later imprisoned as a political prisoner under communist rule. An electrician by trade, he received the Ľudovít Štúr Order, 1st class, and the Memory of the Nation Prize. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英文维基百科（2026-12-28）', wiki=DP + 'branislav-tvarozek',
      facts=['身份：反纳粹抵抗战士、政治受难者', '荣誉：一级 Ľudovít Štúr 勋章', '享年：101 岁']),

    P('20261228-augustinus-nomura', '2026-12-28', '奥古斯丁·野村纯一', 'Augustinus Jun’ichi Nomura', '日本', 89,
      ['宗教'], '日本天主教名古屋教区前主教',
      'Japanese Roman Catholic prelate and former bishop of Nagoya',
      '1937 年 11 月 20 日生于高知县高知市，1964 年 12 月 19 日晋铎，1993 年 4 月 5 日获教宗若望保禄二世任命为名古屋教区主教，同年 7 月 4 日由下岛诚主教祝圣。死因未公开。',
      'Born in Kōchi on November 20, 1937, he was ordained a priest on December 19, 1964, and appointed bishop of Nagoya by Pope John Paul II on April 5, 1993, receiving episcopal consecration that July. His cause of death was not publicly confirmed.',
      source='Dead-People.com（2026-12-28）', wiki=DP + 'augustinus-junichi-nomura',
      facts=['身份：天主教主教', '职务：名古屋教区主教（1993 起）', '享年：89 岁']),

    P('20261228-nishiyama-shozo', '2026-12-28', '西山省三', 'Nishiyama Shōzō', '日本', 73,
      ['司法', '其他'], '日本死刑犯',
      'Japanese death-row inmate',
      '1992 年在广岛县福山市犯下抢劫杀人案，被判死刑并执行绞刑，2026 年 12 月 28 日伏法。',
      'Convicted of a robbery-murder committed in Fukuyama, Hiroshima Prefecture, in 1992, he was executed by hanging on December 28, 2026.',
      source='中文维基百科《2026年12月逝世人物列表》／日本法务省公告（2026-12-28）',
      cause='绞刑', facts=['身份：死刑犯', '执行方式：绞刑', '享年：73 岁']),

    P('20261228-siyad-kokker', '2026-12-28', '西亚德·科克尔', 'Siyad Kokker', '印度', 74,
      ['影视'], '印度马拉雅拉姆语电影制片人',
      'Indian Malayalam film producer',
      '长期活跃于印度喀拉拉邦马拉雅拉姆语影坛的电影制片人，死因未公开，2026 年 12 月 28 日逝世。',
      'A longtime producer in Malayalam cinema in Kerala, India, he died on December 28, 2026; his cause of death was not publicly confirmed.',
      source='中文维基百科《2026年12月逝世人物列表》／印度媒体（2026-12-28）',
      facts=['职业：电影制片人', '领域：马拉雅拉姆语电影', '享年：74 岁']),
]


def make_rec(p):
    return dict(
        id=p['id'], date=p['date'], name=p['name'], nameOrig=p['nameOrig'],
        country=p['country'], age=p['age'], fields=p['fields'],
        identity=p['identity'], identityCN=p['identityCN'], identityEn=p['identityEn'],
        summary=p['summary'], summaryCN=p['summaryCN'], summaryEn=p['summaryEn'],
        bio=p['bio'], bioEn=p['bioEn'], facts=p['facts'], factsEn=p['factsEn'],
        source=p['source'], causeOfDeath=p.get('causeOfDeath', ''),
        causeCategory=p.get('causeCategory', ''), wikipedia=p.get('wikipedia', ''),
        region=p['country'], verified=True, portrait=None, obit=True,
    )


def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    files = ['archive-data/2026.js', 'data/deaths.js', 'data/obits.js', 'archive-data/archive-index.js']
    for f in files:
        shutil.copy2(BASE / f, Path(str(BASE / f) + '.before-1231-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    ids = [r['id'] for r in records]
    assert len(ids) == len(set(ids)), '重复 id'
    all_ids = set(ids)
    print('构建', len(records), '条新增', flush=True)

    # 1. archive-data/2026.js
    at = (BASE / 'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    old_existing = {r['id'] for r in arr if r['id'] in all_ids}
    arr = [r for r in arr if r['id'] not in all_ids] + records
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE / 'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-31 近期补录；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print('archive', len(arr), '| 更新前已存在', len(old_existing), flush=True)

    # 2. data/deaths.js
    dt = (BASE / 'data/deaths.js').read_text(encoding='utf-8')
    dd = json.loads(re.search(r'window\.DEATHS_DATA\s*=\s*(\{.*\})\s*;?\s*$', dt, re.S).group(1))
    cols = dd['cols']; ci = {c: i for i, c in enumerate(cols)}
    def to_row(r):
        return [r['id'], r['date'], r['name'], r['nameOrig'], r['country'], r['age'], r['fields'],
                r['identity'], r['summaryCN'], r['bio'], r['facts'], True, None, r['source'], r['region'], True,
                r.get('causeOfDeath', ''), r.get('causeCategory', ''), r.get('wikipedia', ''),
                r['identityEn'], r['summaryEn'], r['bioEn'], r['factsEn']]
    dd['rows'] = [row for row in dd['rows'] if row[0] not in all_ids] + [to_row(r) for r in records]
    dd['rows'].sort(key=lambda r: str(r[ci['date']] or ''), reverse=True)

    # 3. data/obits.js
    ot = (BASE / 'data/obits.js').read_text(encoding='utf-8')
    od = json.loads(re.search(r'window\.OBITS_DATA\s*=\s*(\{.*\})\s*;?\s*$', ot, re.S).group(1))
    for p, r in zip(PEOPLE, records):
        od[r['id']] = {'level': p['level'], 'source': r['source'],
                       'textCN': r['bio'].strip(), 'textEn': r['bioEn'].strip(),
                       'text': r['bio'].strip()}
    (BASE / 'data/obits.js').write_text('window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')

    with_text = {k for k, v in od.items() if (v.get('textCN') or v.get('textEn'))}
    fixed = 0
    oi = ci['obit']
    for row in dd['rows']:
        if row[0] in with_text and row[oi] is not True:
            row[oi] = True
            fixed += 1
    (BASE / 'data/deaths.js').write_text('window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print('deaths', len(dd['rows']), '| obits', len(od), '| 修复 obit 标记', fixed, flush=True)

    # 4. archive-data/archive-index.js —— 仅对真正新增计数
    itxt = (BASE / 'archive-data/archive-index.js').read_text(encoding='utf-8')
    idx = json.loads(re.search(r'window\.ARCHIVE_INDEX\s*=\s*(\{.*\})\s*;?\s*$', itxt, re.S).group(1))
    y = next(y for y in idx['years'] if str(y['year']) == '2026')
    truly_new = [r for r in records if r['id'] not in old_existing]
    idx['total'] += len(truly_new); y['count'] += len(truly_new)
    for r in truly_new:
        for fld in r['fields']:
            y['fields'][fld] = y['fields'].get(fld, 0) + 1
        c = r['country']
        if c:
            y['topCountries'][c] = y['topCountries'].get(c, 0) + 1
    if truly_new:
        y['dateMax'] = max(y['dateMax'], max(r['date'] for r in truly_new))
    (BASE / 'archive-data/archive-index.js').write_text('window.ARCHIVE_INDEX = ' + json.dumps(idx, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print('index', y['count'], idx['total'], y['dateMax'], '| 净新增', len(truly_new), flush=True)

    import split_deaths, shard_obits, build_sri
    split_deaths.main()
    shard_obits.main()
    build_sri.build()


if __name__ == '__main__':
    main()
