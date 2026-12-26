#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-20 ~ 12-25 遗漏人物及讣告，并修正安雯家属讣告信息。

来源：Dead-People.com（today/yesterday/Deaths-in-December-2026）、天津歌舞剧院讣告、
      山东艺术学院讣告、《散文诗》治丧委员会讣告、张静琳女士治丧小组讣告、
      澎湃新闻、环球网、虎扑（检索于 2026-12-26）。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')
DP = 'https://www.dead-people.com/'


def P(id, date, name, orig, country, age, fields, identity, identityEn,
      desc, descEn, source, level='资料汇编·媒体节选', cause='', wiki='',
      bio=None, bioEn=None, facts=None, factsEn=None, summary=None, summaryEn=None):
    """构造一条完整人物记录；默认由身份+描述生成中英文生平与讣告正文。"""
    m, d = date.split('-')[1:]
    who_cn = identity if identity.startswith(country) else country + identity
    cn = bio or (f'{name}（{orig}，{age} 岁），{who_cn}，于 2026 年 {int(m)} 月 {int(d)} 日逝世。\n\n{desc}')
    en = bioEn or (f'{orig} ({age}), {identityEn}, died on December {int(d)}, 2026.\n\n{descEn}')
    return dict(
        id=id, date=date, name=name, nameOrig=orig, country=country, age=age,
        fields=fields, identity=identity, identityCN=identity,
        identityEn=identityEn,
        summary=summary or f'{who_cn}{name}（{orig}），享年{age}岁。',
        summaryCN=f'{who_cn}{name}于 2026 年 12 月 {int(d)} 日逝世，享年 {age} 岁。',
        summaryEn=summaryEn or f'{identityEn}, died at age {age}.',
        bio=cn, bioEn=en,
        facts=facts or ['身份：' + identity, '国籍：' + country, '享年：' + str(age) + ' 岁'],
        factsEn=factsEn or [identityEn, country, f'Died at age {age}'],
        source=source, causeOfDeath=cause, causeCategory='', wikipedia=wiki,
        level=level,
    )


PEOPLE = [
    # ==================== 12-25 国际 ====================
    P('20261225-ted-grossman', '2026-12-25', '泰德·格罗斯曼', 'Ted Grossman', '美国', 95,
      ['影视'], '美国演员与特技演员',
      'American actor and stuntman',
      '原名 Theodore Montford Grossman，1931 年 4 月 7 日生于加利福尼亚州圣莫尼卡，早年曾任警察，后进入影视特技行业，曾为克拉克·盖博、艾伦·拉德担任替身。最知名的是在 1975 年《大白鲨》中担任罗伊·谢德的特技替身，此后参与《夺宝奇兵》系列特技工作，并参与《教父 2》《E.T. 外星人》《人猿星球征服》《独行侠》等影片，影视生涯自 1965 年延续至 2008 年。死因未公开。',
      'Born Theodore Montford Grossman in Santa Monica, California, on April 7, 1931, he worked as a police officer before entering stunt work, doubling for Clark Gable and Alan Ladd. He was best known as Roy Scheider\'s stunt double in Jaws (1975) and later performed stunts in the Indiana Jones films, The Godfather Part II and E.T. the Extra-Terrestrial. His screen career spanned 1965 to 2008; his cause of death was not publicly confirmed.',
      source='Dead-People.com／TMZ（2026-12-25）',
      wiki=DP + 'ted-grossman-stuntman',
      facts=['职业：演员、特技演员', '代表作：《大白鲨》《夺宝奇兵》《教父 2》', '享年：95 岁']),

    P('20261225-gisela-von-wobeser', '2026-12-25', '吉塞拉·冯·沃贝瑟', 'Gisela von Wobeser', '墨西哥', 82,
      ['社科', '教育'], '历史学家、墨西哥历史学院前院长',
      'Mexican historian and former director of the Academia Mexicana de la Historia',
      '全名 Gisela von Wobeser Hoepfner，1944 年 1 月 23 日生于墨西哥城，在墨西哥国立自治大学（UNAM）获历史学学士（1969）、硕士（1978）与博士（1986）学位，博士论文研究殖民时期库埃纳瓦卡—夸乌特拉地区制糖业。1979 年起在 UNAM 任教，1989—1997 年任历史研究所所长，2000—2006 年任人文之家主任，曾任墨西哥历史学院院长，获古根海姆奖学金。死因未公开。',
      'Born in Mexico City on January 23, 1944, she earned her history degrees at the National Autonomous University of Mexico (UNAM), completing a doctorate on the colonial sugar industry in 1986. She taught at UNAM from 1979, directed its Institute of Historical Research from 1989 to 1997 and later headed the Casa de las Humanidades. She also served as director of the Academia Mexicana de la Historia and held a Guggenheim Fellowship; her cause of death was not publicly confirmed.',
      source='Dead-People.com／墨西哥历史学院（2026-12-25）',
      wiki=DP + 'gisela-von-wobeser',
      facts=['职业：历史学家、大学教授', '职务：墨西哥历史学院前院长、UNAM 历史研究所前所长', '荣誉：古根海姆学者', '享年：82 岁']),

    P('20261225-anneli-saaristo', '2026-12-25', '安妮莉·萨里斯托', 'Anneli Saaristo', '芬兰', 77,
      ['文艺'], '芬兰歌手与演员',
      'Finnish singer and actress',
      '全名 Terttu Anneli Orvokki Saaristo，1949 年 2 月 15 日生于芬兰约基奥伊宁，1970 年代起在歌唱比赛与舞厅乐队中演唱，1980 年发行首张专辑《Aina aika rakkauden》。曾两度冲击欧洲歌唱大赛芬兰选拔，1989 年以《La dolce vita》代表芬兰参加第 34 届欧洲歌唱大赛并获第 7 名，另以《Evakon laulu》广为人知。12 月 25 日在坦佩雷因突发医疗事件去世，由经纪人受家属委托公布消息。',
      'Born Terttu Anneli Orvokki Saaristo in Jokioinen on February 15, 1949, she released her first album in 1980 after years of singing with dance orchestras. She represented Finland at the 34th Eurovision Song Contest in 1989 with "La dolce vita", finishing seventh, and is also remembered for "Evakon laulu". She died in Tampere on Christmas Day after a sudden medical episode; her manager announced the news on behalf of her family.',
      source='Yle／Everyday Finland／Dead-People.com（2026-12-25）',
      cause='突发医疗事件', wiki=DP + 'anneli-saaristo',
      facts=['职业：歌手、演员', '代表：《La dolce vita》（1989 欧洲歌唱大赛芬兰代表）', '卒地：坦佩雷', '享年：77 岁']),

    P('20261225-pedro-chavez', '2026-12-25', '佩德罗·查韦斯', 'Pedro Chávez', '古巴', 90,
      ['体育'], '古巴棒球运动员与教练',
      'Cuban baseball player and manager',
      '全名 Pedro Chávez González，1936 年 6 月 7 日生于古巴基维坎，16 岁起在基维坎联赛打球，1955—1959 年效力古巴业余联赛顶级球队，后在 Pedro Betancourt 独立联赛赢得三冠王。古巴国家系列赛创办后，他代表西方队登场，随后加入哈瓦那工业队（Industriales），随队四连冠，是古巴棒球早期明星之一。死因未公开。',
      'Born June 7, 1936, in Quivicán, he began playing at 16 and spent four seasons in the top-level Cuban Amateur League before winning the Triple Crown in the independent Pedro Betancourt League. He debuted in the first Cuban National Series with Occidentales and then joined Industriales of Havana, becoming one of the league\'s early stars and winning four consecutive championships. His cause of death was not publicly confirmed.',
      source='Dead-People.com（2026-12-25）',
      wiki=DP + 'pedro-chavez',
      facts=['职业：棒球运动员、教练', '效力：哈瓦那工业队（Industriales）', '荣誉：国家系列赛四连冠、三冠王', '享年：90 岁']),

    P('20261225-kazimierz-wisniak', '2026-12-25', '卡齐米日·维希尼亚克', 'Kazimierz Wiśniak', '波兰', 95,
      ['文艺'], '波兰舞台美术设计师、插画家与平面艺术家',
      'Polish set designer, illustrator and graphic artist',
      '1931 年 12 月 11 日生于波兰罗兹，1959 年毕业于克拉科夫美术学院室内建筑与舞台美术系。他是克拉科夫著名卡巴莱「Piwnica pod Baranami」的联合创始人之一，兼从事绘画、漫画、服装设计与写作，并与 Piotr Skrzynecki 合作创作漫画《Szaszkiewicz》。死因未公开。',
      'Born in Łódź on December 11, 1931, he graduated from the Academy of Fine Arts in Kraków in 1959 in interior architecture and scenography. He was a co-founder of the legendary cabaret Piwnica pod Baranami and also worked as a painter, caricaturist, costume designer and writer, collaborating with Piotr Skrzynecki on the comic Szaszkiewicz. His cause of death was not publicly confirmed.',
      source='Dead-People.com／波兰媒体（2026-12-25）',
      wiki=DP + 'kazimierz-wisniak',
      facts=['职业：舞台美术设计师、插画家、漫画家', '代表：联合创办 Piwnica pod Baranami', '享年：95 岁']),

    # ==================== 12-24 补漏 ====================
    P('20261224-don-coleman', '2026-12-24', '唐·科尔曼', 'Don Coleman', '美国', 74,
      ['体育', '商业'], '美国前橄榄球运动员、广告业高管、GlobalHue 创始人',
      'American former football player and advertising executive, founder of GlobalHue',
      '全名 Donald Alvin Coleman，1952 年 1 月 11 日生于俄亥俄州托莱多，1971—1973 年效力密歇根大学橄榄球队，1974—1978 年在 NFL 新奥尔良圣徒队与纽约喷气机队效力。退役后转入广告业，创办主打多元文化市场的 GlobalHue，成为美国规模较大的非裔美国人-owned 广告代理公司之一。死因未公开。',
      'Born Donald Alvin Coleman in Toledo, Ohio, on January 11, 1952, he played college football at Michigan (1971–1973) and professionally for the New Orleans Saints and New York Jets (1974–1978). After his football career he founded GlobalHue, one of the largest multicultural advertising agencies in the United States. His cause of death was not publicly confirmed.',
      source='Dead-People.com／美国媒体（2026-12-24）',
      wiki=DP + 'don-coleman-linebacker',
      facts=['职业：前 NFL 球员、广告业高管', '创业：GlobalHue 创始人', '享年：74 岁']),

    P('20261224-gennady-pishchayev', '2026-12-24', '根纳季·皮夏耶夫', 'Gennady Pishchayev', '俄罗斯', 99,
      ['文艺'], '俄罗斯歌剧男高音',
      'Russian opera singer and lyric tenor altino',
      '全名 Gennady Mikhaylovich Pishchayev，1927 年 7 月 30 日生于苏联巴什基尔自治共和国济尔甘，天生缺少一臂却坚持音乐道路，演艺生涯自 1953 年延续至 2026 年。1965 年获俄罗斯苏维埃联邦社会主义共和国荣誉艺术家称号，并获友谊勋章。死因未公开。',
      'Born Gennady Mikhaylovich Pishchayev on July 30, 1927, in Zirgan in the Bashkir ASSR, he was born without an arm but pursued a long singing career spanning 1953 to 2026. He was named an Honored Artist of the RSFSR in 1965 and received the Order of Friendship. His cause of death was not publicly confirmed.',
      source='Dead-People.com／俄罗斯媒体（2026-12-24）',
      wiki=DP + 'gennady-pishchayev',
      facts=['职业：歌剧男高音（抒情男高音）', '荣誉：RSFSR 荣誉艺术家、友谊勋章', '享年：99 岁']),

    P('20261224-clarence-munyai', '2026-12-24', '克拉伦斯·穆亚伊', 'Clarence Munyai', '南非', 28,
      ['体育'], '南非短跑运动员、200 米前国家纪录保持者',
      'South African sprinter and former 200 m national record holder',
      '1998 年 2 月 20 日生于约翰内斯堡，主攻 200 米。2016 年里约奥运会参加 200 米预赛跑出 20.66 秒；2018 年 3 月 16 日在南非全国锦标赛以 19.69 秒刷新南非 200 米国家纪录，成为该项目代表人物之一。2020 年东京奥运会参加 200 米与 4×100 米接力，2026 年参加 Enhanced Games。死因未公开。',
      'Born in Johannesburg on February 20, 1998, he competed in the 200 metres at the 2016 Rio Olympics and set the South African national record of 19.69 seconds at the national championships on March 16, 2018. He also competed in the 200 m and 4×100 m relay at the Tokyo 2020 Olympics and took part in the 2026 Enhanced Games. His cause of death was not publicly confirmed.',
      source='Dead-People.com／南非媒体（2026-12-24）',
      wiki=DP + 'clarence-munyai',
      facts=['职业：短跑运动员（200 米）', '纪录：2018 年 19.69 秒创南非国家纪录', '参赛：2016、2020 奥运会', '享年：28 岁']),

    P('20261224-marcello-agnoletto', '2026-12-24', '马切洛·阿尼奥莱托', 'Marcello Agnoletto', '意大利', 94,
      ['体育'], '意大利足球运动员',
      'Italian footballer',
      '1932 年 1 月 2 日生于意大利蒙特贝卢纳，司职中场，在意甲效力六个赛季，代表帕多瓦、桑普多利亚与维琴察出场 118 次、打入 6 球。1956 年 11 月 11 日对瑞士的比赛中唯一一次代表意大利国家队出场。死因未公开。',
      'Born in Montebelluna on January 2, 1932, he played as a midfielder across six Serie A seasons for Calcio Padova, U.C. Sampdoria and L.R. Vicenza, making 118 appearances and scoring six goals. He earned his sole Italy cap on November 11, 1956, against Switzerland. His cause of death was not publicly confirmed.',
      source='Dead-People.com／意大利媒体（2026-12-24）',
      wiki=DP + 'marcello-agnoletto',
      facts=['职业：足球运动员（中场）', '意甲：6 季 118 场 6 球', '国家队：1956 年对瑞士出场 1 次', '享年：94 岁']),

    P('20261224-samuele-esposito', '2026-12-24', '萨穆埃莱·埃斯波西托', 'Samuele Esposito', '意大利', 19,
      ['体育'], '意大利足球运动员、波蒂奇 1906 中场',
      'Italian footballer, midfielder for Portici 1906',
      '2007 年出生，司职中场，出身尤韦斯塔比亚青训，先后效力帕加内塞、庞贝、圣玛丽亚拉卡里塔等球队；2026 年夏参加马蒂纳俱乐部季前集训后加盟波蒂奇 1906，并在俱乐部青训学院担任 2013、2014 年龄段小球员教练。据意大利当地媒体报道，他于 12 月 23 日至 24 日夜间在睡梦中突然离世，具体死因待尸检确认。波蒂奇 1906 俱乐部发布讣告悼念。',
      'Born in 2007, he was a midfielder trained in the Juve Stabia academy who played for Paganesi, Pompei and Santa Maria La Carità before joining Portici 1906 in the summer of 2026, where he also coached youth players born in 2013 and 2014. According to Italian media, he died suddenly in his sleep overnight between December 23 and 24; an autopsy was arranged to determine the cause. Portici 1906 issued a club statement mourning him.',
      source='波蒂奇 1906 俱乐部讣告／虎扑（2026-12-26）',
      level='媒体报道·多方核实', cause='睡梦中猝逝，死因待尸检',
      wiki='https://news.qq.com/rain/a/20261226A01LVF00',
      facts=['职业：足球运动员（中场）、青训教练', '效力：波蒂奇 1906', '死因：初步称睡梦中离世，待尸检', '享年：19 岁']),

    P('20261224-zou-yuehan', '2026-12-24', '邹岳汉', 'Zou Yuehan', '中国', 90,
      ['文艺'], '散文诗作家、编辑家、中国首家散文诗期刊《散文诗》创刊主编',
      'Chinese prose-poet, editor and founding editor-in-chief of Sanwenshi (Prose Poetry)',
      '1937 年 11 月 24 日生于湖南益阳，1959 年开始发表作品，1993 年加入中国作家协会，国家一级作家，曾任益阳市文联主席。1985 年在益阳创办中国现当代文学期刊史上首家散文诗期刊《散文诗》并任主编十五年，将单期发行量推至七万份；2000 年起连续主编《中国年度散文诗》二十余年。著有散文诗集《启明星》《时光之水》《青春树下》、诗集《远去的帆》及史论《中国当代散文诗发展简史》等，获「中国散文诗重大贡献奖」「百年新诗贡献奖·编辑贡献奖」。2026 年 12 月 24 日 20 时 28 分在益阳市第五人民医院因病医治无效逝世，邹岳汉先生治丧委员会于 12 月 25 日发布讣告。',
      'Born in Yiyang, Hunan, on November 24, 1937, he began publishing in 1959 and joined the Chinese Writers Association in 1993. In 1985 he founded Sanwenshi, China\'s first dedicated prose-poetry journal, and served as its editor-in-chief for 15 years; from 2000 he edited the annual anthology Chinese Prose Poetry for more than two decades. His works include Qimingxing, Shiguang Zhishui and a history of contemporary Chinese prose poetry. He died of illness in Yiyang at 20:28 on December 24.',
      source='邹岳汉先生治丧委员会讣告／澎湃新闻（2026-12-24/25）',
      level='官方发布·媒体节选', cause='因病医治无效',
      wiki='https://news.qq.com/rain/a/20261225A0BVYE00',
      bio='邹岳汉（1937 年 11 月 24 日—2026 年 12 月 24 日），湖南益阳人，著名诗人、编辑家、国家一级作家，中国散文诗的开拓者和代表人物，中国首家散文诗期刊《散文诗》创刊主编。\n\n2026 年 12 月 25 日，邹岳汉先生治丧委员会发布讣告：邹岳汉先生因病医治无效，于 2026 年 12 月 24 日 20 时 28 分在益阳市第五人民医院逝世，享年 90 岁。\n\n他 1959 年开始发表作品，1993 年加入中国作家协会，曾任益阳市文联主席。1985 年在益阳创办中国现当代文学期刊史上第一家散文诗期刊《散文诗》，任主编十五年，单期发行量达七万份；2000 年起连续主编《中国年度散文诗》二十余年，为散文诗文体建立年度档案。著有散文诗集《启明星》《时光之水》《青春树下》，诗集《远去的帆》，史论《中国大陆近 20 年散文诗发展概观》《中国当代散文诗发展简史》等，曾获「中国散文诗重大贡献奖」「百年新诗贡献奖·编辑贡献奖」等荣誉。',
      facts=['职业：散文诗作家、编辑家、一级作家', '创办：《散文诗》杂志（1985）', '主编：《中国年度散文诗》二十余年', '享年：90 岁']),

    # ==================== 12-22 补漏 ====================
    P('20261222-jin-kaihua', '2026-12-22', '靳凯华', 'Jin Kaihua', '中国', 90,
      ['文艺', '教育'], '钢琴家、教育家、《歌唱祖国》首位钢琴演奏者',
      'Chinese pianist and music educator, first pianist to perform "Singing the Motherland"',
      '1936 年 9 月 21 日生，中共党员，一级演奏员，长期任职于天津歌舞剧院，曾任乐队队长、艺术室主任、艺术培训中心主任及天津钢琴专业委员会副会长兼秘书长。1950 年 9 月，年仅 14 岁的她为王莘刚创作的《歌唱祖国》试弹，并在同年 9 月下旬天津市耀华中学首演中担任钢琴伴奏，成为钢琴奏响《歌唱祖国》的第一人，70 余年间弹奏该曲上千次。她还是第一届中国国际钢琴比赛及第一届中国国际非职业钢琴比赛的发起人与策划人，创办天津成人钢琴学会，2024 年获「光荣在党 50 年」纪念章。2026 年 12 月 22 日 17 时 04 分在天津逝世，天津歌舞剧院于 12 月 24 日发布讣告。',
      'Born on September 21, 1936, she was a first-class performer and longtime pianist at the Tianjin Song and Dance Theatre. In September 1950, at age 14, she was asked by composer Wang Xin to try out his new song "Singing the Motherland" and accompanied its public premiere at Tianjin Yaohua High School, becoming the first pianist to play the patriotic anthem; she performed it over a thousand times in the following seven decades. She initiated the first China International Piano Competition and founded the Tianjin Adult Piano Association. She died in Tianjin at 17:04 on December 22.',
      source='天津歌舞剧院讣告／澎湃新闻（2026-12-24/25）',
      level='官方发布·媒体节选',
      wiki='https://www.thepaper.cn/newsDetail_forward_34784090',
      bio='靳凯华（1936 年 9 月 21 日—2026 年 12 月 22 日），著名钢琴家、教育家，《歌唱祖国》的首位钢琴演奏者，一级演奏员，生前长期在天津歌舞剧院工作。\n\n2026 年 12 月 24 日，天津歌舞剧院发布讣告：靳凯华于 2026 年 12 月 22 日 17 时 04 分在天津逝世，享年 90 岁。\n\n她曾任天津歌舞剧院乐队队长、艺术室主任、艺术培训中心主任，天津钢琴专业委员会副会长兼秘书长，是第一届中国国际钢琴比赛及第一届中国国际非职业钢琴比赛的发起人、策划人，创办天津成人钢琴学会，2024 年荣获「光荣在党 50 年」纪念章。1950 年 9 月，时任天津音乐工作团团长的王莘请 14 岁的靳凯华试弹刚创作完成的《歌唱祖国》；同年 9 月下旬该曲在天津市耀华中学首次公演，由王莘指挥、王巍领唱、靳凯华担任钢琴伴奏。此后 70 余年她弹奏《歌唱祖国》上千次，曾说「这首歌早已融入我的血液，成为我一生的信仰」。',
      facts=['职业：钢琴家、教育家、一级演奏员', '代表：1950 年首演《歌唱祖国》钢琴伴奏', '贡献：发起中国国际钢琴比赛、创办天津成人钢琴学会', '享年：90 岁']),

    # ==================== 12-20 补漏 ====================
    P('20261220-chen-fengyu', '2026-12-20', '陈凤玉', 'Chen Fengyu', '中国', 93,
      ['文艺', '教育'], '山东艺术学院教授、画家、山东省女画家协会创会副会长',
      'Chinese painter and professor at Shandong University of Art and Design',
      '1934 年生于哈尔滨，满族，1953 年考入东北美术专科学校，1956 年考入鲁迅美院中国画系，1960 年毕业后分配至山东艺术专科学校，山东艺术学院成立后任教至退休，执教四十年、从艺八十载。早期研教中国画，尤长工笔写意人物、墨鱼；退休后三十余年专研油画，探索中西绘画融合，提出「意向油画」命题。曾任山东省女画家协会创会副会长、中国美术家协会会员、山东省政协第六、七届常委。2026 年 12 月 20 日 20 时 56 分在家中安然辞世，享年 93 岁；遵照遗愿不设灵堂、不举行仪式、不占土地安葬，择期送回哈尔滨融入松花江。山东艺术学院于 12 月 24 日发布讣告。',
      'Born in Harbin in 1934, she studied at the Lu Xun Academy of Fine Arts and taught at Shandong University of Art and Design for four decades. She first worked in traditional Chinese painting and, after retirement, devoted more than thirty years to oil painting, developing the concept of "image-based oil painting". She died peacefully at home on December 20 at 20:56; in accordance with her wishes, no memorial service was held and her remains will be returned to Harbin.',
      source='山东艺术学院讣告（2026-12-24，经腾讯新闻）',
      level='官方发布·媒体节选',
      wiki='https://news.qq.com/rain/a/20261225A0HKP700',
      bio='陈凤玉（1934—2026 年 12 月 20 日），女，满族，生于哈尔滨，山东艺术学院教授，山东省女画家协会创会副会长、顾问，中国美术家协会会员，山东省政协第六、七届常委。\n\n2026 年 12 月 24 日，山东艺术学院发布讣告：陈凤玉先生于 2026 年 12 月 20 日 20 时 56 分在家中安然辞世，享年九十三岁。遵照其生前遗愿，不设灵堂，不举行任何仪式，不占用土地安葬，择期送回故乡哈尔滨，融入松花江。\n\n她 1953 年考入东北美术专科学校（鲁美附中），1956 年考入鲁迅美院中国画系，1960 年毕业分配到山东艺术专科学校，执教四十年、从艺八十载。早期研教中国画，尤长工笔写意人物、墨鱼；退休后三十余年专研油画，提出「意向油画」命题，以作品赞美生命、写照人生。2025 年 12 月曾举办「和谐之韵——陈凤玉教授意象油画展」。',
      facts=['职业：画家、山东艺术学院教授', '艺术：早期中国画、晚年「意向油画」', '遗愿：不设灵堂、不办仪式、回归松花江', '享年：93 岁']),
]

# 家属 12-26 正式讣告对安雯（张静琳）信息的修正
AN_WEN_UPDATE = {
    'id': '20261220-an-wen',
    'date': '2026-12-20',
    'name': '安雯',
    'nameOrig': 'An Wen',
    'country': '中国',
    'age': 65,
    'fields': ['影视', '文艺'],
    'identity': '演员、歌手，87 版《红楼梦》晴雯扮演者',
    'identityCN': '演员、歌手，87 版《红楼梦》晴雯扮演者',
    'identityEn': 'Chinese actress and singer, known for portraying Qingwen in Dream of the Red Chamber',
    'summary': '中国演员、歌手安雯（原名张静琳）因在 87 版《红楼梦》中饰演晴雯家喻户晓，于 2026 年 12 月 20 日在北京逝世，家属讣告称享年 65 岁。',
    'summaryCN': '中国演员、歌手安雯（原名张静琳）于 2026 年 12 月 20 日在北京逝世，家属讣告称享年 65 岁。',
    'summaryEn': 'Chinese actress and singer An Wen (born Zhang Jinglin), best known as Qingwen in the 1987 Dream of the Red Chamber, died in Beijing on December 20; her family announced she was 65.',
    'bio': '安雯（原名张静琳，1961—2026 年 12 月 20 日），生于天津，中国内地女演员、歌手、作家。\n\n2026 年 12 月 26 日，张静琳女士治丧小组发布讣告：「张静琳女士，因病于 2026 年 12 月 20 日在北京逝世，享年 65 岁。遵照家属意愿，丧事从简，谢绝吊唁，不打扰逝者安宁。」此前媒体多报道其生于 1968 年、终年 58 岁，享年以家属正式讣告为准。\n\n她 10 岁考入中国戏曲学院，师从京剧大师张君秋，主攻青衣、刀马旦。1985 年参演《四世同堂》进入影视圈，1987 年在央视版《红楼梦》中饰演晴雯，「晴雯撕扇」「病补雀金裘」成为经典片段；她也是歌手，首唱《黄土高坡》，2025 年出版随笔集《坦荡地活》。',
    'bioEn': 'An Wen (born Zhang Jinglin, 1961 – December 20, 2026) was a Chinese actress, singer and writer born in Tianjin. Trained in Peking opera under Zhang Junqiu from age 10, she became a household name as Qingwen in the 1987 TV adaptation of Dream of the Red Chamber, and also sang the hit "Huangtu Gaopo". On December 26 her family issued an obituary stating that she died of illness in Beijing on December 20 at age 65 and requesting a simple funeral with no condolence visits; earlier media reports had given her age as 58.',
    'facts': ['职业：演员、歌手、作家', '原名：张静琳', '代表：87 版《红楼梦》晴雯、《黄土高坡》', '死因：因病', '享年：65 岁（家属讣告）'],
    'factsEn': ['Chinese actress, singer and writer', 'Born Zhang Jinglin', 'Known as Qingwen in Dream of the Red Chamber (1987)', 'Died of illness at age 65 per family obituary'],
    'source': '张静琳女士治丧小组讣告／环球网（2026-12-26）',
    'causeOfDeath': '因病',
    'causeCategory': '疾病',
    'wikipedia': 'https://baike.baidu.com/item/安雯',
    'region': '中国',
    'verified': True,
    'portrait': None,
}
AN_WEN_OBIT = {
    'level': '官方发布·媒体节选',
    'source': '张静琳女士治丧小组讣告／环球网（2026-12-26）',
    'textCN': AN_WEN_UPDATE['bio'],
    'textEn': AN_WEN_UPDATE['bioEn'],
    'text': AN_WEN_UPDATE['bio'],
}


def make_rec(p):
    return dict(
        id=p['id'], date=p['date'], name=p['name'], nameOrig=p['nameOrig'],
        country=p['country'], age=p['age'], fields=p['fields'],
        identity=p['identity'], identityCN=p['identityCN'], identityEn=p['identityEn'],
        summary=p['summary'], summaryCN=p['summaryCN'], summaryEn=p.get('summaryEn', p['summary']),
        bio=p['bio'], bioEn=p['bioEn'], facts=p['facts'], factsEn=p['factsEn'],
        source=p['source'], causeOfDeath=p.get('causeOfDeath', ''),
        causeCategory=p.get('causeCategory', ''), wikipedia=p.get('wikipedia', ''),
        region=p['country'], verified=True, portrait=None, obit=True,
    )


def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    files = ['archive-data/2026.js', 'data/deaths.js', 'data/obits.js', 'archive-data/archive-index.js']
    for f in files:
        shutil.copy2(BASE / f, Path(str(BASE / f) + '.before-1226-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    new_ids = {r['id'] for r in records}
    all_ids = new_ids | {AN_WEN_UPDATE['id']}
    print('构建', len(records), '条新增 + 1 条更新', flush=True)

    # 1. archive-data/2026.js
    at = (BASE / 'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    old_existing = {r['id'] for r in arr if r['id'] in all_ids}
    arr = [r for r in arr if r['id'] not in all_ids] + records + [AN_WEN_UPDATE]
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE / 'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-26 近期补录；按日期降序）\n'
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
                r['identityEn'], r.get('summaryEn', r['summary']), r['bioEn'], r['factsEn']]
    home = [to_row(r) for r in records] + [to_row(AN_WEN_UPDATE)]
    dd['rows'] = [row for row in dd['rows'] if row[0] not in all_ids] + home
    dd['rows'].sort(key=lambda r: str(r[ci['date']] or ''), reverse=True)

    # 3. data/obits.js
    ot = (BASE / 'data/obits.js').read_text(encoding='utf-8')
    od = json.loads(re.search(r'window\.OBITS_DATA\s*=\s*(\{.*\})\s*;?\s*$', ot, re.S).group(1))
    for p, r in zip(PEOPLE, records):
        od[r['id']] = {'level': p['level'], 'source': r['source'],
                       'textCN': r['bio'].strip(), 'textEn': (r['bioEn'] or r['summary']).strip(),
                       'text': r['bio'].strip()}
    od[AN_WEN_UPDATE['id']] = AN_WEN_OBIT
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
