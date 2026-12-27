#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-26 ~ 12-27 逝世人物及中英双语讣告（24 人）。

来源：Dead-People.com（today / yesterday / Deaths-in-December-2026）、
      大连民族大学官网讣告、复旦大学历史学系讣告、朱邦复工作室官网公告、
      新华社、极目新闻、澎湃新闻、光明日报（检索于 2026-12-27）。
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
    # ==================== 12-27 Dead-People ====================
    P('20261227-k-jayakumar', '2026-12-27', 'K·贾亚库马尔', 'K. Jayakumar', '印度', 74,
      ['政务', '文艺'], '诗人、词作者、公务员、喀拉拉邦政府前首席秘书',
      'Indian poet, lyricist, screenwriter and former Chief Secretary of Kerala',
      '1952 年 10 月 6 日生于特里凡得琅，是马拉雅拉姆电影导演 M. Krishnan Nair 之子，就读于当地圣约瑟夫高中。1978 年考入印度行政服务局（IAS），1980 年起任助理税务官，历任科泽科德县县长、喀拉拉邦旅游局局长、公共教育局局长，并在旅游与文化部门担任秘书级职务，退休前任喀拉拉邦政府首席秘书。他同时从事诗歌、歌词创作、翻译与编剧，是 Thunchath Ezhuthachan 马拉雅拉姆大学创校副校长，并当选特拉凡科尔德瓦索姆委员会主席直至去世。死因未公开。',
      'Born in Thiruvananthapuram on October 6, 1952, he was the son of Malayalam film director M. Krishnan Nair. He joined the 1978 batch of the Indian Administrative Service, served as Kozhikode district collector, director of Kerala Tourism and Public Instruction, and retired as Chief Secretary of the Government of Kerala. A poet, lyricist, translator and screenwriter, he became the founding vice-chancellor of Thunchath Ezhuthachan Malayalam University and president of the Travancore Devaswom Board. His cause of death was not publicly confirmed.',
      source='Dead-People.com／印度媒体（2026-12-27）', wiki=DP + 'k-jayakumar',
      facts=['职业：公务员、诗人、词作者、编剧', '职务：喀拉拉邦前首席秘书、马拉雅拉姆大学创校副校长', '享年：74 岁']),

    P('20261227-nasr-farid-wasil', '2026-12-27', '纳斯尔·法里德·瓦西勒', 'Nasr Farid Wasil', '埃及', 89,
      ['宗教', '教育'], '伊斯兰学者、前大穆夫提、爱资哈尔大学教授',
      'Egyptian Muslim scholar, former Grand Mufti of Egypt and Al-Azhar professor',
      '1937 年生于加尔比耶省米特巴德尔哈拉瓦，长期从事伊斯兰教法学与高等教育。1966 年进入检察系统，后加入爱资哈尔大学，在教法学系任教并兼任系主任，任开罗爱资哈尔教法与法律学院比较教法学教授，并曾在萨那大学、麦地那伊斯兰大学与沙特伊玛目穆罕默德·本·沙特伊斯兰大学任教。1981—1983 年任艾斯尤特教法与法律学院院长，1995 年起在达卡利亚任院长；1996 年 11 月 11 日获任埃及大穆夫提，任职至 2002 年。著有二十余部伊斯兰法专著与论文。死因未公开。',
      'Born in 1937 in Mit Badr Halawa, Gharbia Governorate, he joined the public prosecution in 1966 before teaching Islamic jurisprudence at Al-Azhar University, where he chaired the department and later served as dean in Assiut (1981–1983) and Dakahlia. He also taught at Sana’a University, the Islamic University of Medina and Imam Muhammad ibn Saud Islamic University. Appointed Grand Mufti of Egypt on November 11, 1996, he held the office until 2002 and authored more than 20 books and studies on Islamic law. His cause of death was not publicly confirmed.',
      source='Dead-People.com／埃及媒体（2026-12-27）', wiki=DP + 'nsr-fryd-wsl',
      facts=['职业：伊斯兰法学者、大学教授', '职务：埃及大穆夫提（1996—2002）', '著作：二十余部伊斯兰法专著', '享年：89 岁']),

    P('20261227-nicolae-matcas', '2026-12-27', '尼古拉·马特卡什', 'Nicolae Mătcaș', '摩尔多瓦', 86,
      ['政务', '社科'], '政治人物、语言学家、前教育部长',
      'Moldovan politician, linguist and former Minister of Education',
      '1940 年 4 月 27 日生于卡胡尔县克里哈纳韦克，毕业于摩尔多瓦国立大学，兼从事新闻、语言学与语文学研究，拥有罗马尼亚与摩尔多瓦双重国籍记录。1990—1994 年在米尔恰·德鲁克内阁中出任教育部长；1995 年后赴布加勒斯特，在罗马尼亚教育、研究、青年与体育部任职。曾获共和国勋章及一级劳动勋章。死因未公开。',
      'Born on April 27, 1940, in Crihana Veche, Cahul, he studied at Moldova State University and worked across politics, journalism, linguistics and philology. He served as Minister of Education in the Mircea Druc Cabinet from 1990 to 1994, then worked at Romania’s Ministry of Education, Research, Youth and Sport in Bucharest after 1995. His honours included the Order of the Republic and the Order of Labour, 1st class. His cause of death was not publicly confirmed.',
      source='Dead-People.com／摩尔多瓦媒体（2026-12-27）', wiki=DP + 'nicolae-matcas',
      facts=['职业：政治人物、语言学家、语文学者', '职务：摩尔多瓦教育部长（1990—1994）', '荣誉：共和国勋章、一级劳动勋章', '享年：86 岁']),

    P('20261227-tatiana-tarasova', '2026-12-27', '塔季扬娜·塔拉索娃', 'Tatiana Tarasova', '俄罗斯', 79,
      ['体育'], '俄罗斯花样滑冰传奇教练、编舞、苏联功勋教练、国家队顾问',
      'Soviet and Russian figure skating coach, choreographer and national team adviser',
      '1947 年 2 月 13 日生于莫斯科，5 岁起在冰球教练父亲阿纳托利·塔拉索夫引导下接触花样滑冰，毕业于俄罗斯国立体育、运动、青年与旅游大学。她执教并编排的选手共夺得 8 枚冬奥会金牌（横跨四个分项中的三项）以及 41 枚世锦赛与欧锦赛金牌，被誉为培养世界冠军与奥运冠军最多的花样滑冰教练之一，后任俄罗斯国家队顾问。获苏联功勋教练、俄罗斯联邦荣誉艺术工作者、荣誉勋章、三级祖国功勋勋章等荣誉；2008 年入选世界花样滑冰名人堂。她曾在美国康涅狄格州辛斯伯里居住十余年，2006 年返回俄罗斯，丈夫为钢琴家弗拉基米尔·克拉伊涅夫（2011 年去世）。死因未公开。',
      'Born in Moscow on February 13, 1947, she was introduced to the sport at five by her father, ice hockey coach Anatoly Tarasov. Her students won eight Olympic gold medals across three of the four figure skating disciplines and 41 European and World titles, making her one of the most decorated coaches in the sport’s history. She later advised Russia’s national team and was inducted into the World Figure Skating Hall of Fame in 2008. Honours included Merited Coach of the USSR and Honored Art Worker of the Russian Federation. She lived in Simsbury, Connecticut, for over a decade before returning to Russia in 2006. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／俄罗斯卫星通讯社（2026-12-27）',
      cause='', wiki=DP + 'tatiana-tarasova',
      facts=['职业：花样滑冰教练、编舞', '战绩：弟子获 8 枚冬奥金牌、41 枚欧锦赛/世锦赛金牌', '荣誉：苏联功勋教练、世界花样滑冰名人堂', '享年：79 岁']),

    # ==================== 12-26 Dead-People ====================
    P('20261226-lyukman-adams', '2026-12-26', '柳克曼·亚当斯', 'Lyukman Adams', '俄罗斯', 38,
      ['体育'], '俄罗斯三级跳远运动员、2012 年奥运会选手',
      'Russian Olympic triple jumper',
      '全名 Lyukman Rasakovich Adams，1988 年 9 月 24 日生于列宁格勒（今圣彼得堡），父亲为尼日利亚人、母亲为俄罗斯人，2007 年开启田径生涯，代表俄罗斯参加三级跳远比赛，曾出战 2012 年伦敦奥运会。弟弟莱昂内尔·亚当斯曾是职业足球运动员。2019 年 2 月，体育仲裁法庭对其作出自 2019 年 1 月 31 日起为期四年的禁赛处罚。2026 年 12 月 26 日因心肌梗死逝世。',
      'Born Lyukman Rasakovich Adams in Leningrad on September 24, 1988, to a Nigerian father and Russian mother, he began his athletics career in 2007 and competed in the triple jump for Russia, including at the 2012 London Olympics. In February 2019 the Court of Arbitration for Sport imposed a four-year doping ban effective January 31, 2019. He died of a heart attack on December 26, 2026.',
      source='Dead-People.com／维基百科（2026-12-26）',
      cause='心肌梗死', wiki=DP + 'lyukman-adams',
      facts=['职业：三级跳远运动员', '参赛：2012 年伦敦奥运会', '死因：心肌梗死', '享年：38 岁']),

    P('20261226-ernesto-colnago', '2026-12-26', '埃内斯托·科尔纳戈', 'Ernesto Colnago', '意大利', 94,
      ['体育', '商业'], '意大利自行车运动员、发明家、梅花自行车（Colnago）创始人',
      'Italian cyclist, inventor and founder of Colnago bicycles',
      '1932 年 2 月 9 日生于伦巴第大区坎比亚戈，13 岁起在米兰 Gloria 自行车公司做工并骑行参赛，兼具机械师与车手身份。1952 年创立以自己姓氏命名的 Colnago Ernesto & C. S.r.l.，将自行车制造、工程发明与竞技体育融为一体，使「梅花」成为意大利骑行象征。曾获意大利劳动功勋勋章及意大利共和国功勋勋章指挥官、大军官级荣誉。2020 年出版传记《大师与自行车》（Il Maestro e la bicicletta）；2025 年 5 月米兰理工大学授予其机械工程荣誉硕士学位。据品牌官方声明，他于 12 月 26 日晚因病辞世，五届环法冠军波加查等骑行界人士发文悼念。',
      'Born in Cambiago on February 9, 1932, he began working at the Gloria Bicycle Company in Milan at 13 while racing on its bicycles. In 1952 he founded Colnago Ernesto & C. S.r.l., turning the workshop into one of Italy’s most iconic bicycle brands. He received the Order of Merit for Labour and two grades of the Order of Merit of the Italian Republic; Politecnico di Milano awarded him an honorary master’s degree in mechanical engineering in May 2025. Colnago confirmed his death on the evening of December 26; five-time Tour de France winner Tadej Pogačar was among those who paid tribute.',
      source='Dead-People.com／Colnago 官方声明／腾讯新闻（2026-12-26）',
      cause='因病', wiki=DP + 'ernesto-colnago',
      facts=['职业：自行车运动员、机械师、企业家', '创业：Colnago（梅花）创始人', '荣誉：意大利劳动功勋勋章、共和国功勋大军官勋章', '享年：94 岁']),

    P('20261226-janet-langsam', '2026-12-26', '珍妮特·兰萨姆', 'Janet Langsam', '美国', 91,
      ['文艺', '政务'], '美国文化活动家、艺术家、纽约市文化事务局前副局长',
      'American cultural activist, artist and former deputy commissioner of NYC Cultural Affairs',
      '1935 年 3 月 22 日生于纽约皇后区远洛克威，兼具艺术家、艺术评论家与记者身份，拥有逾 50 年艺术管理经验。她长期推动纽约市艺术家住房保障，并参与市政府权力下放运动，曾任新设立的纽约市文化事务局副局长，横跨 Abe Beame 与 Ed Koch 两届市长任期。死因未公开。',
      'Born in Far Rockaway, Queens, on March 22, 1935, she worked as an artist, critic and journalist with more than five decades in arts administration. A champion of artist housing and municipal decentralization, she served as deputy commissioner of New York City’s newly established Department of Cultural Affairs under mayors Abe Beame and Ed Koch. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-26）', wiki=DP + 'janet-langsam',
      facts=['职业：文化活动家、艺术家、记者', '职务：纽约市文化事务局前副局长', '享年：91 岁']),

    P('20261226-larry-kentera', '2026-12-26', '拉里·肯特拉', 'Larry Kentera', '美国', 102,
      ['体育', '教育'], '美国橄榄球教练、北亚利桑那大学前主教练',
      'American football coach and former Northern Arizona University head coach',
      '原名 Lawrence “Lazo” Kentera，1924 年 4 月 17 日生，毕业于亚利桑那州立大学。1951—1958 年执教加州帕洛弗德学院，1959—1965 年执教圣华金三角洲学院；长期在母校亚利桑那州立大学任 Frank Kush 麾下防守助教。1985—1989 年任北亚利桑那大学 Lumberjacks 主教练，战绩 26 胜 29 负，教练组成员包括后来的 NFL 主帅 Andy Reid、Bill Callahan、Brad Childress 与 Marty Mornhinweg。此后还曾任加拿大橄榄球联盟温尼伯蓝色轰炸机队线卫教练，并赴德国执教基尔波罗的海飓风队。死因未公开。',
      'Born Lawrence “Lazo” Kentera on April 17, 1924, he graduated from Arizona State University and coached at Palo Verde College (1951–1958) and San Joaquin Delta College (1959–1965) before serving for years as a defensive assistant under Frank Kush at Arizona State. He led Northern Arizona University from 1985 to 1989 with a 26–29 record, his staff including future NFL head coaches Bill Callahan, Brad Childress, Marty Mornhinweg and Andy Reid. He later coached the CFL’s Winnipeg Blue Bombers and Germany’s Kiel Baltic Hurricanes. His cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-26）', wiki=DP + 'larry-kentera',
      facts=['职业：橄榄球教练', '职务：北亚利桑那大学主教练（1985—1989）', '享年：102 岁']),

    P('20261226-rogerio-marcico', '2026-12-26', '罗热里奥·马西科', 'Rogério Márcico', '巴西', 96,
      ['文艺'], '巴西演员与配音演员',
      'Brazilian actor and voice actor',
      '1930 年 2 月 24 日生于波苏斯-迪卡尔达斯，演艺生涯自 1949 年延续至 2015 年，横跨电视剧、电影与外语片配音。代表角色包括《我的一棵橙子树》中的保罗、《腹地的恶魔》改编剧中的 Titão Passos、《Chiquititas》中的 José Ricardo 医生，以及 SBT 版《雷克托先生的学生们》中的反派 Pereirinha（1994—1995）；2010 年重返环球电视台在《A Cura》中饰 Ciro Bevilláqua，2015 年主演 Gloob 儿童剧《Buuu》。死因未公开。',
      'Born in Poços de Caldas on February 24, 1930, he worked in television, film and dubbing across a career spanning 1949 to 2015. His roles included Paulo in O Meu Pé de Laranja Lima, Titão Passos in The Devil to Pay in the Backlands, Dr. José Ricardo in Chiquititas, the villain Pereirinha in As Pupilas do Senhor Reitor, and Ciro Bevilláqua in A Cura (2010). He also dubbed foreign films and television productions. His cause of death was not publicly confirmed.',
      source='Dead-People.com／巴西媒体（2026-12-26）', wiki=DP + 'rogerio-marcico',
      facts=['职业：演员、配音演员', '活跃期：1949—2015 年', '享年：96 岁']),

    P('20261226-godfrey-bitok', '2026-12-26', '斯蒂文·比托克', 'Godfrey Bitok', '尼日利亚', 26,
      ['体育'], '尼日利亚职业足球运动员、左边后卫',
      'Nigerian professional footballer (left-back)',
      '全名 Godfrey Bitok Stephen，2000 年 8 月 22 日生于尼日利亚乔斯，并在同城去世。司职左边后卫，曾效力白俄罗斯伊洛奇明斯克区队、波兰亚盖隆尼亚比亚韦斯托克、格鲁吉亚第比利斯迪纳摩与匈牙利迪欧什焦尔；2020 年 1 月与伊洛奇续约两年，2021 年 2 月加盟亚盖隆尼亚，同年 12 月租借至第比利斯迪纳摩，2023 年 2 月与亚盖隆尼亚协议解约。死因未公开。',
      'Born Godfrey Bitok Stephen in Jos on August 22, 2000, he died in the same city. A left-back, he played for Isloch Minsk Raion, Jagiellonia Białystok, Dinamo Tbilisi and Diósgyőr. He renewed with Isloch in January 2020, joined Jagiellonia in February 2021, moved on loan to Dinamo Tbilisi in December 2021 and left Jagiellonia by mutual consent in February 2023. His cause of death was not publicly confirmed.',
      source='Dead-People.com／维基百科（2026-12-26）', wiki=DP + 'godfrey-bitok',
      facts=['职业：足球运动员（左边后卫）', '效力：伊洛奇、亚盖隆尼亚、第比利斯迪纳摩、迪欧什焦尔', '享年：26 岁']),

    P('20261226-mitch-murray', '2026-12-26', '米奇·默里', 'Mitch Murray', '英国', 86,
      ['文艺'], '英国词曲作者、唱片制作人、作家',
      'English songwriter, record producer and author',
      '原名 Lionel Michael Stitcher，1940 年 1 月 30 日生于霍夫。创作或合写的歌曲诞生了 5 首英国冠军单曲与 3 首美国冠军单曲，代表作包括《How Do You Do It?》《I Like It》《You Were Made for Me》，两获艾弗·诺韦洛奖（含吉米·肯尼迪奖），并获英国词曲作者、作曲家与作家协会金质功勋徽章。他亦活跃于广播与喜剧：主持电话点播服务 Dial-A-Disc（日最高接听达 30 万次），1980 年代中期创作并主演电话喜剧节目《The Telefun Show》。死因未公开。',
      'Born Lionel Michael Stitcher in Hove on January 30, 1940, he wrote or co-wrote songs that produced five UK and three US number-one singles, including "How Do You Do It?", "I Like It" and "You Were Made for Me". He won two Ivor Novello Awards and the BASCA Gold Badge of Merit. He also presented the telephone jukebox service Dial-A-Disc, which took up to 300,000 calls a day, and wrote and starred in the mid-1980s comedy series The Telefun Show. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英国媒体（2026-12-26）', wiki=DP + 'mitch-murray',
      facts=['职业：词曲作者、唱片制作人、作家', '代表作：《How Do You Do It?》《I Like It》', '荣誉：两座艾弗·诺韦洛奖', '享年：86 岁']),

    P('20261226-john-grant-13th-earl-of-dysart', '2026-12-26', '约翰·格兰特（第十三代戴萨特伯爵）', 'John Grant, 13th Earl of Dysart', '英国', 80,
      ['政务', '文艺'], '英国贵族、苏格兰地主、作家、苏格兰皇家动物学会前会长',
      'Scottish peer, landowner, writer and former president of the Royal Zoological Society of Scotland',
      '全名 John Peter Grant，1946 年 10 月 22 日生，又称 Johnnie Grant，2003—2011 年称亨廷托尔勋爵，就读于戈登斯敦学校。1987 年继承父亲在凯恩戈姆山脉的罗斯穆尔查斯庄园，此前一年获任因弗内斯郡副郡尉。1975 年起在合作社、土地管理、自然与保护组织任职，1996—2006 年任苏格兰皇家动物学会会长，获伦敦动物学会银质奖章。死因未公开。',
      'Born John Peter Grant on October 22, 1946, and styled Lord Huntingtower from 2003 to 2011, he was educated at Gordonstoun and succeeded to Rothiemurchus in the Cairngorms in 1987. Appointed a deputy lieutenant of Inverness-shire in 1986, he held roles in cooperative, land management and conservation bodies from 1975 and served as president of the Royal Zoological Society of Scotland from 1996 to 2006, receiving the Zoological Society of London’s Silver Medal. His cause of death was not publicly confirmed.',
      source='Dead-People.com／英国媒体（2026-12-26）', wiki=DP + 'john-grant-13th-earl-of-dysart',
      facts=['身份：第十三代戴萨特伯爵、苏格兰贵族与地主', '职务：苏格兰皇家动物学会会长（1996—2006）', '享年：80 岁']),

    P('20261226-shankar-nath-rimal', '2026-12-26', '尚卡尔·纳特·里马尔', 'Shankar Nath Rimal', '尼泊尔', 91,
      ['科技', '文艺'], '尼泊尔土木工程师、建筑师、现代尼泊尔国旗标准化者',
      'Nepalese civil engineer, architect and standardiser of the modern flag of Nepal',
      '1935 年 3 月 5 日生于加德满都坦加尔，早年在科伦坡计划资助下于孟加拉工程学院学习电气工程，后转土木工程并于 1957 年毕业。1962 年应马亨德拉国王之邀，以数学规格确定尼泊尔双三角国旗的绘制标准，相关规范被写入当时的宪法。其建筑设计涵盖加德满都桑德拉烈士门、贾纳克普尔拉马南达门、钱德拉吉里山巴莱什瓦尔神庙、尼泊尔学院大楼、尼泊尔艺术委员会及纳拉扬希蒂宫的部分设计工作。死因未公开。',
      'Born in Tangal, Kathmandu, on March 5, 1935, he first studied electrical engineering under the Colombo Plan before switching to civil engineering, graduating in 1957. At King Mahendra’s request he standardised Nepal’s double-pennant national flag in 1962, formulating the geometric specifications later written into the constitution. His architectural work included Shahid Gate, Ramananda Gate, Bhaleshwar Temple, the Nepal Academy and Nepal Art Council buildings, and work on Narayanhiti Palace. His cause of death was not publicly confirmed.',
      source='Dead-People.com／尼泊尔媒体（2026-12-26）', wiki=DP + 'shankar-nath-rimal',
      facts=['职业：土木工程师、建筑师', '代表：1962 年标准化现代尼泊尔国旗几何规范', '代表建筑：烈士门、尼泊尔学院大楼', '享年：91 岁']),

    P('20261226-aharon-goldfinger', '2026-12-26', '阿哈龙·戈德芬格', 'Aharon Goldfinger', '以色列', 82,
      ['文艺'], '以色列电视先驱、制片人与剪辑师',
      'Polish-born Israeli television producer and editor',
      '波兰出生，16 岁赴伦敦求学，后在以色列国防军炮兵服役，并于耶路撒冷摄影与电影学校接受专业训练。其电影生涯始于参与柯克·道格拉斯、弗兰克·西纳特拉主演的《巨影》拍摄，首部制片作品为《Lahat baMayim》，其后制作《Rak Hayom》《Kompot Na’alayim》。近六十年职业生涯中以以色列第一频道最具代表性，策划并制作政治讽刺节目《Popolitica》，另制作《Siba LeMesiba》《Sha’a Tova》。死因未公开。',
      'Born in Poland, he went to London to study at 16, served in the Israel Defense Forces artillery corps and trained at a photography and cinema school in Jerusalem. He entered film production during the making of Cast a Giant Shadow, with Lahat baMayim as his first production, followed by Rak Hayom and Kompot Na’alayim. Over nearly six decades he became a defining figure at Israeli Channel 1, conceiving and producing Popolitica as well as Siba LeMesiba and Sha’a Tova. His cause of death was not publicly confirmed.',
      source='Dead-People.com／以色列媒体（2026-12-26）', wiki=DP + 'hrvn-gvldpyngr',
      facts=['职业：电视制片人、剪辑师', '代表作：《Popolitica》《Siba LeMesiba》《Sha’a Tova》', '享年：82 岁']),

    P('20261226-iqbal-bahar-chowdhury', '2026-12-26', '伊克巴尔·巴哈尔·乔杜里', 'Iqbal Bahar Chowdhury', '孟加拉国', 86,
      ['文艺'], '孟加拉国新闻主播、朗诵家与配音演员、美国之音孟加拉语部前主任',
      'Bangladeshi news presenter, elocutionist and voice actor',
      '1940 年生，父母为政治活动家兼作家 Habibullah Bahar Chowdhury 与 Anwara Bahar Chowdhury。1949 年起在达卡巴基斯坦广播电台开始播音，与姐姐 Selina 共同主持周播节目《Khela Ghor》；在达卡大学攻读经济学期间参演戏剧《Eureka》，1963 年毕业。1972—2010 年任美国之音孟加拉语部主任，播音与配音生涯延续至 2010 年。2026 年 12 月 26 日因心脏病发作逝世。',
      'Born in 1940 to politician and writer Habibullah Bahar Chowdhury and activist-writer Anwara Bahar Chowdhury, he began broadcasting in 1949 from Radio Pakistan Dhaka and performed with his sister Selina in the weekly programme Khela Ghor. While studying economics at the University of Dhaka he acted in stage productions including Eureka, graduating in 1963. From 1972 to 2010 he headed the Bangla Service of Voice of America. He died of a heart attack on December 26, 2026.',
      source='Dead-People.com／孟加拉国媒体（2026-12-26）', wiki=DP + 'iqbal-bahar-chowdhury',
      cause='心脏病发作',
      facts=['职业：新闻主播、朗诵家、配音演员', '职务：美国之音孟加拉语部主任（1972—2010）', '死因：心脏病发作', '享年：86 岁']),

    P('20261226-ghazale-muhamad', '2026-12-26', '加扎莱·穆罕默德', 'Ghazale Muhamad', '马来西亚', 70,
      ['政务'], '马来西亚政治人物、马六甲州议会前议员及州行政议员',
      'Malaysian politician and former Malacca state assemblyman and executive councillor',
      '全名 Ghazale bin Muhamad，1956 年 8 月 29 日生于马六甲，隶属巫统（UMNO）、国民阵线联盟。2008 年 3 月代表塞尔卡姆选区进入马六甲州议会，2013 年 5 月起代表林鲁选区至 2021 年 11 月；2011 年 4 月至 2013 年 5 月、2013 年 5 月至 2018 年 5 月两度出任马六甲州行政议员，2020 年 5 月至 2021 年 10 月任州议会副议长。在马六甲逝世，死因未公开。',
      'Born Ghazale bin Muhamad in Malacca on August 29, 1956, he was a United Malays National Organisation (UMNO) politician within the Barisan Nasional coalition. He entered the Malacca State Legislative Assembly for Serkam in March 2008 and represented Rim from May 2013 to November 2021. He served on the State Executive Council from 2011 to 2018 and as Deputy Speaker from May 2020 to October 2021. He died in Malacca; his cause of death was not publicly confirmed.',
      source='Dead-People.com／马来西亚媒体（2026-12-26）', wiki=DP + 'ghazale-muhamad',
      facts=['职业：政治人物（巫统）', '职务：马六甲州议员、州行政议员、州议会副议长', '享年：70 岁']),

    P('20261226-humam-abd-al-khaliq-abd-al-ghafur', '2026-12-26', '胡马姆·阿卜杜勒·哈利克·阿卜杜勒·加富尔',
      'Humam Abd al-Khaliq Abd al-Ghafur', '伊拉克', 81,
      ['政务', '科技'], '伊拉克政治人物、学者、前教育部长与核研究中心主任',
      'Iraqi politician, academic and former Minister of Education',
      '1945 年 7 月 1 日生于拉马迪，兼具科研与政府履历。1981 年出任伊拉克核研究中心主任，后任伊拉克原子能组织副主席，主管核研究工作；1992—1998 年及 2001—2003 年两度任教育部长，1992 年起曾任高等教育与科学研究部长，1998 年转任文化与新闻部长。在阿联酋逝世，死因未公开。',
      'Born in Ramadi on July 1, 1945, he combined an academic career with senior government office. In 1981 he headed Iraq’s Nuclear Research Center and later served as vice-president of the Iraqi Atomic Energy Organization. He served as Minister of Education from 1992 to 1998 and again from 2001 to 2003, held the higher education and scientific research portfolio from 1992 and later the culture and information portfolio from 1998. He died in the United Arab Emirates; his cause of death was not publicly confirmed.',
      source='Dead-People.com／伊拉克媒体（2026-12-26）', wiki=DP + 'humam-abd-al-khaliq-abd-al-ghafur',
      facts=['职业：学者、政治人物', '职务：伊拉克教育部长、高等教育与科学研究部长', '履历：伊拉克核研究中心主任、原子能组织副主席', '享年：81 岁']),

    P('20261226-donna-nigh', '2026-12-26', '唐娜·奈', 'Donna Nigh', '美国', 93,
      ['公益', '政务'], '美国公民领袖、慈善家、俄克拉荷马州前第一夫人',
      'American civic leader, philanthropist and former First Lady of Oklahoma',
      '原名 Donna Skinner Nigh，1933 年 3 月 9 日生于俄克拉荷马州莫里斯，在俄克拉荷马城长大，1951 年毕业于 Capitol Hill 高中，后就读中央俄克拉荷马大学。丈夫 George Nigh 曾任俄克拉荷马州州长，她于 1963 年及 1979—1987 年两度出任州第一夫人，并任中央俄克拉荷马大学第一夫人。她长期关注特殊需要群体与残障人士生活质量，1982 年推动通过资助集体之家项目的立法，该项目后以她命名为 Donna Nigh Group Home Program，并入选俄克拉荷马州妇女名人堂。死因未公开。',
      'Born Donna Skinner Nigh in Morris, Oklahoma, on March 9, 1933, she graduated from Capitol Hill High School in 1951 and attended the University of Central Oklahoma. Married to governor George Nigh, she served as First Lady of Oklahoma in 1963 and from 1979 to 1987. She championed services for people with disabilities and helped advance 1982 legislation funding group homes, later named the Donna Nigh Group Home Program, and was inducted into the Oklahoma Women’s Hall of Fame. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-26）', wiki=DP + 'donna-nigh',
      facts=['身份：俄克拉荷马州前第一夫人、慈善家', '贡献：推动残障人士集体之家立法，入选州妇女名人堂', '享年：93 岁']),

    P('20261226-mariona-arolas', '2026-12-26', '马里奥娜·阿罗拉斯', 'Mariona Arolas', '西班牙', 43,
      ['体育', '公益'], '加泰罗尼亚社会活动家、巴萨女足名宿与球员协会成员',
      'Catalan activist and footballer with AJ FC Barcelona Femení',
      '曾效力巴塞罗那足球俱乐部女子队，后以后卫身份代表巴萨球员协会元老队出战，2023—2026 年效力 AJ FCB Femení。2023 年 9 月 27 日担任队长对阵 EC Granollers 一线队，2025 年 4 月 7 日在对阵 Atlétic Masnou B 队的 3-0 比赛中打入第二球。她积极参与球员协会的社会与慈善工作，曾于 2024 年及 2026 年国际妇女节探访 Quatre Camins 少年管教所，支持在押青少年的社会融入，并参加推动足球员权益平等的元老赛。死因未公开。',
      'She played for FC Barcelona Femení and later featured as a defender in veterans’ matches for the club’s Players Association, representing AJ FCB Femení from 2023 to 2026. She captained the side against EC Granollers in September 2023 and scored in a 3–0 win over Atlétic Masnou B in April 2025. Active in the association’s social and charitable work, she visited the Quatre Camins young offenders institute on International Women’s Day in 2024 and 2026 to support reintegration. Her cause of death was not publicly confirmed.',
      source='Dead-People.com／加泰罗尼亚媒体（2026-12-26）', wiki=DP + 'mariona-arolas',
      facts=['职业：足球运动员、社会活动家', '关联：巴塞罗那女足与巴萨球员协会', '享年：43 岁']),

    # ==================== 12-26 ~ 12-27 中文官网 / 权威来源 ====================
    P('20261226-zhao-anjun', '2026-12-26', '赵安君', 'Zhao Anjun', '中国', 93,
      ['教育', '政务'], '大连民族学院（现大连民族大学）党委原书记',
      'Chinese university administrator, former Party Secretary of Dalian Nationalities University',
      '中国共产党优秀党员，大连民族学院（现大连民族大学）党委原书记。据大连民族大学 2026 年 12 月 27 日发布的讣告，赵安君同志因病医治无效，于 2026 年 12 月 26 日在辽宁大连逝世，享年 93 岁。遗体告别仪式定于 12 月 28 日 6 时 45 分在大连市金州区殡仪馆告别厅举行。',
      'A veteran Chinese Communist Party member and former Party Secretary of Dalian Nationalities University (then Dalian Institute of Nationalities), Zhao Anjun died of illness in Dalian, Liaoning, on December 26, 2026, at age 93. According to the university’s obituary issued on December 27, the farewell ceremony was scheduled for 6:45 a.m. on December 28 at the Jinzhou District Funeral Home in Dalian.',
      source='大连民族大学官网讣告（2026-12-27）', level='官方发布·媒体节选',
      cause='因病', wiki='https://new.dlnu.edu.cn/info/1046/35360.htm',
      facts=['身份：中国共产党党员、大连民族大学党委原书记', '卒地：辽宁大连', '死因：因病医治无效', '享年：93 岁']),

    P('20261223-huang-meizhen', '2026-12-23', '黄美真', 'Huang Meizhen', '中国', 93,
      ['教育', '社科'], '复旦大学历史学系教授、原系主任',
      'Chinese historian, professor and former chair of the Department of History at Fudan University',
      '中国共产党党员，复旦大学历史学系教授、原系主任。复旦大学历史学系 2026 年 12 月 26 日晚发布讣告：黄美真同志于 2026 年 12 月 23 日 9 时 50 分在美国纽约逝世，享年 93 岁，遵从本人遗愿，丧事从简。',
      'A Chinese Communist Party member and professor and former chair of the Department of History at Fudan University, Huang Meizhen died in New York at 9:50 a.m. on December 23, 2026, at age 93. The department’s obituary, published on the evening of December 26, stated that funeral arrangements would be kept simple in accordance with her wishes.',
      source='复旦大学历史学系公众号讣告／澎湃新闻（2026-12-26）',
      level='官方发布·媒体节选', wiki='https://www.thepaper.cn/newsDetail_forward_34794807',
      facts=['职业：历史学家、大学教授', '职务：复旦大学历史学系原系主任', '卒地：美国纽约', '享年：93 岁']),

    P('20261225-li-hongwen', '2026-12-25', '李洪文', 'Li Hongwen', '中国', 36,
      ['网络', '农业'], '短视频博主「小李教练回村养鸡」',
      'Chinese internet personality known as "Coach Li Who Returned to the Village to Raise Chickens"',
      '曾从事驾培行业十余年，后返乡创业，在济南南部山区承包 20 亩山林散养 4000 只芦花鸡，以账号「小李教练回村养鸡」在社交平台收获超 200 万粉丝。2026 年 12 月 26 日账号发布家属讣告：李洪文于 12 月 25 日 13 时 30 分因疾病与世长辞，终年 36 岁。12 月 27 日其妻子向极目新闻证实，丈夫因心梗意外离世，此前身体很好、无基础疾病，事发前曾出现背痛但以为是受凉；当时夫妻正准备直播，突发意外经心肺复苏未能抢救回来，留下两个孩子。',
      'Li Hongwen spent over a decade in driver training before returning to his hometown to raise 4,000 Luhua chickens on 20 mu of hillside woodland in southern Jinan; his account "Coach Li Who Returned to the Village to Raise Chickens" amassed more than two million followers. A family obituary posted on December 26 stated that he died at 13:30 on December 25 at age 36. His widow told Jimu News on December 27 that he died of a sudden heart attack while the couple were preparing for a livestream; he had experienced back pain days earlier but assumed it was a cold, and CPR could not revive him. He is survived by two children.',
      source='家属讣告／极目新闻（2026-12-26、27）', level='媒体报道·多方核实',
      cause='心梗', wiki='https://www.ctdsb.net/c1476_202612/2942916.html',
      facts=['身份：短视频博主（超 200 万粉丝）', '创业：济南南部山区散养芦花鸡', '死因：心梗', '享年：36 岁']),

    P('20261226-bilal-abu-issa', '2026-12-26', '比拉尔·阿布·伊萨', 'Bilal Abu Issa', '黎巴嫩', None,
      ['军事', '政务'], '黎巴嫩真主党武装参谋长、高级军事指挥官',
      'Lebanese Hezbollah chief of staff and senior military commander',
      '黎巴嫩真主党高级军事指挥官，2025 年 11 月在以色列击毙其前任海赛姆·阿里·塔巴塔拜后获任真主党武装参谋长，负责重建军事能力并指挥对以作战行动。新华社贝鲁特 12 月 27 日电，真主党旗下灯塔电视台援引该组织声明证实，阿布·伊萨在以军 12 月 26 日晚对黎巴嫩山省多海特霍斯地区一处住宅公寓的空袭中身亡；以军同日发表声明确认实施了该次打击，称行动与美方协调。葬礼于 12 月 27 日在贝鲁特南郊举行。年龄未公开。',
      'Bilal Abu Issa was appointed Hezbollah’s chief of staff in November 2025 after Israel killed his predecessor, Haytham Ali Tabatabai, and oversaw efforts to rebuild the group’s military capabilities. Citing a Hezbollah statement, Xinhua reported on December 27 that Al-Manar TV confirmed Abu Issa was killed in an Israeli airstrike on a residential apartment in Dohat al-Hoss, Mount Lebanon, on the night of December 26. The Israeli military confirmed the strike and said it was coordinated with the United States; his funeral was held in Beirut’s southern suburbs on December 27. His age was not publicly disclosed.',
      source='新华社／english.news.cn（2026-12-27）', level='官方发布·媒体节选',
      cause='空袭身亡', wiki='https://www.news.cn/world/20261227/2cdd489153c1470fbc183dfdc8945f10/c.html',
      facts=['身份：黎巴嫩真主党武装参谋长、高级军事指挥官', '任职：2025 年 11 月起', '死因：以色列空袭', '年龄：未公开'],
      factsEn=['Hezbollah chief of staff and senior military commander', 'Appointed November 2025', 'Killed in an Israeli airstrike']),

    P('20261225-zhu-bangfu', '2026-12-25', '朱邦复', 'Zhu Bangfu', '中国', 89,
      ['科技'], '仓颉输入法发明人、中文资讯化先驱',
      'Chinese computer scientist, inventor of the Cangjie input method',
      '1937 年 10 月 12 日生于湖北黄冈，1950 年随父母移居中国台湾，1957 年毕业于台湾省立农学院农艺系（今中兴大学），曾赴巴西研习音乐理论及作曲。在巴西出版社工作期间萌生改良中文检索与排版的想法，1973 年返台后拆解汉字结构，1976 年发表「中文形意检字法」，后定名「仓颉输入法」；1979—1980 年与宏碁合作推出「天龙中文电脑」。1982 年宣布放弃仓颉输入法专利权、供各界免费使用。1983 年后赴美发展「中文之星」与中文排版系统，1999 年应文化传信集团之邀任副主席并迁居中国澳门，晚年专注中文电子书与汉字基因研究，被誉为「中文电脑之父」。12 月 25 日，朱邦复工作室在官网留言板以「告网友」发布消息：「朱老师于 12 月 25 日凌晨 3:55 安详辞世。」',
      'Born in Huanggang, Hubei, on October 12, 1937, he moved to Taiwan, China, in 1950 and graduated from what is now National Chung Hsing University in 1957 before studying music theory and composition in Brazil. Observing the difficulty of Chinese typesetting, he returned in 1973 and published his shape-based Chinese character input system in 1976, later named the Cangjie input method; he collaborated with Acer on the Tianlong Chinese computer in 1979–1980. In 1982 he renounced his patent so the system could be used freely. He later developed Chinese software in the United States, served as vice-chairman of Culturecom in Hong Kong, China, from 1999 and devoted his later years to Chinese e-books and "Chinese character genes". The Zhu Bangfu Studio announced on its website that he died peacefully at 3:55 a.m. on December 25, 2026, aged 89.',
      source='朱邦复工作室官网留言板／澎湃新闻／中新网（2026-12-25、26）',
      level='官方发布·媒体节选', wiki='https://www.thepaper.cn/newsDetail_forward_34796139',
      facts=['职业：发明家、中文资讯科技先驱', '代表：仓颉输入法、天龙中文电脑', '荣誉：被誉为「中文电脑之父」，1982 年放弃仓颉专利', '享年：89 岁']),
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
        shutil.copy2(BASE / f, Path(str(BASE / f) + '.before-1227-' + ts))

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
        '// 2026 年逝世人物（12-27 近期补录；按日期降序）\n'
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
