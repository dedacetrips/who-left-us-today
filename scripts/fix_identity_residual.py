#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
清理 2000-2026 年度数据中「中国相关但 identity 仍为英文」的残留记录。
- 复用 translate_identity.py 的短语词典
- 针对台港澳/海外华裔/2026 新增长句补充词条与精确覆盖
- 只替换 identity 仍含英文且判定为中国相关的记录，不臆造、不动其他字段

运行：
    python3.11 scripts/fix_identity_residual.py --dry-run   # 试运行
    python3.11 scripts/fix_identity_residual.py            # 写回
"""
import json, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')

# 复用已有短语词典
sys.path.insert(0, os.path.join(BASE, 'scripts'))
import translate_identity as ti

# 补充短语词典（英文小写 -> 中文），长词优先由 translate 自动处理
MORE = {
    # 地域/国族
    'american-born chinese': '美国华裔',
    'american-born taiwanese': '美国台湾裔',
    'chinese-born american': '美国华裔',
    'chinese-born french-american': '法国美国华裔',
    'chinese-born french': '法国华裔',
    'chinese-born british': '英国华裔',
    'chinese-born canadian': '加拿大华裔',
    'chinese-born japanese': '日本华裔',
    'chinese-born indonesian': '印尼华裔',
    'chinese-born new zealand': '新西兰华裔',
    'chinese-born israeli': '以色列华裔',
    'chinese-born singaporean': '新加坡华裔',
    'chinese-malaysian-indonesian': '中国马来西亚印尼裔',
    'chinese-indonesian': '印尼华裔',
    'chinese-malaysian': '马来西亚华裔',
    'chinese-canadian': '加拿大华裔',
    'chinese-american': '美国华裔',
    'chinese-british': '英国华裔',
    'taiwanese-american': '中国台湾美国裔',
    'taiwanese-born japanese': '中国台湾日本裔',
    'british-born malaysian-taiwanese': '英国马来西亚中国台湾裔',
    'american-born chinese hong kong': '美国中国香港裔',
    'hong kong': '中国香港',
    'taiwanese': '中国台湾',
    'chinese': '中国',
    # 职业/身份
    'politician': '政治人物', 'politician and judge': '政治人物·法官',
    'writer': '作家', 'writer and radio personality': '作家·广播主持人',
    'poet': '诗人', 'poet and writer': '诗人·作家',
    'singer': '歌手', 'singer and actor': '歌手·演员',
    'actor': '演员', 'actress': '女演员',
    'composer': '作曲家', 'composer and folk songwriter': '作曲家·民谣创作人',
    'diplomat': '外交官', 'architect': '建筑师',
    'physician and toxicologist': '内科医生·毒理学家',
    'physician': '内科医生', 'neurosurgeon': '神经外科医生',
    'business executive': '企业高管', 'entrepreneur': '企业家',
    'businessperson': '商人', 'businessman': '商人',
    'financier': '金融家', 'banker': '银行家',
    'industrialist': '实业家', 'billionaire politician': '亿万富翁政治人物',
    'aeronautical engineer': '航空工程师', ' electrical engineer': '电气工程师',
    'applied mathematician and professor': '应用数学家·教授',
    'mathematician': '数学家', 'theoretical physicist': '理论物理学家',
    'physicist': '物理学家', 'astrophysicist': '天体物理学家',
    'computer scientist': '计算机科学家', 'bioengineer': '生物工程师',
    'virologist': '病毒学家', 'geographer': '地理学家', 'geologist': '地质学家',
    'sinologist': '汉学家', 'historian': '历史学家', 'historian and writer': '历史学家·作家',
    'art historian': '艺术史学家', 'literary scholar': '文学学者',
    'sociologist': '社会学家', 'economist': '经济学家', 'economist and politician': '经济学家·政治人物',
    'academic': '学者', 'academic administrator': '学术管理者',
    'professor': '教授', 'jurist': '法学家',
    'painter': '画家', 'artist': '艺术家', 'sculptor': '雕塑家',
    'illustrator': '插画家', 'curator': '策展人',
    'viol player': '维奥尔琴演奏家', 'cellist and composer': '大提琴家·作曲家',
    'classical pianist and composer': '古典钢琴家·作曲家', 'pianist': '钢琴家',
    'dancer and choreographer': '舞蹈家·编舞', 'dancer': '舞蹈家',
    'television presenter': '电视主持人', 'radio presenter': '电台主持人',
    'radio director': '电台导播', 'media owner': '媒体业主',
    'media figure': '媒体人物', 'journalist': '记者',
    'film production illustrator': '电影美术设计师', 'manhua artist': '漫画家',
    'screenwriter': '编剧', 'cinematographer and film director': '摄影师·电影导演',
    'film director': '电影导演', 'director': '导演', 'filmmaker': '电影人',
    'table tennis player': '乒乓球运动员', 'badminton player and coach': '羽毛球运动员·教练',
    'baseball player': '棒球运动员', 'footballer': '足球运动员', 'Olympic volleyball player': '奥运排球运动员',
    'martial artist and actor': '武术家·演员', 'actor and producer': '演员·制片人',
    'go player': '围棋棋手', 'bridge player and author': '桥牌手·作家',
    'chess player': '棋手', 'rugby league and rugby union player': '橄榄球运动员',
    'naval officer': '海军军官', 'vice admiral': '海军中将', 'general': '将军',
    'military officer': '军官', 'soldier': '军人',
    'civil servant': '公务员', 'civil servant and architect': '公务员·建筑师',
    'activist': '社会活动人士', 'political activist': '政治活动人士',
    'religious leader': '宗教领袖', 'Jesuit priest': '耶稣会神父',
    'rabbi': '拉比', 'bishop': '主教',
    'chef': '厨师', 'chef and restaurateur': '厨师·餐饮家',
    'restaurateur': '餐饮家', 'restaurateur and author': '餐饮家·作家',
    'philanthropist': '慈善家', 'businessman and philanthropist': '商人·慈善家',
    'environmentalist': '环保人士', ' feminist': '女权活动家',
    'master carpenter': '木匠大师', 'umbrella maker': '制伞匠人',
    'astrologer': '占星师', 'fashion designer': '时装设计师',
    'aerial photographer and director': '航拍摄影师·导演',
    'civil engineer': '土木工程师', 'aerodynamicist': '空气动力学家',
    'electro-optics professor': '光电子学教授', 'forensic scientist and biochemist': '法医科学家·生物化学家',
    'molecular biologist and neuroscientist': '分子生物学家·神经科学家',
    'biologist': '生物学家', 'planetary scientist': '行星科学家',
    'linguist': '语言学家', 'writer and translator': '作家·翻译家',
    'translator': '翻译家', 'author': '作家', 'novelist': '小说家',
    'author and translator': '作家·翻译家', 'author and academic': '作家·学者',
    'author and writer': '作家', 'author, playwright': '作家·剧作家',
    'playwright': '剧作家', 'poet and translator': '诗人·翻译家',
    'folklorist': '民俗学家', 'educator': '教育家',
    'teacher': '教师', 'school principal': '校长',
    'professor emeritus': '荣誉教授', 'professor of planetary science': '行星科学教授',
    'engineer': '工程师', 'inventor': '发明家',
    'photographer': '摄影师', 'journalist and author': '记者·作家',
    'architect and curator': '建筑师·策展人',
    'speaker': '演讲者', 'missionary': '传教士',
    'activist investor': '维权投资者', 'racing car driver and motorcycle racer': '赛车手·摩托车手',
    'newspaper proprietor, businessman, publisher and sports commentator': '报业业主·商人·出版人·体育评论员',
    'table tennis player': '乒乓球运动员', 'singer-songwriter': '创作歌手',
    'sinologist and historian': '汉学家·历史学家', 'historian and sinologist': '历史学家·汉学家',
    'diplomatic historian and author': '外交史学家·作家',
    'historian and biographer': '历史学家·传记作家',
    'philosopher': '哲学家', 'Buddhist monk': '僧人', 'Roman Catholic priest': '天主教神父',
    'Anglican bishop': '圣公会主教', 'tulku': '活佛',
    'engineer and businessman': '工程师·商人',
    'abstract expressionist painter': '抽象表现主义画家',
    'advocate': '倡导者', 'community leader': '社区领袖',
}

ti.PHRASES.update(MORE)

# 精确覆盖：clean 之后按原文整句匹配（长句/特殊表述）
OVERRIDE = {
    'Chinese English grammar academic': '中国英语语法学者',
    'Taiwanese Golden Bell-award winning television actor and theatre director': '中国台湾金钟奖得主·电视演员·剧场导演',
    'Taiwanese actor. lung cancer': '中国台湾演员',
    'Taiwanese-born American journalist (Breitbart News)': '中国台湾美国裔记者',
    'Chinese-born American businessman and philantropist': '美国华裔商人·慈善家',
    'Chinese-born French Avant-garde artist': '法国华裔先锋艺术家',
    'Indonesian-born Chinese badminton player and coach (1984 and 1986 Uber Cup)': '印尼华裔羽毛球运动员·教练',
    'Australian professor emeritus of Chinese history at Australian National University': '澳大利亚中国史荣誉教授·澳洲国立大学',
    'Yao Eng-chi, Taiwanese politician, member and vice president of the Legislative Yuan.': '姚英吉·中国台湾政治人物·立法院副院长',
    'Chinese-born American architect': '美国华裔建筑师',
    'Taiwanese entrepreneur (Eslite Bookstore)': '中国台湾企业家·诚品书店创办人',
    'Taiwanese entrepreneur (Rebar)': '中国台湾企业家',
    'Taiwanese entrepreneur (Formosa Plastics Group)': '中国台湾企业家·台塑集团',
    'Taiwanese business executive (Taiwan Cement Corporation)': '中国台湾企业高管·台湾水泥',
    'Taiwanese businessperson (Uni-President Enterprises Corporation) (Death reported on this date.)': '中国台湾商人·统一企业',
    'Taiwanese businessman (Evergreen Group)': '中国台湾商人·长荣集团',
    'Taiwanese aeronautical engineer (AIDC F-CK-1 Ching-kuo)': '中国台湾航空工程师·汉翔经国号战机',
    'Taiwanese actor (The New Legend of Shaolin': '中国台湾演员',
    'Taiwanese-born Japanese baseball player (Chunichi Dragons': '中国台湾日本棒球运动员·中日龙队',
    'Taiwanese aboriginal athlete': '中国台湾原住民运动员',
    'Chinese-born American applied mathematician and professor': '美国华裔应用数学家·教授',
    'Chinese-born American naval officer': '美国华裔海军军官',
    'American-born Chinese Hong Kong media owner (Commercial Television and Radio)': '美国中国香港裔媒体业主·商业电视与电台',
    'Chinese-born French avant-garde artist': '法国华裔先锋艺术家',
    'Chinese-born French painter': '法国华裔画家',
    'Chinese-born French artist': '法国华裔艺术家',
    'Chinese-born Japanese actress (Eternity) and singer': '日本华裔女演员·歌手',
    'Chinese-born Japanese go player': '日本华裔围棋棋手',
    'Chinese-born American painter and printmaker': '美国华裔画家·版画家',
    'Chinese-born American conductor and composer': '美国华裔指挥家·作曲家',
    'Chinese-born American classical pianist and composer': '美国华裔古典钢琴家·作曲家',
    'Chinese-born French-American classical pianist and composer': '法国美国华裔古典钢琴家·作曲家',
    'Chinese-born American artist and film production illustrator (Bambi)': '美国华裔艺术家·电影美术设计师·小鹿斑比',
    'Chinese-born American businessman and philanthropist': '美国华裔商人·慈善家',
    'Chinese-born American restauranteur': '美国华裔餐饮家',
    'Chinese-American restaurateur': '美国华裔餐饮家',
    'Chinese-American restaurateur and author': '美国华裔餐饮家·作家',
    'Chinese-American poet': '美国华裔诗人',
    'Chinese-American sinologist': '美国华裔汉学家',
    'Chinese-American diplomat': '美国华裔外交官',
    'Chinese-American art historian': '美国华裔艺术史学家',
    'Chinese-American virologist': '美国华裔病毒学家',
    'Chinese-American geographer': '美国华裔地理学家',
    'Chinese-American geologist': '美国华裔地质学家',
    'Chinese-American astrophysicist (density wave theory)': '美国华裔天体物理学家·密度波理论',
    'Chinese-American dancer and choreographer': '美国华裔舞蹈家·编舞',
    'Chinese-American bridge player and author': '美国华裔桥牌手·作家',
    'Chinese-American inventor': '美国华裔发明家',
    'Chinese-American writer': '美国华裔作家',
    'Chinese-American computer scientist': '美国华裔计算机科学家',
    'Chinese-American physicist': '美国华裔物理学家',
    'Chinese-American actor (Enforcer from Death Row': '美国华裔演员',
    'Chinese-American sinologist and historian': '美国华裔汉学家·历史学家',
    'Chinese-American Hall of Fame theatrical set designer': '美国华裔名人堂舞台美术设计师',
    'Chinese-American bioengineer': '美国华裔生物工程师',
    'Chinese-American electrical engineer': '美国华裔电气工程师',
    'Chinese-American novelist': '美国华裔小说家',
    'Chinese-American author (The Flower Drum Song)': '美国华裔作家·花鼓歌',
    'Chinese-American artist': '美国华裔艺术家',
    'Chinese-American sculptor': '美国华裔雕塑家',
    'Chinese-American viol player': '美国华裔维奥尔琴演奏家',
    'Chinese-American historian and writer': '美国华裔历史学家·作家',
    'Chinese-American author and academic': '美国华裔作家·学者',
    'Chinese-American astronomer': '美国华裔天文学家',
    'Chinese-Canadian historian': '加拿大华裔历史学家',
    'Chinese-born Canadian poet and sinologist': '加拿大华裔诗人·汉学家',
    'Chinese-born New Zealand economist': '新西兰华裔经济学家',
    'Chinese-born New Zealand footballer': '新西兰华裔足球运动员',
    'Chinese-born British pianist': '英国华裔钢琴家',
    'Chinese-born British diplomatic historian and author': '英国华裔外交史学家·作家',
    'Chinese-born Israeli Orthodox rabbi': '以色列华裔正统派拉比',
    'Chinese-born Indonesian banker': '印尼华裔银行家',
    'Chinese-Indonesian entrepreneur': '印尼华裔企业家',
    'Chinese-Indonesian economist and politician': '印尼华裔经济学家·政治人物',
    'Chinese-Indonesian activist': '印尼华裔社会活动人士',
    'Chinese-Malaysian-Indonesian timber businessman and philanthropist': '马来西亚印尼华裔木材商人·慈善家',
    'Chinese-born Singaporean painter': '新加坡华裔画家',
    'Chinese- born American theoretical physicist': '美国华裔理论物理学家',
    'Chinese born American theoretical physicist': '美国华裔理论物理学家',
    'Chinese–born American academic': '美国华裔学者',
    'Chinese–born American artist': '美国华裔艺术家',
    'Chinese and American probabilist': '中美概率学家',
    'American human rights and Taiwan democracy activist': '美国人权和中国台湾民主活动人士',
    'American actor and playwright (Chinese Coffee)': '美国演员·剧作家',
    'American philosopher (Chinese room)': '美国哲学家·中文房间',
    'British-born Malaysian-Taiwanese novelist': '英国马来西亚中国台湾裔小说家',
    'Taiwanese-American sociologist': '中国台湾美国裔社会学家',
    'Taiwanese financier': '中国台湾金融家',
    'Taiwanese historian': '中国台湾历史学家',
    'Taiwanese diplomat': '中国台湾外交官',
    'Taiwanese general and politician': '中国台湾将军·政治人物',
    'Taiwanese astrologer': '中国台湾占星师',
    'Taiwanese chef': '中国台湾厨师',
    'Taiwanese poet': '中国台湾诗人',
    'Taiwanese painter': '中国台湾画家',
    'Taiwanese translator': '中国台湾翻译家',
    'Taiwanese banker': '中国台湾银行家',
    'Taiwanese neurosurgeon': '中国台湾神经外科医生',
    'Taiwanese architect and curator': '中国台湾建筑师·策展人',
    'Taiwanese master carpenter': '中国台湾木匠大师',
    'Taiwanese manhua artist': '中国台湾漫画家',
    'Taiwanese radio presenter': '中国台湾电台主持人',
    'Taiwanese radio director': '中国台湾电台导播',
    'Taiwanese television presenter': '中国台湾电视主持人',
    'Taiwanese military officer': '中国台湾军官',
    'Taiwanese activist': '中国台湾社会活动人士',
    'Taiwanese singer (Comic Boyz) and actor': '中国台湾歌手·演员',
    'Taiwanese Hokkien pop singer': '中国台湾闽南语流行歌手',
    'Taiwanese composer and folk songwriter': '中国台湾作曲家·民谣创作人',
    'Taiwanese politician and judge': '中国台湾政治人物·法官',
    'Taiwanese poet and writer': '中国台湾诗人·作家',
    'Taiwanese writer and radio personality': '中国台湾作家·广播主持人',
    'Taiwanese actor and producer': '中国台湾演员·制片人',
    'Taiwanese actress': '中国台湾女演员',
    'Taiwanese singer': '中国台湾歌手',
    'Taiwanese composer': '中国台湾作曲家',
    'Taiwanese actor': '中国台湾演员',
    'Taiwanese entrepreneur': '中国台湾企业家',
    'Chinese Taiwanese actress': '中国台湾女演员',
    'Taiwanese-American journalist (Breitbart News)': '中国台湾美国裔记者',
    'American-born Taiwanese Jesuit priest': '美国中国台湾裔耶稣会神父',
    'American-born Chinese author and translator': '美国华裔作家·翻译家',
    'Jin Ze, Chinese actor.': '金泽·中国演员',
    'George Wang, Taiwanese actor and producer.': '王乔治·中国台湾演员·制片人',
    'Mou Tun-fei, Filmmaker.': '牟敦弗·电影人',
    'Jun Hong Lu, Founding of Guan Yin Citta Dharma Door.': '卢军宏·心灵法门创始人',
    'Hsing Yun, Father of the modern Humanistic Buddhism movement in Taiwan.': '星云法师·中国台湾人间佛教运动开创者',
    'Chinese American': '美籍华人',
    'Chinese jurist': '中国法学家',
    'Chinese dancer': '中国舞蹈家',
    'Chinese media figure': '中国媒体人物',
    'Chinese professor': '中国教授',
    'Chinese folklorist': '中国民俗学家',
    'Chinese diplomat': '中国外交官',
    'Chinese academian': '中国学者',
    'Chinese aerodynamicist': '中国空气动力学家',
    'Chinese politician': '中国政治人物',
    'Chinese peking opera actor': '中国京剧演员',
    'Chinese scholar': '中国学者',
    'Chinese electro-optics professor': '中国光电子学教授',
    'Chinese vice admiral': '中国海军中将',
    'Chinese photographer': '中国摄影师',
    'Hong Kong martial artist and actor': '中国香港武术家·演员',
    'Hong Kong activist investor': '中国香港维权投资者',
    'Taiwanese religious leader': '中国台湾宗教领袖',
    'Uruguayan actress (Elsa & Fred)': '乌拉圭女演员',
    'Chinese-born American electrical engineer and businessman': '美国华裔电气工程师·商人',
    'Colin Mackerras, Sinologist.': '科林·麦拉斯·汉学家',
    'Amos Rapoport, Polish-American architect.': '阿莫斯·拉波波特·波兰美国建筑师',
    'Lily Wong Fillmore, American linguist.': '莉莉·王·菲尔莫尔·美国语言学家',
    'Gordon Cheng, Australian Christian writer.': '戈登·郑·澳大利亚基督教作家',
    'Michael Cheng, School principal.': '迈克尔·郑·校长',
    'Li Kou-tin, Taiwanese table tennis player.': '李国定·中国台湾乒乓球运动员',
    'Liu Changcheng, Chinese Olympic volleyball player.': '刘长城·中国奥运排球运动员',
    'Shi Wenbo, Hengan International.': '施文博·恒安国际',
    'Jimmy Lim, Architect.': '林吉米·建筑师',
    'Moses Tay, Singaporean Anglican bishop.': '郑新才·新加坡圣公会主教',
    'Liang Shaoji, Chinese conceptual artist.': '梁绍基·中国观念艺术家',
    'Simon Lui, Actor.': '刘锡明·演员',
    'Jean-Pierre Clar, French rugby league and rugby union player.': '让-皮埃尔·克拉尔·法国橄榄球运动员',
    'Lau Siu-ming, Hong Kong dancer and actor.': '刘兆铭·中国香港舞蹈家·演员',
    'He Yong, Chinese rock musician.': '何勇·中国摇滚音乐人',
    'Chan Sarun, Cambodian politician, minister of agriculture and MP.': '曾沙伦·柬埔寨政治人物·农业部长',
    'Chen Wu, Chinese politician, vice chairman of the NCCPPCC and chairman of Guangxi.': '陈武·中国政治人物·全国政协副主席·广西主席',
    'Liu I-chou, Taiwanese civil servant, chairman of the CEC.': '刘义周·中国台湾公务员·中选会主委',
    'Alejandro Larrea, Uruguayan football player and manager.': '亚历杭德罗·拉雷亚·乌拉圭足球运动员·教练',
    'Liu Jiyuan, Chinese space engineer.': '刘继原·中国航天工程师',
    'Chen Ying-git, Taiwanese singer.': '陈盈洁·中国台湾歌手',
    'Russell Jack, Founding the Golden Dragon Museum.': '罗素·杰克·金龙博物馆创办人',
    'Wimal Dissanayake, Sri Lankan writer.': '维马尔·迪萨纳亚克·斯里兰卡作家',
    'Peter Lai, Hong Kong lyricist, complications from a stroke.': '黎彼得·中国香港填词人',
    'Grace Chang, Hong Kong actress.': '葛兰·中国香港女演员',
    'Teddy Wang, Actor.': '王泰迪·演员',
    'Wang Kai, Actor.': '王凯·演员',
    'Wang Quanying, Chinese soldier, last living female soldier of the Long March.': '王全英·中国军人·最后一位在世女红军',
    'Patrick Tse, Hong Kong actor.': '谢贤·中国香港演员',
    'Chen Gang, Chinese composer.': '陈钢·中国作曲家',
    'Chiang C. Mei, American physicist.': '梅强中·美国物理学家',
    'Ackbar Abbas, Hong Kong literary scholar.': '阿巴斯·中国香港文学学者',
    'Chua Mia Tee, Chinese-born Singaporean painter.': '蔡明智·新加坡华裔画家',
    'William Poon, Chinese-British chef and restaurateur.': '潘威廉·英国华裔厨师·餐饮家',
    'Bill Poon, Chinese-British chef and restaurateur.': '潘比尔·英国华裔厨师·餐饮家',
    'Alain Roux, French historian and sinologist.': '阿兰·鲁·法国历史学家·汉学家',
    'Cui Kun, Chinese academic, member of the Chinese Academy of Engineering.': '崔昆·中国学者·中国工程院院士',
    'Wang Yongguo, Chinese vice admiral.': '王国国·中国海军中将',
    'Zhang Anjian, Chinese politician.': '张安建·中国政治人物',
    'Wang Zheng, a Chinese vice admiral and director of the People\'s Liberation Army Navy Political Work Department, died on January 3, 2026.': '王征·中国海军中将·海军政治工作部主任',
    'Li Wei, a Chinese computer scientist and member of the Chinese Academy of Sciences, died on January 25, 2026.': '李维·中国计算机科学家·中国科学院院士',
    'Rafael Hui, Hong Kong civil servant and former Chief Secretary for Administration of Hong Kong, died on February 1, 2026, at the age of 77.': '许仕仁·中国香港公务员·前政务司司长',
    'John MacDonald, a Hong Kong racing car driver and motorcycle racer, died on February 2, 2026.': '麦克唐纳·中国香港赛车手·摩托车手',
    'Marie Woo, a Chinese-American ceramicist and educator, died on February 4, 2026, at age 97.': '吴玛丽·美国华裔陶艺家·教育家',
    'Shao Yu-ming, a Taiwanese politician, died on February 7, 2026, at the age of 87.': '邵玉铭·中国台湾政治人物',
    'Wai Kee-shun, a Hong Kong newspaper proprietor, businessman, publisher and sports commentator, died on February 11, 2026.': '韦基舜·中国香港报业业主·商人·出版人·体育评论员',
    'Alfred Chen, a Taiwanese business executive and politician, died on February 12, 2026, at the age of 88.': '陈鸿基·中国台湾企业高管·政治人物',
    'King Liu, the Taiwanese businessman who founded Giant Manufacturing Co. Ltd., died on February 16, 2026, at the age of 91.': '刘金标·中国台湾企业家·捷安特创办人',
    'Ngari Rinpoche, the Tibetan tulku and politician known as Tenzin Choegyal, died on February 17, 2026, at the age of 79.': '阿沛·丹增曲杰活佛·中国藏族宗教人物',
    'Lee Yi-ting, a Taiwanese politician, died on February 20, 2026, at the age of 71.': '李易廷·中国台湾政治人物',
    'Fan Tsung-pei, a Taiwanese cellist and composer, died on February 22, 2026. He graduated from National Taiwan Academy of Arts and served as the lead cellist of…': '范宗沛·中国台湾大提琴家·作曲家',
    'Alice Chien Chang, a Taiwanese molecular biologist and neuroscientist, died on March 2, 2026.': '张简爱丽丝·中国台湾分子生物学家·神经科学家',
    'Keith Ingham, an English jazz pianist, died on March 11, 2026. Born in London on February 5, 1938, he was mainly active in swing and Dixieland revival.': '基思·英厄姆·英国爵士钢琴家',
    'Donald Liao, a Hong Kong civil servant and architect, died on March 12, 2026, at the age of 96.': '廖志明·中国香港公务员·建筑师',
    'Yuk L. Yung, a Chinese-born American planetary scientist and professor of planetary science at the California Institute of Technology, died on March 15, 2026.': '容跃龙·美国华裔行星科学家·加州理工教授',
    'Agosto Machado, an American performance artist, died on March 20, 2026. He was a performance and visual artist, activist, and archivist who became a major…': '阿戈斯托·马查多·美国行为艺术家',
    'Lin Yuan-lang, a Taiwanese politician and former magistrate of Nantou County, died on March 27, 2026. He served as magistrate from 1989 to 1997.': '林源朗·中国台湾政治人物·前南投县长',
    'Henry Lee, the Taiwanese-American forensic scientist and biochemist known for his work in the killing of JonBenét Ramsey, the murder trial of O. J.': '李昌钰·中国台湾美国裔法医科学家·生物化学家',
    'Gian Carlo Michelini died on April 4, 2026. He was an Italian-Taiwanese Roman Catholic priest and artistic director, and he co-founded the YICFFF.': '詹卡洛·米凯利尼·意大利中国台湾裔天主教神父·艺术总监',
    'Ling Liong Sik, a Malaysian politician who served as acting prime minister in 1988, died on April 4, 2026.': '林良实·马来西亚政治人物·前代总理',
    'Yangling Dorje died on April 6, 2026. He was a Chinese politician who served as chairman of the Tibet Autonomous Regional Committee of the CPCC from 1984 to…': '杨岭多吉·中国政治人物·前西藏自治区政协主席',
    'Koo Sze-yiu, a Chinese political activist known for anti-communism protests, died on April 8, 2026, at the age of 80 from colon cancer.': '古思尧·中国香港政治活动人士',
    'Franklin F. Kuo, a Chinese-born American computer scientist and academic, died on April 14, 2026. He was 91.': '郭富荣·美国华裔计算机科学家·学者',
    'Mark Mobius, the American-born German businessman and emerging markets fund manager, died on April 15, 2026, at age 89.': '马克·莫比乌斯·美国德国商人·新兴市场基金经理',
    'Lai Cheng-ying, a Taiwanese cinematographer and film director, died on April 18, 2026. He was 94.': '赖成英·中国台湾摄影师·电影导演',
    'Li Daoyu, a Chinese diplomat and former ambassador to the United States from 1993 to 1998, died on April 20, 2026. He was 93.': '李道豫·中国外交官·前驻美大使',
    'Peter R. Moody Jr., an American political scientist and sinologist, died on May 2, 2026.': '彼得·穆迪·美国政治学家·汉学家',
    'Bede Liu, a Taiwanese-American electrical engineer, died on May 7, 2026. He was a professor emeritus at Princeton University.': '刘必达·中国台湾美国裔电气工程师·普林斯顿荣誉教授',
    'Nelson Wang, an Indian restaurateur and founder of China Garden in Mumbai’s Kemps Corner neighborhood, died on May 15, 2026, at the age of 75 or 76.': '王纳尔逊·印度餐饮家·孟买中国花园创办人',
    'Jacqui Chan, a Trinidadian actress, dancer and singer, died on May 19, 2026, at the age of 91.': '杰奎·陈·特立尼达女演员·舞蹈家·歌手',
    'Stephen Owen, an American sinologist, died on May 1, 2026, at age 79. He specialized in Chinese literature, particularly Tang dynasty poetry and comparative poetics, and taught Chinese literature and comparative literature at Harvard University, where he was James Bryant Conant University Professor, Emeritus. Born in St. Louis, Missouri, on October 30, 1946, he earned a bachelor’s degree in Chinese literature from Yale University in 1968 and a Ph.D. there in 1972. He taught at Yale until 1982, then moved to Harvard. Owen completed a six-volume annotated translation of the surviving poems of Du Fu in 2015 and shared the 2018 Tang Prize in Sinology with Yoshinobu Shiba.': '宇文所安·美国汉学家·哈佛大学荣休教授',
    'George C. Tiao, Taiwanese-American econometrician and statistician.': '刁锦寰·中国台湾美国裔计量经济学家·统计学家',
    'Timothy Yang, minister of foreign affairs and secretary-general to the president.': '杨进添·中国台湾外交官',
    'Liu Zaifu, Writer, poet.': '刘再复·作家·诗人',
    'Samuel Tak Lee, public figure.': '李德汉·社会名流',
    'Mary Ellen Edmunds, American Latter-day Saints missionary and speaker.': '玛丽·埃伦·埃德蒙兹·美国摩门教传教士·演讲者',
    'Ru-Chih Chow Huang, Taiwanese-American biologist.': '周如芝·中国台湾美国裔生物学家',
    'Ren Yanshen, Politician.': '任延申·政治人物',
    'Zhang Jiawei, Chinese actor.': '张嘉伟·中国演员',
    'Chope Paljor Tsering, Tibetan politician.': '却佩·帕尔卓·次仁·中国藏族政治人物',
    'Lhasang Tsering, Tibetan writer and political activist.': '拉桑·次仁·中国藏族作家·政治活动人士',
    'William C. W. Mow, Chinese-born American electrical engineer and businessman.': '毛昭宪·美国华裔电气工程师·商人',
}


def is_china_related(r):
    ident = str(r.get('identity', ''))
    ctry = str(r.get('country', ''))
    return '中国' in ident or '中国' in ctry


def has_cjk(s):
    """是否含中文字符——已有中文的 identity 视为已处理，不再翻译。"""
    return bool(re.search(r'[\u4e00-\u9fff]', str(s) or ''))


def clean(s):
    return ti.clean(s)


def translate(identity):
    s = clean(identity)
    if not s:
        return ''
    if identity in OVERRIDE:
        return OVERRIDE[identity]
    if identity in ti.OVERRIDE:
        return ti.OVERRIDE[identity]
    # 短语替换（长词优先）
    keys = sorted(ti.PHRASES.keys(), key=lambda k: -len(k))
    for en in keys:
        zh = ti.PHRASES[en]
        pat = r'(?<![A-Za-z])' + re.escape(en) + r'(?![A-Za-z])'
        s = re.sub(pat, zh, s, flags=re.I)
    s = re.sub(r'\s+and\s+', '·', s, flags=re.I)
    s = re.sub(r'\s*&\s*', '·', s)
    s = re.sub(r'\s*,\s*', '·', s)
    s = re.sub(r'\s+', '', s)
    s = re.sub(r'·+', '·', s).strip('·')
    return s


def load(p):
    t = open(p, encoding='utf-8').read()
    return json.loads(t[t.find('['):t.rfind(']') + 1])


def save(p, data):
    t = open(p, encoding='utf-8').read()
    head = t[:t.find('[')]
    tail = t[t.rfind(']') + 1:].strip()  # 保留原文件末尾分号等后缀
    suffix = (' ' + tail) if tail else ''
    # json.dumps 已生成完整的 [ ... ]，不要再追加 ]
    open(p, 'w', encoding='utf-8').write(head + json.dumps(data, ensure_ascii=False, indent=2) + '\n' + suffix + '\n')


def main():
    dry = '--dry-run' in sys.argv
    total = 0
    filled = 0
    residual = []
    for y in range(2000, 2027):
        p = os.path.join(AD, f'{y}.js')
        if not os.path.exists(p):
            continue
        rows = load(p)
        changed = False
        for r in rows:
            ident = str(r.get('identity', ''))
            # 只处理「含英文且无中文」的 identity；已有中文（含 TVB/BCY 等缩写）视为已处理
            if not re.search(r'[A-Za-z]{3,}', ident) or has_cjk(ident) or not is_china_related(r):
                continue
            total += 1
            zh = translate(ident)
            if zh and not re.search(r'[A-Za-z]{3,}', zh):
                if not dry:
                    r['identity'] = zh
                filled += 1
                changed = True
            else:
                residual.append((y, r.get('name'), ident, zh))
        if changed and not dry:
            save(p, rows)
    label = '试运行可翻译' if dry else '已中文化'
    print(f'扫描英文残留: {total}')
    print(f'{label}: {filled}')
    print(f'仍含英文(需人工核): {len(residual)}')
    for x in residual[:60]:
        print('  ', x)


if __name__ == '__main__':
    main()
