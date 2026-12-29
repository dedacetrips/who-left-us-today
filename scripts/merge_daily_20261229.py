#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-24 ~ 12-29 逝世人物及中英双语讣告（28 人）。

来源：Dead-People.com（today / yesterday / Deaths-in-December-2026）、
      家属讣告、中华医学会核医学分会、武汉协和医院讣告、深圳大学讣告、
      澎湃新闻、央视网、红星新闻、中国经营报（检索于 2026-12-29）。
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
    # ==================== 12-29 Dead-People ====================
    P('20261229-selima-rahman', '2026-12-29', '塞利玛·拉赫曼', 'Selima Rahman', '孟加拉国', 75,
      ['政务'], '孟加拉国政治家、前文化事务国务部长',
      'Bangladeshi politician and former Minister of State for Cultural Affairs',
      '1951 年 7 月 1 日生，孟加拉国民族主义党（BNP）政治人物，曾任该党联合总书记与副主席。2001—2006 年凭借女性保留席位当选国民议会议员，并任文化事务部国务部长。其父 Abdul Jabbar Khan 为法官、巴基斯坦国民议会前议长，家族中多人在新闻、文学与建筑界任职。死因未公开。',
      'Born July 1, 1951, she was a Bangladesh Nationalist Party (BNP) politician who served as joint secretary general and vice-chairman of the party. She represented a reserved women’s seat in the Jatiya Sangsad from 2001 to 2006 and served as minister of state at the Ministry of Cultural Affairs. Her father, Abdul Jabbar Khan, was a judge and former speaker of Pakistan’s National Assembly. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／孟加拉国媒体（2026-12-29）', wiki=DP + 'selima-rahman',
      facts=['职业：政治家（BNP）', '职务：国会议员（2001—2006）、文化事务国务部长', '享年：75 岁']),

    # ==================== 12-28 Dead-People ====================
    P('20261228-terri-white', '2026-12-28', '特丽·怀特', 'Terri White', '美国', 78,
      ['文艺'], '美国音乐剧演员与歌手',
      'American actress and singer',
      '1948 年生于帕洛阿尔托，父母为巡演音乐人 Bill White 与 Gertrude Hughes。活跃于百老汇与地区剧院，参演《Ain’t Misbehavin’》（1978）、《Barnum》（1980）、《Welcome to the Club》（1989）、《Nunsense 2: The Sequel》（1994）与《Bubbling Brown Sugar》，1987 年在丹佛 Elitch Theatre 与 Mary Jo Catlett 同台演出《Nunsense》。死因未公开。',
      'Born in Palo Alto in 1948 to traveling musicians Bill White and Gertrude Hughes, she appeared in Ain’t Misbehavin’ (1978), Barnum (1980), Welcome to the Club (1989) and Nunsense 2: The Sequel (1994), as well as Bubbling Brown Sugar. In 1987 she performed in Nunsense at Denver’s Elitch Theatre with Mary Jo Catlett. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-28）', wiki=DP + 'terri-white',
      facts=['职业：音乐剧演员、歌手', '代表作：《Ain’t Misbehavin’》《Barnum》', '享年：78 岁']),

    P('20261228-rich-reese', '2026-12-28', '里奇·里斯', 'Rich Reese', '美国', 85,
      ['体育'], '美国职业棒球运动员、明尼苏达双城队一垒手',
      'American baseball player for the Minnesota Twins and Detroit Tigers',
      '原名 Richard Benjamin Reese，1941 年 9 月 29 日生于俄亥俄州莱普西克，左打左投，司职一垒手与外野手，1964—1973 年效力美国职业棒球大联盟。职业生涯始于底特律老虎队体系，1962 年 11 月被明尼苏达双城队选走，共为双城出战 807 场；1969 年打出 .322 打击率、16 支本垒打与 69 分打点，为生涯最佳赛季。死因未公开。',
      'Born Richard Benjamin Reese in Leipsic, Ohio, on September 29, 1941, he played first base and the outfield in the majors from 1964 to 1973, batting and throwing left-handed. Drafted from the Detroit organization by the Minnesota Twins in November 1962, he appeared in 807 games for Minnesota; in his best season, 1969, he batted .322 with 16 home runs and 69 RBIs. His cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-28）', wiki=DP + 'rich-reese',
      facts=['职业：MLB 球员（一垒手/外野手）', '效力：明尼苏达双城、底特律老虎', '生涯：1964—1973 年，双城 807 场', '享年：85 岁']),

    P('20261228-giorgos-kefalidis', '2026-12-28', '戈尔戈斯·凯法利迪斯', 'Giorgos Kefalidis', '希腊', 85,
      ['体育'], '希腊足球运动员与教练、AEK 雅典名宿',
      'Greek footballer and manager associated with AEK Athens',
      '1941 年 3 月 21 日生于卡泰里尼，司职后卫，出道于家乡 Mega Alexandros Katerini；1961 年该俱乐部与 Olympos Katerini 合并成立 Pierikos，他随队于 1962 年升入希腊甲级联赛并入选国家队，后效力 AEK 雅典并执教 Vyzas Megara 等队。死因未公开。',
      'Born in Katerini on March 21, 1941, he played as a defender for his hometown Mega Alexandros Katerini before the club merged into Pierikos in 1961; he helped Pierikos win promotion to the first division in 1962 and earned international honours. He later played for AEK Athens and managed sides including Vyzas Megara. His cause of death was not publicly confirmed.',
      source='Dead-People.com／希腊媒体（2026-12-28）', wiki=DP + 'giorgos-kefalidis',
      facts=['职业：足球运动员（后卫）、教练', '效力：Pierikos、AEK 雅典、希腊国家队', '享年：85 岁']),

    P('20261228-elizaveta-kurushina', '2026-12-28', '叶利扎维塔·库鲁希娜', 'Elizaveta Kurushina', '俄罗斯', 21,
      ['体育'], '俄罗斯篮球运动员、伊万诺沃能量队中锋',
      'Russian basketball player (center)',
      '2005 年 9 月 16 日生于伊万诺沃，司职中锋，效力于伊万诺沃 Energia 俱乐部一线队及预备队，曾随 Energia-Junior 获 DUBL 锦标赛第四名，2022 年入选俄罗斯 U18 国家队扩大名单，并随 Energia 获得 2024—25 赛季超级联赛银牌、帮助球队时隔九年重返顶级联赛。2026 年 12 月 28 日在 M7 公路交通事故中身亡。',
      'Born in Ivanovo on September 16, 2005, she played center for Energia Ivanovo’s senior and reserve teams, placing fourth in the DUBL championship with Energia-Junior and earning a place in Russia’s expanded U18 national roster in 2022. She was part of the Energia side that won silver in the 2024–25 Superleague, securing promotion to the Premier League. She died in a traffic collision on the M7 highway on December 28, 2026.',
      source='Dead-People.com／俄罗斯媒体（2026-12-28）', wiki=DP + 'kurushina-elizaveta-andreevna',
      cause='交通事故', facts=['职业：篮球运动员（中锋）', '效力：伊万诺沃 Energia', '死因：M7 公路交通事故', '享年：21 岁']),

    P('20261228-madeleine-dellamonica', '2026-12-28', '玛德琳·德拉莫尼卡', 'Madeleine Dellamonica', '法国', 114,
      ['社科', '文艺'], '法国埃及学家、作家、法国在世最年长者',
      'French Egyptologist, author and oldest living person in France',
      '原名 Madeleine Fortin，1912 年 7 月 23 日生于巴黎第九区，就读于卢浮宫学院，拥有法国与瑞士双重国籍，以古埃及主题著作闻名，亦称 Madeleine Della Monica。自 2026 年 2 月 10 日起成为法国在世最年长者，享年 114 岁。死因未公开。',
      'Born Madeleine Fortin in Paris’s 9th arrondissement on July 23, 1912, she studied at the École du Louvre and held French and Swiss nationality. Known also as Madeleine Della Monica, she authored publications on ancient Egypt and became the oldest living person in France on February 10, 2026. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／法国媒体（2026-12-28）', wiki=DP + 'madeleine-dellamonica',
      facts=['职业：埃及学家、作家', '教育：卢浮宫学院', '纪录：2026 年 2 月起为法国在世最年长者', '享年：114 岁']),

    P('20261228-k-c-singh-baba', '2026-12-28', 'K·C·辛格·巴巴', 'K. C. Singh Baba', '印度', 79,
      ['政务'], '印度国会议员、库马翁王公',
      'Indian politician and Member of Parliament',
      '全名 Karan Chand Singh Baba，1947 年 3 月 29 日生于勒克瑙，袭库马翁大君（Maharaja of Kumaon）头衔，印度国民大会党政治人物。2004—2014 年连任第 14、15 届人民院议员，代表北阿坎德邦 Nainital-Udhamsingh Nagar 选区。死因未公开。',
      'Born Karan Chand Singh Baba in Lucknow on March 29, 1947, he held the title Maharaja of Kumaon and was a member of the Indian National Congress. He represented the Nainital-Udhamsingh Nagar constituency in Uttarakhand in the 14th and 15th Lok Sabha from 2004 to 2014. His cause of death was not publicly confirmed.',
      source='Dead-People.com／印度媒体（2026-12-28）', wiki=DP + 'k-c-singh-baba',
      facts=['职业：政治人物', '职务：印度人民院议员（2004—2014）', '头衔：库马翁大君', '享年：79 岁']),

    P('20261228-ravshanbek-qurbonov', '2026-12-28', '拉夫尚别克·库尔博诺夫', 'Ravshanbek Qurbonov', '乌兹别克斯坦', 79,
      ['医药', '政务'], '乌兹别克斯坦医生、政治人物、乌兹别克斯坦英雄',
      'Uzbek physician, politician and Hero of Uzbekistan',
      '全名 Ravshanbek Davletovich Qurbonov，1947 年 12 月 5 日生于希瓦，1966 年入撒马尔罕医学院，1972 年以优异成绩毕业后在希瓦任内科医生，后继续临床住院医师、研究生与博士阶段学习，长期从事医疗卫生与国家事务，2016 年获「乌兹别克斯坦英雄」称号。在塔什干逝世，死因未公开。',
      'Born Ravshanbek Davletovich Qurbonov in Khiva on December 5, 1947, he graduated with honours from Samarkand Medical Institute in 1972 and worked as a therapist in Khiva before pursuing clinical residency and doctoral studies. He combined a medical career with senior state and political office and was named Hero of Uzbekistan in 2016. He died in Tashkent; his cause of death was not publicly confirmed.',
      source='Dead-People.com／乌兹别克斯坦媒体（2026-12-28）', wiki=DP + 'ravshanbek-qurbonov',
      facts=['职业：医生、政治人物', '荣誉：乌兹别克斯坦英雄（2016）', '卒地：塔什干', '享年：79 岁']),

    P('20261228-levon-julfalakyan', '2026-12-28', '列翁·朱尔法拉基扬', 'Levon Julfalakyan', '亚美尼亚', 62,
      ['体育'], '古典式摔跤奥运冠军、苏联功勋运动健将',
      'Greco-Roman wrestler and Olympic champion',
      '1964 年 4 月 5 日生于久姆里（时属亚美尼亚苏维埃社会主义共和国），父母均为体操运动员，早年练体操后在久姆里青年学院转攻摔跤，1981 年开始职业生涯、1993 年退役。1983 年获苏联青年赛冠军，后代表苏联及亚美尼亚在国际赛场夺金并获奥运冠军，获苏联功勋运动健将、荣誉徽章勋章与人民友谊勋章，晚年移居美国。卒于埃里温，死因未公开。',
      'Born in Gyumri on April 5, 1964, to gymnast parents, he trained in gymnastics before taking up wrestling at the Gyumri Youth Academy; his competitive career ran from 1981 to 1993. He won the Soviet junior title in 1983 and became an Olympic champion in Greco-Roman wrestling, earning the titles Honoured Master of Sports of the USSR and international honours. He died in Yerevan; his cause of death was not publicly confirmed.',
      source='Dead-People.com／亚美尼亚媒体（2026-12-28）', wiki=DP + 'levon-julfalakyan',
      facts=['职业：古典式摔跤运动员', '荣誉：奥运冠军、苏联功勋运动健将', '卒地：埃里温', '享年：62 岁']),

    P('20261228-khodzhakuli-narliev', '2026-12-28', '霍贾库利·纳尔利耶夫', 'Khodzhakuli Narliev', '土库曼斯坦', 89,
      ['文艺'], '土库曼斯坦电影导演、编剧、摄影',
      'Turkmen film director, screenwriter and cinematographer',
      '1937 年 1 月 21 日生于阿什哈巴德（土库曼苏维埃社会主义共和国），毕业于格拉西莫夫电影学院，兼从事编剧、演员、摄影与摄像，并任教于高级编剧与导演培训班。曾获苏联国家奖、土库曼苏维埃社会主义共和国国家奖与人民友谊勋章。死因未公开。',
      'Born in Ashkhabad on January 21, 1937, he graduated from the Gerasimov Institute of Cinematography and worked as a director, screenwriter, actor and cinematographer, also teaching at the Higher Courses for Scriptwriters and Film Directors. His awards included the USSR State Prize, the State Prize of the Turkmen SSR and the Order of Friendship of Peoples. His cause of death was not publicly confirmed.',
      source='Dead-People.com／土库曼斯坦媒体（2026-12-28）', wiki=DP + 'khodzhakuli-narliev',
      facts=['职业：电影导演、编剧、摄影师', '荣誉：苏联国家奖、土库曼 SSR 国家奖', '享年：89 岁']),

    P('20261228-satoshi-uematsu', '2026-12-28', '植松圣', 'Satoshi Uematsu', '日本', 36,
      ['司法'], '相模原杀人案罪犯',
      'Japanese criminal convicted in the 2016 Sagamihara stabbings',
      '1990 年 1 月 20 日生于东京都日野市玉川台，案发前任职于相模原市残疾人福利设施「Tsukui Lily Garden」。2016 年 7 月 26 日在该设施持刀行凶，致 19 人死亡、26 人受伤（其中 13 人重伤），为日本数十年来最致命的持刀袭击案，后被判死刑。2026 年 12 月 28 日在东京拘置所被执行死刑。',
      'Born in Hino, Tokyo, on January 20, 1990, he was a former employee of Tsukui Lily Garden, a residential care facility for people with disabilities in Sagamihara. On July 26, 2016, he carried out a mass stabbing there that killed 19 people and injured 26, 13 seriously — one of Japan’s deadliest mass stabbings in decades. He was sentenced to death and executed at Tokyo Detention House on December 28, 2026.',
      source='Dead-People.com／日本媒体（2026-12-28）', cause='执行死刑', wiki=DP + 'satoshi-uematsu',
      facts=['身份：2016 年相模原杀人案罪犯', '案件：致 19 死 26 伤', '死因：执行死刑', '享年：36 岁']),

    P('20261228-serge-clair', '2026-12-28', '塞尔日·克莱尔', 'Serge Clair', '毛里求斯', 86,
      ['政务'], '毛里求斯政治家、罗德里格斯岛前首席专员',
      'Mauritian politician and former Chief Commissioner of Rodrigues',
      '原名 Louis Serge Clair，1940 年 4 月 1 日生于罗德里格斯岛，早年曾为天主教神父，1960 年代还俗从政，赴澳大利亚深造后返乡。1976 年创立罗德里格斯人民组织（OPR），该党 1982 年首次赢得毛里求斯立法议会席位；他本人在 1983、1987、1991、1995、2000 年连任选区议员，曾任罗德里格斯岛首席专员及负责罗岛事务的部长。死因未公开。',
      'Born Louis Serge Clair on Rodrigues on April 1, 1940, he left the Catholic priesthood in the 1960s, studied in Australia and returned to public life. He founded the Rodrigues People’s Organisation (OPR) in 1976, which first won a seat in Mauritius’s Legislative Assembly in 1982, and won the Rodrigues constituency in 1983, 1987, 1991, 1995 and 2000, serving as Chief Commissioner of Rodrigues and minister for Rodrigues affairs. His cause of death was not publicly confirmed.',
      source='Dead-People.com／毛里求斯媒体（2026-12-28）', wiki=DP + 'serge-clair',
      facts=['职业：政治人物', '职务：罗德里格斯岛首席专员、罗岛事务部长', '创业：创立 OPR', '享年：86 岁']),

    P('20261228-olari-taal', '2026-12-28', '奥拉里·塔尔', 'Olari Taal', '爱沙尼亚', 73,
      ['商业', '政务'], '爱沙尼亚企业家、银行家与政治人物',
      'Estonian businessman, bank manager and politician',
      '1953 年 8 月 7 日生于瓦尔加，1971 年毕业于 Varstu 中学，1976 年获塔林理工大学土木工程学位，兼具土木工程师、企业家、银行经理与政治人物身份。死因未公开。',
      'Born in Valga, Estonia, on August 7, 1953, he completed secondary school at Varstu in 1971 and graduated in civil engineering from Tallinn University of Technology in 1976. His career spanned civil engineering, business, banking and politics. His cause of death was not publicly confirmed.',
      source='Dead-People.com／爱沙尼亚媒体（2026-12-28）', wiki=DP + 'olari-taal',
      facts=['职业：企业家、银行经理、政治人物', '教育：塔林理工大学土木工程', '享年：73 岁']),

    P('20261228-jarman-impey', '2026-12-28', '贾曼·艾姆皮', 'Jarman Impey', '澳大利亚', 31,
      ['体育'], '澳大利亚澳式足球运动员、阿德莱德港与霍桑名宿',
      'Australian rules footballer for Port Adelaide and Hawthorn',
      '1995 年 7 月 9 日生，童年在维多利亚州谢珀顿度过，具 Yorta Yorta 原住民血统，青年队效力谢珀顿熊与天鹅，后入选 TAC Cup 默里丛林队并代表维多利亚乡村参加 2013 年 AFL U18 锦标赛。2013 年 AFL 选秀首轮第 21 顺位被阿德莱德港选中，后转投霍桑。2026 年 12 月 28 日在新南威尔士州穆阿马附近的默里河因船只事故身亡。',
      'Born July 9, 1995, and of Yorta Yorta Indigenous descent, he grew up in Shepparton, Victoria, and was selected by Port Adelaide with pick No. 21 in the 2013 AFL draft before later joining Hawthorn. He had represented Victoria Country at the 2013 AFL Under 18 Championships. He died in a boating accident on the Murray River near Moama, New South Wales, on December 28, 2026.',
      source='Dead-People.com／澳大利亚媒体（2026-12-28）', wiki=DP + 'jarman-impey',
      cause='船只事故', facts=['职业：澳式足球运动员（AFL）', '效力：阿德莱德港、霍桑', '死因：默里河船只事故', '享年：31 岁']),

    P('20261228-dave-pensado', '2026-12-28', '戴夫·彭萨多', 'Dave Pensado', '美国', None,
      ['文艺'], '美国格莱美奖得主、混音工程师',
      'American Grammy Award-winning mix engineer',
      '1970 年代起在亚特兰大从事现场与录音室音响工程，1980 年代转为混音工作，1990 年移居洛杉矶并持续活跃至 2020 年代。在 Larrabee 录音室每年混音 200 至 250 首歌曲，常驻北好莱坞 Echo Bar 录音室。2011 年起与经纪人 Herb Trawick 共同创办每周音频工程访谈节目《Pensado’s Place》，广受业内欢迎。死因与年龄未公开。',
      'His career began in live and studio sound engineering in Atlanta in the 1970s; he moved to Los Angeles in 1990 and remained active through the 2020s. At Larrabee Studios he mixed between 200 and 250 songs a year and also worked at Echo Bar Studios. In 2011 he launched the weekly audio-engineering show Pensado’s Place with Herb Trawick. His cause of death and age were not publicly disclosed.',
      source='Dead-People.com／美国媒体（2026-12-28）', wiki=DP + 'dave-pensado',
      facts=['职业：混音工程师、音频节目主持人', '荣誉：格莱美奖得主', '代表作：《Pensado’s Place》', '年龄：未公开'],
      factsEn=['Grammy Award-winning mix engineer', 'Host of Pensado’s Place', 'Age not disclosed']),

    # ==================== 12-27 Dead-People 补漏 ====================
    P('20261227-vladimir-kotov', '2026-12-27', '弗拉基米尔·科托夫', 'Vladimir Kotov', '南非', 68,
      ['体育'], '马拉松与超马运动员、1980 年奥运选手',
      'Belarusian-born South African long-distance and ultramarathon runner',
      '1958 年 2 月 21 日生于白俄罗斯，曾代表苏联参加 1980 年莫斯科奥运会马拉松，以第四名完赛，仅落后铜牌得主 30 秒；后移居南非并代表南非参赛，在马拉松与超长距离赛事中屡获冠军。死因未公开。',
      'Born in Belarus on February 21, 1958, he represented the Soviet Union in the marathon at the 1980 Moscow Olympics, finishing fourth just 30 seconds behind bronze medallist Setymkul Dzhumanazarov. He later settled in South Africa and won numerous marathons and ultramarathons. His cause of death was not publicly confirmed.',
      source='Dead-People.com／南非媒体（2026-12-27）', wiki=DP + 'vladimir-kotov',
      facts=['职业：马拉松及超马运动员', '参赛：1980 年莫斯科奥运会马拉松第 4 名', '享年：68 岁']),

    P('20261227-bobby-kerr', '2026-12-27', '鲍比·克尔', 'Bobby Kerr', '英国', 79,
      ['体育'], '足球运动员、1973 年足总杯桑德兰队长',
      'Scottish footballer who captained Sunderland to the 1973 FA Cup',
      '原名 Robert Kerr，1947 年 11 月 16 日生于亚历山德里亚，就读 Vale of Leven Academy，1964 年加盟桑德兰，1966 年 12 月首秀即对曼城打入制胜一球。因身材矮小却作风顽强被称「小将军」（The Little General），1964—1979 年代表桑德兰出场 413 次，1973 年作为队长率队夺得足总杯冠军。死因未公开。',
      'Born Robert Kerr in Alexandria on November 16, 1947, he joined Sunderland in 1964 and scored the winner against Manchester City on his first-team debut in December 1966. Nicknamed "The Little General", he made 413 starts for Sunderland between 1964 and 1979 and captained the club to the 1973 FA Cup title. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英国媒体（2026-12-27）', wiki=DP + 'bobby-kerr-footballer-born-1947',
      facts=['职业：足球运动员（中场）', '效力：桑德兰（1964—1979，413 场）', '荣誉：1973 年足总杯冠军队长', '享年：79 岁']),

    P('20261227-luiz-alves', '2026-12-27', '路易斯·阿尔维斯', 'Luiz Alves', '巴西', 82,
      ['文艺'], '巴西爵士贝斯手、作曲家、Som Imaginário 联合创始人',
      'Brazilian jazz bassist, composer and co-founder of Som Imaginário',
      '原名 Luiz Carlos Carvalho Alves，1944 年 10 月 5 日生于里约热内卢并在同城逝世，演奏低音提琴并从事作曲，是实验性乐团 Som Imaginário 的创始人之一，曾参与《Clube da Esquina》《Milagre dos Peixes》等经典专辑的贝斯录制。死因未公开。',
      'Born Luiz Carlos Carvalho Alves in Rio de Janeiro on October 5, 1944, he played double bass and composed music. He was a founder of Som Imaginário and played bass on landmark albums including Clube da Esquina and Milagre dos Peixes. He died in Rio de Janeiro; his cause of death was not publicly confirmed.',
      source='Dead-People.com／巴西媒体（2026-12-27）', wiki=DP + 'luiz-alves-musico',
      facts=['职业：爵士贝斯手、作曲家', '代表：联合创办 Som Imaginário，参与《Clube da Esquina》', '享年：82 岁']),

    P('20261227-bella-davidovich', '2026-12-27', '贝拉·达维多维奇', 'Bella Davidovich', '美国', 98,
      ['文艺'], '钢琴家、茱莉亚学院教授',
      'Azerbaijan-born American pianist and Juilliard professor',
      '全名 Bella Mikhaylovna Davidovich，1928 年 7 月 16 日生于巴库，6 岁学琴、9 岁即作为独奏家演奏贝多芬第一钢琴协奏曲，1939 年赴莫斯科进入莫斯科音乐学院，后留校任教并获 RSFSR 荣誉艺术家称号。1978 年移居美国，在茱莉亚学院任教；与小提琴家朱利安·西特科维茨基结婚，其子为小提琴家德米特里·西特科维茨基。卒于纽约，死因未公开。',
      'Born Bella Mikhaylovna Davidovich in Baku on July 16, 1928, she began piano studies at six and appeared as soloist in Beethoven’s Piano Concerto No. 1 at nine. She moved to Moscow in 1939, studied and later taught at the Moscow Conservatory, and was named an Honored Artist of the RSFSR. After relocating to the United States in 1978 she taught at the Juilliard School. She was married to violinist Julian Sitkovetsky and was the mother of Dmitry Sitkovetsky. She died in New York City; her cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-27）', wiki=DP + 'bella-davidovich',
      facts=['职业：钢琴家、音乐教育家', '任职：莫斯科音乐学院、茱莉亚学院', '荣誉：RSFSR 荣誉艺术家', '享年：98 岁']),

    P('20261227-ko-chang-soo', '2026-12-27', '高昌洙', 'Ko Chang-soo', '韩国', 92,
      ['文艺', '政务'], '韩国诗人、翻译家与外交官',
      'South Korean poet, translator and diplomat',
      '1934 年 1 月 1 日生于咸兴（时属日本殖民统治下的朝鲜半岛），获成均馆大学文学博士学位，博士论文研究 T. S. 艾略特《四个四重奏》中的佛教思想。外交生涯中曾任驻西雅图总领事及驻埃塞俄比亚、巴基斯坦大使。死因未公开。',
      'Born in Hungnam on January 1, 1934, he earned a Doctor of Letters degree from Sungkyunkwan University in Seoul, with a dissertation on Buddhist thought in T. S. Eliot’s Four Quartets. In South Korea’s diplomatic service he served as consul general in Seattle and ambassador to Ethiopia and Pakistan. His cause of death was not publicly confirmed.',
      source='Dead-People.com／韩国媒体（2026-12-27）', wiki=DP + 'ko-chang-soo',
      facts=['职业：诗人、翻译家、外交官', '职务：驻西雅图总领事、驻埃塞俄比亚及巴基斯坦大使', '享年：92 岁']),

    P('20261227-annette-smith-knight', '2026-12-27', '安妮特·史密斯-奈特', 'Annette Smith-Knight', '美国', 64,
      ['体育'], '美国篮球运动员、女子篮球名人堂成员',
      'American basketball player in the Women’s Basketball Hall of Fame',
      '生于得克萨斯州贝城，1980 年代效力得克萨斯大学长角牛队，1982 年打入 AIAW 全国锦标赛决赛，1983 年随美国队获世界大学生运动会金牌；后长期与得州大学及得州州务卿办公室关联，担任助教与法律助理，入选女子篮球名人堂。死因未公开。',
      'Born in Bay City, Texas, she played for the University of Texas Longhorns in the 1980s, reaching the 1982 AIAW national championship final and winning gold with the U.S. team at the 1983 World University Games. She later worked as an assistant coach and paralegal, and was inducted into the Women’s Basketball Hall of Fame. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-27）', wiki=DP + 'annette-smith-knight',
      facts=['职业：篮球运动员、助教', '荣誉：1983 世界大运会金牌、女子篮球名人堂', '享年：64 岁']),

    P('20261227-martin-frost', '2026-12-27', '马丁·弗罗斯特', 'Martin Frost', '美国', 84,
      ['政务'], '美国前众议员、得克萨斯州第 24 选区国会议员',
      'American former U.S. Representative for Texas’s 24th congressional district',
      '全名 Jonas Martin Frost III，1942 年生于加利福尼亚州格伦代尔，1949 年随家人迁往沃思堡，毕业于密苏里大学与乔治城大学法学院，曾做法官助理、律师与记者。1979—2005 年连续当选美国众议员，代表得克萨斯州第 24 国会选区。死因未公开。',
      'Born Jonas Martin Frost III in Glendale, California, in 1942 and raised in Fort Worth from 1949, he graduated from the University of Missouri and Georgetown University Law Center, working as a law clerk, lawyer and journalist. He served in the U.S. House of Representatives for Texas’s 24th congressional district from 1979 to 2005. His cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-27）', wiki=DP + 'martin-frost',
      facts=['职业：政治家、律师', '职务：美国众议员（1979—2005，得州第 24 选区）', '享年：84 岁']),

    P('20261227-craig-baldwin', '2026-12-27', '克雷格·鲍德温', 'Craig Baldwin', '美国', 74,
      ['文艺'], '美国实验拼贴电影导演、地下电影代表人物',
      'American experimental collage filmmaker',
      '1952 年生于奥克兰，在卡迈克尔长大，高中时受 Beatnik 文化与地下电影放映影响，用 Super 8 摄影机开始拍摄，后在加州大学戴维斯分校选修电影课程并参与政治活动，成为美国地下拼贴电影的重要代表。因喉癌在旧金山逝世。',
      'Born in Oakland in 1952 and raised in Carmichael, he was drawn to Beatnik culture and underground film screenings in high school and began making Super 8 movies. He later took film classes at the University of California, Davis, and became a leading figure in American underground collage cinema. He died of throat cancer in San Francisco on December 27, 2026.',
      source='Dead-People.com／美国媒体（2026-12-27）', cause='喉癌', wiki=DP + 'craig-baldwin',
      facts=['职业：实验电影导演、拼贴艺术家', '死因：喉癌', '卒地：旧金山', '享年：74 岁']),

    # ==================== 中文官网 / 权威来源 ====================
    P('20261228-tan-qindong', '2026-12-28', '谭秦东', 'Tan Qindong', '中国', 47,
      ['医药', '网络'], '「鸿茅药酒事件」当事人、医生、自媒体作者',
      'Chinese physician and internet personality central to the Hongmao medicinal wine controversy',
      '1979 年生于湖南益阳，父亲是军人、母亲是医生，曾于广州从事医生工作。2017 年 12 月发表《中国神酒「鸿毛药酒」，来自天堂的毒药》质疑其宣传，2018 年 1 月被内蒙古凉城警方跨省抓捕，以涉嫌损害商品声誉罪刑拘近百日，同年 4 月取保候审，5 月鸿茅药酒方撤回报案，事件引发广泛社会关注。此后他患上创伤后应激障碍，并长期与糖尿病、高血压、慢性肾病与尿毒症抗争。2026 年 12 月上旬因心衰引发多器官衰竭入住 ICU；12 月 28 日凌晨 1 时 30 分突发心脏骤停，经八小时抢救无效，于当日 9 时离世，终年 47 岁。妻子刘璇发布讣告称丧事从简、不举行追悼会，遗体于 12 月 29 日火化并安葬于湖南益阳老家。',
      'Born in Yiyang, Hunan, in 1979, Tan Qindong was a physician who drew national attention in December 2017 after publishing an article questioning the health claims of Hongmao medicinal wine. In January 2018 police in Liangcheng, Inner Mongolia, detained him across provincial lines on suspicion of damaging commercial reputation; he was released on bail in April and the company withdrew its complaint in May. He subsequently lived with PTSD, diabetes, hypertension and kidney failure progressing to uremia. After weeks in intensive care for heart failure and multi-organ failure, he suffered cardiac arrest at 1:30 a.m. on December 28, 2026, and died at 9 a.m. despite eight hours of resuscitation, aged 47. His widow Liu Xuan announced a simple funeral with no memorial service; his remains were cremated on December 29 and to be buried in Yiyang.',
      source='家属讣告／澎湃新闻／央视网／红星新闻（2026-12-29）',
      level='官方发布·媒体节选', cause='心脏骤停、心衰致多器官衰竭',
      wiki='https://www.thepaper.cn/newsDetail_forward_34808910',
      facts=['身份：医生、自媒体作者，「鸿茅药酒事件」当事人', '出生：1979 年，湖南益阳', '死因：心衰引发多器官衰竭、心脏骤停', '享年：47 岁']),

    P('20261228-deng-jinglan', '2026-12-28', '邓敬兰', 'Deng Jinglan', '中国', 95,
      ['医药', '教育'], '中国核医学先驱、军队核医学奠基者、西京医院核医学科创建者',
      'Chinese pioneer of nuclear medicine and founder of Xijing Hospital’s nuclear medicine department',
      '1931 年 9 月出生，第四军医大学（现空军军医大学）西京医院核医学科专业技术一级教授、博士生导师，是中国第一代核医学开拓者之一、军队核医学奠基者及西京医院核医学科创建者。曾任全国第一期同位素使用方法训练班助教，中华医学会核医学分会第一届委员会常务委员、陕西省医学会原子医学分会主任委员及名誉主任委员、卫生部核医学专家咨询委员会委员、《中华核医学杂志》编委，获「全国三八红旗手」与「中国核医学医师终身成就奖」。据中华医学会核医学分会消息，因病医治无效于 2026 年 12 月 28 日 8 时 40 分在西京医院逝世，享年 95 岁。',
      'Born in September 1931, Deng Jinglan was a first-generation Chinese nuclear medicine pioneer, founder of the nuclear medicine department at Xijing Hospital and a first-rank professor and doctoral supervisor at the Fourth Military Medical University (now Air Force Medical University). She served on the first standing committee of the Chinese Medical Association’s Nuclear Medicine Branch, chaired the Shaanxi atomic medicine branch and sat on the Ministry of Health’s nuclear medicine advisory committee, receiving the National March 8 Red Flag Bearer title and the Lifetime Achievement Award in Chinese Nuclear Medicine. She died at Xijing Hospital on December 28, 2026, at 8:40 a.m., aged 95.',
      source='中华医学会核医学分会／中国医师协会核医学医师分会／澎湃新闻（2026-12-28、29）',
      level='官方发布·媒体节选', cause='因病医治无效',
      wiki='https://www.thepaper.cn/newsDetail_forward_34807607',
      facts=['职业：核医学专家、一级教授、博士生导师', '贡献：西京医院核医学科创建者、军队核医学奠基者', '荣誉：全国三八红旗手、中国核医学医师终身成就奖', '享年：95 岁']),

    P('20261228-yang-junguo', '2026-12-28', '杨钧国', 'Yang Junguo', '中国', 84,
      ['医药', '教育'], '心电学专家、武汉协和医院心血管内科教授',
      'Chinese cardiologist and electrocardiology pioneer',
      '1942 年 5 月 24 日生于上海，1968 年毕业于北京协和医学院，后赴新疆工作，1981 年起在华中科技大学同济医学院附属协和医院心血管内科任职直至退休，从医执教 60 余年。20 世纪 80 年代率先应用冰水试验、潘生丁联合食管调搏诊断急性冠心病及病窦综合征；2001 年在国内首次以分子遗传学方法诊断心脏猝死与长 QT 综合征，是我国该领域公认学术带头人，2003 年、2006 年两度当选中国心电学会副主任委员并获全国心电学终身成就奖。据武汉协和医院 12 月 29 日讣告，因病医治无效于 2026 年 12 月 28 日 23 时 27 分逝世，享年 84 岁，遵遗愿丧事从简。',
      'Born in Shanghai on May 24, 1942, Yang Junguo graduated from Peking Union Medical College in 1968, worked in Xinjiang and joined the cardiology department of Union Hospital affiliated with Huazhong University of Science and Technology in 1981. A pioneer of electrocardiology, he introduced esophageal pacing techniques in the 1980s and in 2001 became the first in China to diagnose sudden cardiac death and long QT syndrome using molecular genetics. He served two terms as vice-chairman of the Chinese Society of Electrocardiology and received its Lifetime Achievement Award. According to the hospital’s December 29 obituary, he died of illness at 23:27 on December 28, 2026, aged 84.',
      source='华中科技大学同济医学院附属协和医院讣告（2026-12-29）',
      level='官方发布·媒体节选', cause='因病医治无效',
      wiki='https://news.qq.com/rain/a/20261229A0E0TV00',
      facts=['职业：心血管内科教授、心电学专家', '贡献：国内首次以分子遗传学诊断心脏猝死与长 QT 综合征', '荣誉：全国心电学终身成就奖', '享年：84 岁']),

    P('20261226-huang-bin', '2026-12-26', '黄斌', 'Huang Bin', '中国', 44,
      ['商业', '科技'], '中国香港企业家、元圆缘科技及 AIGV 董事长',
      'Chinese entrepreneur, chairman of AIGV and Yuanyuanyuan Technology',
      '全球华人杰出青年、AI 科技公司元圆缘科技创办人兼董事长，公司总部位于中国香港，聚焦元宇宙、Web3.0、人工智能与区块链融合场景，核心项目为 DA AGE。据媒体 12 月 28 日报道，黄斌于 12 月 26 日晚被发现从中国香港尖沙咀一家酒店高处坠下，送医抢救无效不治，终年 44 岁；「DA AGE」公众号 12 月 28 日发布讣告称公司已成立专责小组，业务由联合创始人吴磊主持。报道提及公司投资亏损引发财务周转困难与债务追讨。',
      'A Hong Kong, China-based entrepreneur and founder-chairman of AI company Yuanyuanyuan Technology (AIGV), whose flagship project was DA AGE focusing on metaverse, Web3.0, AI and blockchain. According to reports on December 28, Huang Bin fell from a hotel in Tsim Sha Tsui, Hong Kong, China, on the evening of December 26 and died despite emergency treatment, aged 44. An obituary posted by the DA AGE account on December 28 said the company had formed a task force and that co-founder Wu Lei would lead operations.',
      source='DA AGE 讣告／看看新闻／中国经营报（2026-12-28、29）',
      level='媒体报道·多方核实', cause='坠楼重伤不治',
      wiki='https://www.163.com/news/article/LFA384RN00019K82.html',
      facts=['身份：元圆缘科技（AIGV）创办人、董事长', '地区：中国香港', '项目：DA AGE', '死因：坠楼重伤不治', '享年：44 岁']),

    P('20261224-zhang-xiaoyun', '2026-12-24', '张小云', 'Zhang Xiaoyun', '中国', 87,
      ['教育', '科技'], '深圳大学生命与海洋科学学院原退休教授、磁生物学家',
      'Chinese biologist and retired professor at Shenzhen University',
      '女，汉族，1939 年 11 月 11 日生于云南澄江，中共党员，1964 年毕业于厦门大学生物系海洋生物专业，先后在多家科研院所任职；1989 年调入深圳大学，创建生命科学研究室与应用生物工程系，奠定该校生命科学学科基础。长期从事磁生物学及交叉领域研究，主持多项国家及地方重点科研项目，享受国务院政府特殊津贴，获评深圳市劳动模范、广东省劳动模范、全国先进工作者、全国教育标兵。据深圳大学生命与海洋科学学院讣告，因病医治无效于 2026 年 12 月 24 日在深圳逝世，享年 87 岁。',
      'Born in Chengjiang, Yunnan, on November 11, 1939, she graduated from Xiamen University in marine biology in 1964 and joined Shenzhen University in 1989, where she established its Life Science Research Laboratory and Department of Applied Bioengineering. A researcher in magnetobiology and related fields, she received the State Council government allowance and honours including National Advanced Worker and Model Worker of Guangdong and Shenzhen. According to an obituary from Shenzhen University’s College of Life and Ocean Science, she died of illness in Shenzhen on December 24, 2026, aged 87.',
      source='深圳大学生命与海洋科学学院讣告／南方都市报（2026-12-25、26）',
      level='官方发布·媒体节选', cause='因病医治无效',
      wiki='https://so.html5.qq.com/page/real/search_news?docid=70000021_9166b31da9d63852',
      facts=['职业：生物学家、大学教授', '贡献：创建深圳大学生命科学研究室与应用生物工程系', '荣誉：国务院政府特殊津贴、全国先进工作者', '享年：87 岁']),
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
        shutil.copy2(BASE / f, Path(str(BASE / f) + '.before-1229-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    all_ids = {r['id'] for r in records}
    print('构建', len(records), '条新增', flush=True)

    # 1. archive-data/2026.js
    at = (BASE / 'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    old_existing = {r['id'] for r in arr if r['id'] in all_ids}
    arr = [r for r in arr if r['id'] not in all_ids] + records
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE / 'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-29 近期补录；按日期降序）\n'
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

    import split_deaths, shard_obits
    split_deaths.main()
    shard_obits.main()


if __name__ == '__main__':
    main()
