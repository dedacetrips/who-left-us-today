#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""补录 2026-12-23 ~ 12-25 过世人物及讣告，并补齐 12-22 遗漏条目。

来源：新华社、北京人民艺术剧院讣告、中国中医科学院西苑医院讣告、澎湃新闻、
      极目新闻、北京时间、英文维基百科 Deaths in 2026、中文维基百科
      2026年12月逝世人物列表、Dead-People.com（检索于 2026-12-25）。
"""
import json, re, shutil, datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')


def P(id, date, name, orig, country, age, fields, identity, identityEn,
      desc, descEn, source, level='资料汇编·媒体节选', cause='', wiki='',
      bio=None, bioEn=None, facts=None, factsEn=None):
    """构造一条完整人物记录；默认由身份+描述生成中英文生平与讣告正文。"""
    m, d = date.split('-')[1:]
    who_cn = identity if identity.startswith(country) else country + identity
    cn = bio or (f'{name}（{orig}，{age} 岁），{who_cn}，于 2026 年 {int(m)} 月 {int(d)} 日逝世。\n\n{desc}')
    en = bioEn or (f'{orig} ({age}), {identityEn}, died on December {int(d)}, 2026.\n\n{descEn}')
    return dict(
        id=id, date=date, name=name, nameOrig=orig, country=country, age=age,
        fields=fields, identity=identity, identityCN=identity,
        identityEn=identityEn,
        summary=f'{identity}{orig}，享年{age}岁。',
        summaryCN=f'{country}{identity}{name}于 2026 年 12 月 {int(d)} 日逝世，享年 {age} 岁。',
        bio=cn, bioEn=en,
        facts=facts or ['身份：' + identity, '国籍：' + country, '享年：' + str(age) + ' 岁'],
        factsEn=factsEn or [identityEn, country, f'Died at age {age}'],
        source=source, causeOfDeath=cause, causeCategory='', wikipedia=wiki,
        level=level,
    )


WIKI = 'https://en.wikipedia.org/wiki/Deaths_in_2026'
DP = 'https://www.dead-people.com/'

PEOPLE = [
    # ==================== 12-25 ====================
    P('20261225-liu-jianxun', '2026-12-25', '刘建勋', 'Liu Jianxun', '中国', 71,
      ['医药', '学术'], '中药药理学家、中国中医科学院首席研究员、西苑医院原副院长',
      'Chinese pharmacologist of traditional Chinese medicine and chief researcher at the China Academy of Chinese Medical Sciences',
      '中国共产党的优秀党员，国家重点基础研究发展计划（973计划）项目首席科学家，岐黄学者、岐黄工程首席科学家，全国老中医药专家学术经验继承工作指导老师。因病于 2026 年 12 月 25 日 5 时 15 分在北京逝世。遗体告别仪式定于 12 月 27 日上午在八宝山殡仪馆菊厅举行。',
      'A senior researcher and former vice president of Xiyuan Hospital, China Academy of Chinese Medical Sciences, he was chief scientist of a National Basic Research Program project and a Qihuang Scholar. He died of illness in Beijing at 5:15 a.m.; the farewell ceremony was scheduled for December 27 at Babaoshan Funeral Home.',
      source='中国中医科学院西苑医院刘建勋同志治丧小组讣告（经京报网，2026-12-25）',
      level='官方发布·媒体节选', cause='因病',
      wiki='https://news.bjd.com.cn/2026/12/25/12081410.shtml',
      bio='刘建勋（—2026 年 12 月 25 日），中国共产党的优秀党员，我国著名中药药理学家，国家重点基础研究发展计划项目首席科学家，岐黄学者、岐黄工程首席科学家，全国老中医药专家学术经验继承工作指导老师，中国中医科学院首席研究员、中国中医科学院西苑医院原副院长。\n\n2026 年 12 月 25 日，中国中医科学院西苑医院刘建勋同志治丧小组发布讣告：刘建勋同志因病于 2026 年 12 月 25 日 5 时 15 分在北京逝世，享年 71 岁。兹定于 2026 年 12 月 27 日（星期日）上午 7 时在八宝山殡仪馆菊厅举行遗体告别仪式。',
      facts=['职业：中药药理学家、首席研究员', '职务：中国中医科学院西苑医院原副院长', '荣誉：岐黄学者、973 项目首席科学家', '享年：71 岁']),

    P('20261225-ding-haipeng', '2026-12-25', '丁海鹏', 'Ding Haipeng', '中国', 36,
      ['公益', '商业'], '甘肃临夏「马丁团队」创始人、拉面电商创业者',
      'Chinese entrepreneur and founder of the Martin Team in Linxia, Gansu',
      '网名「马丁黑钻」，16 岁外出学做拉面，后创办马丁电子商务，带动临夏周边青年销售拉面调料并孵化牛肉、服装、水果等产业。积石山地震时带领团队在零下 10℃ 的严寒中赴陈家村为灾区群众做热面十余天；2022 年上海清真食品紧缺时筹集价值 70 万元、120 吨牛肉面与面片驰援松江。患病一年后于 2026 年 12 月病逝，按当地习俗安葬于临夏老家。',
      'Known online as "Martin Black Diamond", he started making lanzhou hand-pulled noodles at 16 and later founded the Martin e-commerce team in Linxia, Gansu. He led volunteers to cook hot noodles in minus-10°C weather in Chenjia Village after the Jishishan earthquake, and in 2022 organized 120 tonnes of noodles worth 700,000 yuan for Shanghai. He died of illness at age 36.',
      source='极目新闻（2026-12-25，经家属与友人核实）',
      level='媒体报道·多方核实', cause='因病',
      wiki='https://www.163.com/dy/article/LF0OETGN053469LG.html',
      bio='丁海鹏（1990—2026 年 12 月），甘肃临夏「马丁团队」创始人、青年创业者，快手账号「马丁黑钻」拥有 28.8 万粉丝。他 16 岁离家做拉面十余年，后创办马丁电子商务，带动临夏县及周边兄弟销售拉面调料，并衍生牛肉、服装、水果、车行等产业。\n\n2023 年甘肃积石山地震后，他带领团队关停店铺赶赴受灾最重的陈家村，在零下 10℃ 里揉开冻硬的面团，连续十多天为乡亲做热汤面，是上百支救援团队中坚持最久的之一。2022 年春上海清真食品紧缺时，他迅速凑齐价值 70 万元的物资，4 辆卡车满载 120 吨牛肉面、面片，行驶 50 多个小时抵达上海松江。\n\n2026 年 12 月 25 日，其弟丁海杰向极目新闻证实，丁海鹏已因病去世，年仅 36 岁，患病约一年，丧事按当地习俗在临夏老家办理。临夏市作协副主席马忠英作诗《那碗面凉了》悼念。',
      facts=['身份：甘肃临夏「马丁团队」创始人', '网名：马丁黑钻', '公益：驰援积石山地震、2022 年驰援上海 120 吨面', '享年：36 岁']),

    # ==================== 12-24 中国 ====================
    P('20261224-wang-leyi', '2026-12-24', '王乐义', 'Wang Leyi', '中国', 86,
      ['其他', '军政'], '全国劳动模范、「最美奋斗者」、「冬暖式蔬菜大棚之父」',
      'Chinese agricultural innovator and model worker, pioneer of solar-heated winter greenhouses',
      '1941 年 11 月生，山东寿光三元朱村原党支部书记。1978 年当选村支书，同年确诊直肠癌并做改道手术，仍带着粪袋扎根乡村数十年。1989 年带领 17 名党员干部成功建起不靠燃煤、依靠太阳能增温的冬暖式蔬菜大棚，结束了我国北方冬季吃不上新鲜蔬菜的历史，并带队把技术无偿推广到全国 26 个省区市。系党的十五大至十九大代表，获全国劳动模范、全国优秀共产党员、「最美奋斗者」「100 位新中国成立以来感动中国人物」等荣誉。12 月 24 日 11 时 29 分在潍坊逝世，26 日上午在潍坊市第二殡仪馆送别。',
      'Born in November 1941 in Sanyuanzhu Village, Shouguang, Shandong, he became village party secretary in 1978 while battling rectal cancer. In 1989 he led 17 party members to build China\'s first solar-heated winter greenhouse without coal, ending the scarcity of fresh vegetables in northern winters. He shared the technology free of charge across 26 provinces and was named a National Model Worker and "Most Beautiful Struggler". He died in Weifang at 11:29 a.m. on December 24.',
      source='新华社、王乐义同志治丧小组讣告（2026-12-24/25）',
      level='官方发布·媒体节选', cause='因病医治无效',
      wiki='https://www.news.cn/politics/20261225/ab75e68d1a5c4967a6534b8571b639db/c.html',
      bio='王乐义（1941 年 11 月—2026 年 12 月 24 日），山东省潍坊市寿光市孙家集街道三元朱村原党支部书记，全国劳动模范、全国优秀共产党员、新中国「最美奋斗者」「100 位新中国成立以来感动中国人物」，中国共产党第十五次至第十九次全国代表大会代表，被誉为「冬暖式蔬菜大棚之父」「中国菜王」。\n\n2026 年 12 月 24 日，王乐义同志治丧小组发布讣告：王乐义同志因病医治无效，于 2026 年 12 月 24 日 11 时 29 分在潍坊逝世，享年 86 岁。定于 12 月 26 日上午 10 时在潍坊市第二殡仪馆（寿光市稻田镇）送别。\n\n1978 年 9 月，三元朱村 15 名党员一致推举 37 岁的王乐义担任村党支部书记。同年春天他被诊断出直肠癌，接受肛门改道手术后腰上挂着粪袋，却立下「活一天就为老少爷们干点实事」的誓言。1989 年，他带领 17 名党员干部反复优化墙体、棚体结构与覆膜技术，成功研发不靠燃煤、依靠太阳能增温的冬暖式蔬菜大棚，引发蔬菜生产领域的「绿色革命」，结束了北方冬季吃不上新鲜蔬菜的历史。此后他拖着病体赴全国 11 个省区市无偿传授技术，行程几十万公里、举办 600 多期培训班，推动寿光成长为全国闻名的「蔬菜之乡」。',
      facts=['身份：全国劳动模范、「最美奋斗者」', '称号：冬暖式蔬菜大棚之父', '职务：山东寿光三元朱村原党支部书记', '享年：86 岁']),

    P('20261224-guo-qihong', '2026-12-24', '郭启宏', 'Guo Qihong', '中国', 86,
      ['文艺'], '北京人民艺术剧院一级编剧',
      'Chinese playwright, first-class screenwriter of Beijing People\'s Art Theatre',
      '1940 年生，广东潮州人。代表作有昆曲《南唐遗事》《司马相如》、京昆合演《桃花扇》、京剧《司马迁》《情痴》等，并为北京人艺创作话剧《李白》《天之骄子》《男人的自白》。北京人民艺术剧院 12 月 24 日发布讣告，因病在北京逝世。',
      'Born in 1940 in Chaozhou, Guangdong, he wrote Kunqu operas such as Southern Tang Legacy and Sima Xiangru, the Peking-Kunqu Peach Blossom Fan, and Beijing People\'s Art Theatre plays including Li Bai. The theatre announced his death on December 24.',
      source='北京人民艺术剧院讣告／新华社（2026-12-24）',
      level='官方发布·媒体节选', cause='因病',
      wiki='https://m.gmw.cn/2026-12/25/content_1304598123.htm',
      bio='郭启宏（1940—2026 年 12 月 24 日），广东潮州人，一级编剧，北京人民艺术剧院剧作家。\n\n2026 年 12 月 24 日，北京人民艺术剧院发布讣告：一级编剧郭启宏因病于 2026 年 12 月 24 日在北京逝世，享年 86 岁。\n\n其戏曲与话剧代表作包括昆曲《南唐遗事》《司马相如》、京昆合演《桃花扇》、京剧《司马迁》《情痴》等；曾为北京人艺创作话剧《李白》《天之骄子》《男人的自白》等作品。',
      facts=['职业：一级编剧', '任职：北京人民艺术剧院', '代表作：《李白》《南唐遗事》《桃花扇》《司马迁》', '享年：86 岁']),

    P('20261224-yin-zhiqiang', '2026-12-24', '殷志强', 'Yin Zhiqiang', '中国', 91,
      ['科技', '教育'], '我国太阳能热利用领域开拓者、清华大学电子工程系退休教授',
      'Chinese pioneer of solar thermal utilization and retired professor at Tsinghua University',
      '长期任教于清华大学电子工程系，是我国太阳能热利用领域的开拓者之一，参与推动太阳能真空集热管等技术的研发与产业化。2026 年 12 月 24 日因病医治无效在北京逝世。',
      'A retired professor in the Department of Electronic Engineering at Tsinghua University, he was a pioneer of solar thermal utilization in China, contributing to the research and industrialization of evacuated solar collector tubes. He died of illness in Beijing on December 24.',
      source='澎湃新闻（2026-12-25，经相关方面核实）',
      level='媒体报道·多方核实', cause='因病医治无效',
      wiki='https://www.thepaper.cn/newsDetail_forward_34784191'),

    P('20261224-zhou-liansheng', '2026-12-24', '周连生', 'Zhou Liansheng', '中国', 80,
      ['文艺'], '中国评剧院演员、评剧小生',
      'Chinese Pingju opera actor specializing in young male roles',
      '自幼学艺，先后师从杜文彬、杨振邦、李和曾，代表剧目有《刘伶醉酒》《密建游宫》《血书情》。2026 年 12 月 24 日因病医治无效在北京离世。',
      'A Pingju opera actor with the China Pingju Theatre, he trained under Du Wenbin, Yang Zhenbang and Li Hezeng, and was known for Liu Ling Drunk with Wine, Mi Jian You Gong and Xue Shu Qing. He died of illness in Beijing on December 24.',
      source='北京时间（2026-12-24）',
      level='媒体报道·多方核实', cause='因病医治无效',
      wiki='https://baike.baidu.com/item/%E5%91%A8%E8%BF%9E%E7%94%9F/70244168'),

    # ==================== 12-24 国际 ====================
    P('20261224-abdur-rab', '2026-12-24', 'A·S·M·阿卜杜尔·拉布', 'A. S. M. Abdur Rab', '孟加拉国', 81,
      ['军政'], '孟加拉国前国会议员、航运部长与渔业部长',
      'Bangladeshi politician, former MP and cabinet minister',
      '1996—2001 年任国会议员，1996—1998 年任航运部长，1998—2001 年任渔业部长，早年活跃于东巴基斯坦学生政治。',
      'Served as a member of parliament (1996–2001), Minister of Shipping (1996–1998) and Minister of Fisheries (1998–2001); earlier active in East Pakistani student politics.',
      source='英文维基百科 Deaths in 2026／Dead-People.com（2026-12-24）', wiki=WIKI),

    P('20261224-dj-sammy-b', '2026-12-24', 'DJ萨米·B', 'DJ Sammy B', '美国', 59,
      ['文艺'], '美国说唱歌手，Jungle Brothers 成员',
      'American rapper, member of the Jungle Brothers',
      '作为纽约嘻哈团体 Jungle Brothers 成员活跃于 1980 年代末以来的另类嘻哈与浩室舞曲场景；死讯于 12 月 24 日公布。',
      'A member of the pioneering hip-hop group Jungle Brothers, associated with alternative hip hop and house music since the late 1980s; his death was announced on December 24.',
      source='英文维基百科 Deaths in 2026（2026-12-24 公布死讯）', wiki=WIKI),

    P('20261224-borivoje-djordjevic', '2026-12-24', '博利沃耶·卓尔杰维奇', 'Borivoje Đorđević', '塞尔维亚', 78,
      ['体育'], '塞尔维亚足球运动员，游击队与南斯拉夫国家队名宿',
      'Serbian footballer, Partizan and Yugoslavia national team midfielder',
      '司职中场，在贝尔格莱德游击队效力十年，出场 322 次打入 50 球，以传球与组织能力著称，后效力特里尔Eintracht，并代表南斯拉夫国家队出战。',
      'A midfielder who spent ten seasons with FK Partizan (322 appearances, 50 goals) and also played for Eintracht Trier and the Yugoslavia national team, noted for his passing and playmaking.',
      source='英文维基百科／中文维基百科／Dead-People.com（2026-12-24）', wiki=WIKI),

    P('20261224-anis-lounifi', '2026-12-24', '阿尼斯·鲁菲尼', 'Anis Lounifi', '突尼斯', 48,
      ['体育'], '突尼斯奥运柔道运动员',
      'Tunisian Olympic judoka',
      '出生于突尼斯市，曾代表突尼斯参加 2000 年悉尼奥运会（66 公斤级）与 2004 年雅典奥运会（60 公斤级）。',
      'Born in Tunis, he represented Tunisia at the 2000 Sydney Olympics (66 kg) and the 2004 Athens Olympics (60 kg).',
      source='英文维基百科／中文维基百科／Dead-People.com（2026-12-24）', wiki=WIKI),

    P('20261224-david-manzur', '2026-12-24', '大卫·曼苏尔', 'David Manzur', '哥伦比亚', 97,
      ['文艺'], '哥伦比亚画家',
      'Colombian painter',
      '原名 David de la Trinidad Manzur Londoño，出生于哥伦比亚卡尔达斯省内伊拉，父亲为黎巴嫩商人，是哥伦比亚现代绘画的重要代表人物。',
      'Born David de la Trinidad Manzur Londoño in Neira, Caldas, to a Lebanese merchant father, he became one of Colombia\'s foremost modern painters.',
      source='英文维基百科／Dead-People.com（2026-12-24）', wiki=WIKI),

    P('20261224-mohan-parasaran', '2026-12-24', '莫汉·帕拉萨兰', 'Mohan Parasaran', '印度', 66,
      ['军政', '社科'], '印度前总检察长、资深律师',
      'Indian lawyer, former Solicitor General of India',
      '2004—2013 年任印度附加总检察长，2013—2014 年任印度总检察长，长期为印度最高法院资深律师，因心脏骤停逝世。',
      'A senior advocate of the Supreme Court of India, he served as Additional Solicitor General (2004–2013) and Solicitor General (2013–2014). He died of cardiac arrest.',
      source='英文维基百科／Dead-People.com（2026-12-24）', cause='心脏骤停', wiki=WIKI),

    P('20261224-norbert-putnam', '2026-12-24', '诺伯特·普特南', 'Norbert Putnam', '美国', 84,
      ['文艺'], '美国录音室贝斯手、纳什维尔 Quad Studios 联合创始人',
      'American session bassist and co-founder of Quad Studios Nashville',
      '长期活跃于纳什维尔录音棚，担任session贝斯手并参与众多乡村与流行唱片录制，也是 Quad Studios Nashville 的联合创始人；死讯于 12 月 24 日公布。',
      'A prolific Nashville session bassist and co-founder of Quad Studios Nashville, involved in countless country and pop recordings; his death was announced on December 24.',
      source='英文维基百科 Deaths in 2026（2026-12-24 公布死讯）', wiki=WIKI),

    P('20261224-erik-soler', '2026-12-24', '埃里克·索勒', 'Erik Solér', '挪威', 66,
      ['体育'], '挪威足球运动员、经纪人及体育高管',
      'Norwegian footballer, agent and sports executive',
      '早年效力利勒斯特罗姆、汉堡等俱乐部并代表挪威国家队，后转入球员经纪与俱乐部管理，因肌萎缩侧索硬化症（ALS）并发症去世。',
      'Played for Lillestrøm SK, Hamburger SV and Norway before working as a player agent and football executive. He died from complications of amyotrophic lateral sclerosis (ALS).',
      source='英文维基百科／Dead-People.com（2026-12-24）', cause='肌萎缩侧索硬化症并发症', wiki=WIKI),

    P('20261224-paris-viswanathan', '2026-12-24', '巴黎·维斯瓦纳坦', 'Paris Viswanathan', '印度', 86,
      ['文艺'], '印度画家、雕塑家与电影人',
      'Indian painter, sculptor and filmmaker',
      '原名 Velu Viswanathan，出生于喀拉拉邦科拉姆专区 Kadavoor，以「巴黎·维斯瓦纳坦」之名广为人知，跨足绘画、雕塑与电影创作。',
      'Born Velu Viswanathan in Kadavoor, Kollam district, Kerala, he was widely known as "Paris Viswanathan" for his work across painting, sculpture and filmmaking.',
      source='英文维基百科／Dead-People.com（2026-12-24）', wiki=WIKI),

    P('20261224-yefim-chulak', '2026-12-24', '耶菲姆·楚拉克', 'Yefim Chulak', '苏联／以色列', 78,
      ['体育'], '苏联、以色列排球运动员',
      'Soviet and Israeli volleyball player',
      '前苏联排球名将，后移居以色列，死讯于 2026 年 12 月 24 日发布。',
      'A prominent volleyball player in the Soviet Union who later lived in Israel; his death was announced on December 24, 2026.',
      source='中文维基百科·2026年12月逝世人物列表（死讯发布日期）', wiki='https://zh.wikipedia.org/wiki/2026%E5%B9%B412%E6%9C%88%E9%80%9D%E4%B8%96%E4%BA%BA%E7%89%A9%E5%88%97%E8%A1%A8'),

    # ==================== 12-23 补全 ====================
    P('20261223-horacio-beamonte', '2026-12-23', '奥拉西奥·贝亚蒙特', 'Horacio Beamonte', '墨西哥', 49,
      ['影视', '文艺'], '墨西哥演员、歌手与词曲作者',
      'Mexican actor, singer and songwriter',
      '参演逾 40 部电视剧、20 部电视系列剧及多个选集节目，因急性淋巴细胞白血病去世。',
      'Appeared in more than 40 telenovelas and 20 television series; he died of acute lymphoblastic leukaemia.',
      source='英文维基百科／Dead-People.com（2026-12-23）', cause='急性淋巴细胞白血病', wiki=WIKI),

    P('20261223-ron-blackledge', '2026-12-23', '罗恩·布莱克利奇', 'Ron Blackledge', '美国', 88,
      ['体育'], '美国橄榄球教练、前球员',
      'American football coach and former player',
      '1978—1980 年任肯特州立大学金闪队主教练，并曾在匹兹堡钢人队、印第安纳波利斯小马队担任教练。',
      'Head coach of the Kent State Golden Flashes (1978–1980), with coaching stints for the Pittsburgh Steelers and Indianapolis Colts.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-alfredo-buenaventura', '2026-12-23', '阿尔弗雷多·布埃纳文图拉', 'Alfredo Buenaventura', '菲律宾', 98,
      ['文艺'], '菲律宾作曲家、指挥家与教育家',
      'Filipino composer, conductor and educator',
      '创作超过 1000 部作品，涵盖歌剧、合唱与管弦乐，是菲律宾现代音乐教育的重要推动者。',
      'Authored over 1,000 works including operas, choral and orchestral pieces, and was a major figure in Philippine music education.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-jean-pierre-ducos', '2026-12-23', '让-皮埃尔·迪科', 'Jean-Pierre Ducos', '法国', 92,
      ['影视'], '法国电影与舞台演员',
      'French film and stage actor',
      '曾出演《绿屋》《爱情奔跑》《哨兵》等影片，长期活跃于法国电影与戏剧舞台。',
      'Appeared in The Green Room, Love on the Run and The Sentinel, with a long career in French cinema and theatre.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-allan-erdman', '2026-12-23', '阿兰·埃尔德曼', 'Allan Erdman', '俄罗斯', 93,
      ['体育'], '苏联射击运动员、1956年奥运会银牌得主',
      'Russian sport shooter and 1956 Olympic silver medalist',
      '原名 Allan Richardovich Erdman，出生于大卢基，1956 年墨尔本奥运会获 300 米步枪三姿银牌，后从事射击教练工作；死讯于 12 月 23 日公布。',
      'Born in Velikiye Luki, he won silver in the men\'s 300 m rifle three positions at the 1956 Melbourne Olympics and later coached shooting; his death was announced on December 23.',
      source='英文维基百科／中文维基百科（死讯发布日期）', wiki=WIKI),

    P('20261223-hilal-ferdaoussi', '2026-12-23', '希拉勒·费尔道西', 'Hilal Ferdaoussi', '摩洛哥', 27,
      ['体育'], '摩洛哥足球运动员',
      'Moroccan footballer',
      '曾效力梅克内斯马格里布与拉贾卡萨布兰卡，因交通事故去世。',
      'Played for Moghreb Tétouan and Raja CA; he died in a traffic collision.',
      source='英文维基百科／Dead-People.com（2026-12-23）', cause='交通事故', wiki=WIKI),

    P('20261223-johan-heins', '2026-12-23', '约翰·海因斯', 'Johan Heins', '荷兰', 79,
      ['体育'], '荷兰奥运马术运动员',
      'Dutch Olympic equestrian',
      '出生于哈弗尔特，曾代表荷兰参加 1976 年蒙特利尔奥运会团体场地障碍赛。',
      'Born in Havelte, he represented the Netherlands in team jumping at the 1976 Montreal Olympics.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-russell-hoult', '2026-12-23', '拉塞尔·霍尔特', 'Russell Hoult', '英国', 54,
      ['体育'], '英格兰足球运动员、门将',
      'English footballer and goalkeeper',
      '曾效力莱斯特城、西布朗维奇、德比郡与朴茨茅斯等俱乐部，有英超出场经历，因胆管癌去世；死讯于 12 月 23 日公布。',
      'A goalkeeper for Leicester City, West Bromwich Albion, Derby County and Portsmouth with Premier League experience; he died of bile duct cancer, announced on December 23.',
      source='英文维基百科／Dead-People.com（2026-12-23）', cause='胆管癌', wiki=WIKI),

    P('20261223-ingvald-huseklepp', '2026-12-23', '英瓦尔·胡塞克莱普', 'Ingvald Huseklepp', '挪威', 77,
      ['体育'], '挪威足球运动员',
      'Norwegian footballer',
      '出生于卑尔根，曾连续四个赛季效力SK布兰恩。',
      'Born in Bergen, he spent four seasons with SK Brann.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-andrzej-iskrzycki', '2026-12-23', '安杰伊·伊什克里茨基', 'Andrzej Iskrzycki', '波兰', 75,
      ['体育'], '波兰奥运冰球运动员',
      'Polish Olympic ice hockey player',
      '曾代表波兰参加 1976 年因斯布鲁克冬季奥运会冰球比赛。',
      'Represented Poland in ice hockey at the 1976 Winter Olympics in Innsbruck.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-giuseppe-piromalli', '2026-12-23', '朱塞佩·皮罗马利', 'Giuseppe Piromalli', '意大利', 81,
      ['其他'], '意大利「恩德朗盖塔」黑帮头目',
      'Italian mobster of the \'Ndrangheta',
      '绰号「Facciazza」（丑脸），出生于卡拉布里亚焦亚陶罗，后来领导皮罗马利家族；死讯于 12 月 23 日公布。',
      'Nicknamed "Facciazza", he was born in Gioia Tauro, Calabria, and led the Piromalli clan of the \'Ndrangheta; his death was announced on December 23.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-sami-pitkamo', '2026-12-23', '萨米·皮特凯莫', 'Sami Pitkämö', '芬兰', 53,
      ['文艺'], '芬兰歌手',
      'Finnish singer',
      '芬兰流行歌手，长期活跃于本国音乐舞台。',
      'A Finnish pop singer active on the domestic music scene.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-viktor-solianov', '2026-12-23', '维克托·索利亚诺夫', 'Viktor Solianov', '乌克兰', 29,
      ['体育'], '乌克兰田径运动员',
      'Ukrainian track and field athlete',
      '主攻短跑跨栏，曾获乌克兰全国冠军并代表基辅参加全国赛事。',
      'A sprinter and hurdler who won a Ukrainian national title and competed for Kyiv at national championships.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-julio-cesar-vidal-ortiz', '2026-12-23', '胡利奥·塞萨尔·比达尔·奥尔蒂斯', 'Julio César Vidal Ortiz', '哥伦比亚', 82,
      ['宗教'], '哥伦比亚罗马天主教主教',
      'Colombian Roman Catholic prelate and bishop',
      '1993—2001 年任蒙特利瓦诺教区主教，2001—2011 年任蒙特里亚教区主教，2011—2015 年任库库塔教区主教。',
      'Bishop of Montelíbano (1993–2001), Montería (2001–2011) and Cúcuta (2011–2015) in Colombia.',
      source='英文维基百科／Dead-People.com（2026-12-23）', wiki=WIKI),

    P('20261223-alan-jenkins', '2026-12-23', '艾伦·詹金斯', 'Alan Jenkins', '英国', 70,
      ['文艺'], '英格兰诗人、文学编辑',
      'English poet and literary editor',
      '1955 年生于泰晤士河畔金斯顿，就读于萨塞克斯大学，1980 年加入《泰晤士报文学增刊》，后长期任诗歌编辑与评论家。',
      'Born in 1955 in Kingston upon Thames and educated at the University of Sussex, he joined The Times Literary Supplement in 1980 and became a noted poetry editor and critic.',
      source='Dead-People.com（2026-12-23）', wiki=DP),

    P('20261223-michael-holroyd', '2026-12-23', '迈克尔·霍洛伊德', 'Michael Holroyd', '英国', 91,
      ['文艺'], '英格兰传记作家',
      'English biographer',
      '原名 Michael de Courcy Fraser Holroyd，后受封爵士，以萧伯纳、弗吉尼亚·伍尔夫等文学家的权威传记闻名。',
      'Sir Michael de Courcy Fraser Holroyd was celebrated for authoritative biographies of George Bernard Shaw, Virginia Woolf and other literary figures.',
      source='Dead-People.com（2026-12-23）', wiki=DP),

    P('20261223-yang-tongmin', '2026-12-23', '杨通民', 'Yang Tongmin', '中国', 87,
      ['影视'], '中国导演',
      'Chinese film and television director',
      '中国导演，逝世消息见中文维基百科「2026年12月逝世人物列表」23 日条目。',
      'A Chinese director listed among the December 23, 2026 deaths in the Chinese Wikipedia.',
      source='中文维基百科·2026年12月逝世人物列表（2026-12-23）',
      wiki='https://zh.wikipedia.org/wiki/2026%E5%B9%B412%E6%9C%88%E9%80%9D%E4%B8%96%E4%BA%BA%E7%89%A9%E5%88%97%E8%A1%A8'),

    P('20261223-lu-zhiyi', '2026-12-23', '吕志翼', 'Lü Zhiyi', '中国', 63,
      ['学术', '教育'], '中国台湾辅仁大学生命科学系副教授',
      'Associate professor in the Department of Life Sciences at Fu Jen Catholic University',
      '任教于中国台湾辅仁大学生命科学系，逝世消息见中文维基百科「2026年12月逝世人物列表」23 日条目。',
      'An associate professor in the Department of Life Sciences at Fu Jen Catholic University in Taiwan, China.',
      source='中文维基百科·2026年12月逝世人物列表（2026-12-23）',
      wiki='https://zh.wikipedia.org/wiki/2026%E5%B9%B412%E6%9C%88%E9%80%9D%E4%B8%96%E4%BA%BA%E7%89%A9%E5%88%97%E8%A1%A8'),

    # ==================== 12-22 遗漏补全 ====================
    P('20261222-domingo-amaizon', '2026-12-22', '多明戈·阿迈松', 'Domingo Amaizón', '阿根廷', 90,
      ['体育'], '阿根廷奥运中距离跑运动员',
      'Argentine Olympic middle-distance runner',
      '曾代表阿根廷参加 1968 年墨西哥城奥运会中距离跑比赛。',
      'Represented Argentina in middle-distance running at the 1968 Mexico City Olympics.',
      source='英文维基百科 Deaths in 2026（2026-12-22）', wiki=WIKI),

    P('20261222-james-j-barry-jr', '2026-12-22', '詹姆斯·J·巴里二世', 'James J. Barry Jr.', '美国', 80,
      ['军政'], '美国新泽西州众议员',
      'American politician, member of the New Jersey General Assembly',
      '1976—1982 年任新泽西州众议院议员。',
      'Served in the New Jersey General Assembly from 1976 to 1982.',
      source='英文维基百科 Deaths in 2026（2026-12-22）', wiki=WIKI),

    P('20261222-robert-bell', '2026-12-22', '罗伯特·贝尔', 'Robert Bell', '英国', 74,
      ['文艺'], '苏格兰音乐人、The Blue Nile 成员与词曲作者',
      'Scottish musician of The Blue Nile and songwriter',
      '苏格兰乐队 The Blue Nile 成员，共同创作《Tinseltown in the Rain》等作品；死讯于 12 月 22 日公布。',
      'Member of the Scottish band The Blue Nile and co-writer of "Tinseltown in the Rain"; his death was announced on December 22.',
      source='英文维基百科 Deaths in 2026（2026-12-22 公布死讯）', wiki=WIKI),

    P('20261222-keith-bostic', '2026-12-22', '基思·博斯蒂克', 'Keith Bostic', '美国', 65,
      ['体育'], '美式橄榄球运动员',
      'American football player',
      '曾效力休斯顿油人队、克利夫兰布朗队及密歇根大学狼獾队，因肌萎缩侧索硬化症（ALS）并发症去世。',
      'Played for the Houston Oilers, Cleveland Browns and Michigan Wolverines; died from complications of ALS.',
      source='英文维基百科 Deaths in 2026（2026-12-22）', cause='肌萎缩侧索硬化症并发症', wiki=WIKI),

    P('20261222-anthony-satone-stevens', '2026-12-22', '安东尼·「萨通」·史蒂文斯', 'Anthony "Satone" Stevens', '美国', 50,
      ['文艺'], '美国歌手，Downthesun 成员',
      'American singer, member of Downthesun',
      '美国金属核乐队 Downthesun 主唱。',
      'Singer for the American metalcore band Downthesun.',
      source='英文维基百科 Deaths in 2026（2026-12-22）', wiki=WIKI),

    P('20261222-zhao-kunyu', '2026-12-22', '赵坤郁', 'Zhao Kunyu', '中国', 67,
      ['医药', '军政'], '中国台湾家医科医师、前卫生署国民健康局副局长',
      'Taiwan, China family physician and former deputy director of the National Health Administration',
      '家医科医师，曾任中国台湾地区卫生署国民健康局副局长（现卫福部国民健康署）；死讯于 12 月 22 日发布。',
      'A family physician who served as deputy director of the National Health Administration; his death was announced on December 22.',
      source='中文维基百科·2026年12月逝世人物列表（死讯发布日期）',
      wiki='https://zh.wikipedia.org/wiki/2026%E5%B9%B412%E6%9C%88%E9%80%9D%E4%B8%96%E4%BA%BA%E7%89%A9%E5%88%97%E8%A1%A8'),
]


def make_rec(p):
    base = dict(obit=True, portrait=None, region=p.get('country'), verified=True,
                causeCategory=p.get('causeCategory', ''), fields=p.get('fields'),
                identity=p.get('identity'), identityCN=p.get('identityCN'),
                identityEn=p.get('identityEn'), summary=p.get('summary'),
                summaryCN=p.get('summaryCN'), bio=p.get('bio'), bioEn=p.get('bioEn'),
                facts=p.get('facts'), factsEn=p.get('factsEn'), source=p.get('source'),
                causeOfDeath=p.get('causeOfDeath', ''), wikipedia=p.get('wikipedia', ''))
    base.update({k: v for k, v in p.items() if k != 'level'})
    return base


def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    files = ['archive-data/2026.js', 'data/deaths.js', 'data/obits.js', 'archive-data/archive-index.js']
    for f in files:
        shutil.copy2(BASE / f, Path(str(BASE / f) + '.before-1225-' + ts))

    records = [make_rec(p) for p in PEOPLE]
    print('构建', len(records), '条', flush=True)

    # 1. archive-data/2026.js
    at = (BASE / 'archive-data/2026.js').read_text(encoding='utf-8')
    arr = json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', at, re.S).group(1))
    ex = {r['id'] for r in arr}
    add = [r for r in records if r['id'] not in ex]
    assert len(add) == len(records), f'存在重复 id: {len(add)} vs {len(records)}'
    arr = add + arr
    arr.sort(key=lambda r: str(r.get('date') or ''), reverse=True)
    (BASE / 'archive-data/2026.js').write_text(
        '// 2026 年逝世人物（12-25 近期补录；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print('archive', len(arr), '+', len(add), flush=True)

    # 2. data/deaths.js
    dt = (BASE / 'data/deaths.js').read_text(encoding='utf-8')
    dd = json.loads(re.search(r'window\.DEATHS_DATA\s*=\s*(\{.*\})\s*;?\s*$', dt, re.S).group(1))
    cols = dd['cols']; ci = {c: i for i, c in enumerate(cols)}
    home = [[r['id'], r['date'], r['name'], r['nameOrig'], r['country'], r['age'], r['fields'],
             r['identity'], r['summaryCN'], r['bio'], r['facts'], True, None, r['source'], r['region'], True,
             r['causeOfDeath'], r['causeCategory'], r['wikipedia'], r['identityEn'], r['summary'], r['bioEn'], r['factsEn']]
            for r in add]
    exh = {row[0] for row in dd['rows']}
    home = [h for h in home if h[0] not in exh]
    dd['rows'] = home + dd['rows']
    dd['rows'].sort(key=lambda r: str(r[ci['date']] or ''), reverse=True)

    ot = (BASE / 'data/obits.js').read_text(encoding='utf-8')
    od = json.loads(re.search(r'window\.OBITS_DATA\s*=\s*(\{.*\})\s*;?\s*$', ot, re.S).group(1))
    for p, r in zip(PEOPLE, records):
        if r['id'] in od:
            continue
        cn = r['bio'].strip()
        en = (r['bioEn'] or r['summary']).strip()
        od[r['id']] = {'level': p['level'], 'source': r['source'], 'textCN': cn, 'textEn': en, 'text': cn}
    (BASE / 'data/obits.js').write_text('window.OBITS_DATA = ' + json.dumps(od, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print('obits', len(od), '+', len(records), flush=True)

    with_text = {k for k, v in od.items() if (v.get('textCN') or v.get('textEn'))}
    fixed = 0
    oi = ci['obit']
    for row in dd['rows']:
        if row[0] in with_text and row[oi] is not True:
            row[oi] = True
            fixed += 1
    (BASE / 'data/deaths.js').write_text('window.DEATHS_DATA = ' + json.dumps(dd, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print('deaths', len(dd['rows']), '+', len(home), '| 修复 obit 标记', fixed, flush=True)

    # 3. archive-data/archive-index.js
    itxt = (BASE / 'archive-data/archive-index.js').read_text(encoding='utf-8')
    idx = json.loads(re.search(r'window\.ARCHIVE_INDEX\s*=\s*(\{.*\})\s*;?\s*$', itxt, re.S).group(1))
    y = next(y for y in idx['years'] if str(y['year']) == '2026')
    idx['total'] += len(add); y['count'] += len(add)
    for r in add:
        for fld in r['fields']:
            y['fields'][fld] = y['fields'].get(fld, 0) + 1
        c = r['country']
        if c:
            y['topCountries'][c] = y['topCountries'].get(c, 0) + 1
    y['dateMax'] = max(y['dateMax'], max(r['date'] for r in add))
    (BASE / 'archive-data/archive-index.js').write_text('window.ARCHIVE_INDEX = ' + json.dumps(idx, ensure_ascii=False, separators=(',', ':')) + ';\n', encoding='utf-8')
    print('index', y['count'], idx['total'], y['dateMax'], flush=True)

    import split_deaths
    split_deaths.main()


if __name__ == '__main__':
    main()
