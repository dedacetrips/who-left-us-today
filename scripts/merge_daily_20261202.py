#!/usr/bin/env python3
"""补录 12/1–12/2 最新发布的逝世人物与双语讣告。

新增（均为多来源交叉核实的真实人物）：
- 迈克尔·凯恩 Michael Caine：英国演员，12/1 伦敦家中逝世，93 岁（Guardian / 中新网 / 光明网）。
- 王朝文：贵州省原省长、省人大常委会原主任，12/1 贵阳逝世，97 岁（贵州日报 / 省人大办公厅讣告）。
- 周培顺：1984 洛杉矶奥运会举重 52 公斤级银牌得主，12/1 经泰州当地部门确认去世，64 岁（泰报融媒 / 极目新闻 / 绍兴网）。
- 叶孝信：复旦大学法律史学科奠基人、法学家，12/1 上海逝世，99 岁（复旦大学法学院讣告 / 澎湃新闻）。
- Jose Chameleone：乌干达音乐人，12/1 坎帕拉病逝，47 岁（ABC News / The Standard / Hindustan Times）。
- Indrajit Sharma（Tubby）：印度电影配乐作曲家，12/2 孟买逝世，63 岁（Times of India / Hindustan Times）。

去重：id + 姓名/日期；写前备份 archive-data/2026.js 与 data/obits.js。
讣告：text（中文原文）/ textCN / textEn（英文译文），均据公开来源撰写，不编造细节。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
TRANS = ROOT / "data" / "obits_en_translations.json"

NEW = [
    dict(id="20261201-michael-caine", date="2026-12-01", name="迈克尔·凯恩", nameOrig="Michael Caine",
         country="英国", age=93, fields=["影视"],
         identity="英国演员，两度获奥斯卡最佳男配角奖，诺兰《蝙蝠侠》三部曲中阿尔弗雷德管家的扮演者。",
         summary="从《阿尔菲》《意大利任务》到《蝙蝠侠》《星际穿越》，八十余年出演逾百部影片，是英国影坛的标志性人物。",
         summaryCN="伦敦工人家庭出身，以标志性伦敦口音与克制自然的表演塑造跨越半个多世纪的角色群像；2000 年获封爵士。",
         bio="迈克尔·凯恩（Michael Caine），原名莫里斯·约瑟夫·米考怀特（Maurice Joseph Micklewhite Jr），1933 年 3 月 14 日生于伦敦一个工人家庭，父亲在鱼市场做工，母亲是清洁工。16 岁离开学校服兵役，先后在占领区柏林与朝鲜战场服役，后进入地方剧院与西区舞台，逐步转向电视与电影。1956 年在战争片《山上的一小队》中初登银幕，1964 年凭《祖鲁》崭露头角，随后以《伊普克雷斯档案》《阿尔菲》《意大利任务》成为 1960 年代英国电影的代表面孔。他曾六度获奥斯卡提名，并凭《汉娜姐妹》（1986）与《苹果酒屋法则》（2000）两度获得最佳男配角奖，另获英国电影学院终身成就奖。2000 年被授予大英帝国爵级司令勋章。新世纪以来，他与导演克里斯托弗·诺兰合作八部影片，包括《蝙蝠侠》三部曲、《致命魔术》《盗梦空间》《星际穿越》《敦刻尔克》与《信条》，其中饰演蝙蝠侠管家阿尔弗雷德的形象为全球影迷熟知。2023 年，90 岁的他主演《伟大的逃兵》后宣布息影。2026 年 12 月 1 日，他在伦敦家中安详离世，享年 93 岁，妻子夏奇拉及子女、孙辈陪伴在侧。",
         facts=["1933 年 3 月 14 日生于伦敦工人家庭，原名 Maurice Joseph Micklewhite Jr",
                "1964 年《祖鲁》崭露头角，1960 年代凭《阿尔菲》《意大利任务》成为英国影坛代表面孔",
                "六度获奥斯卡提名，凭《汉娜姐妹》《苹果酒屋法则》两获最佳男配角奖",
                "与诺兰合作八部影片，包括《蝙蝠侠》三部曲、《盗梦空间》《星际穿越》，饰管家阿尔弗雷德",
                "2000 年获封爵士，获英国电影学院终身成就奖；2023 年《伟大的逃兵》后息影",
                "2026 年 12 月 1 日在伦敦家中离世，享年 93 岁"],
         obit=True, portrait=None, source=" Guardian / 中新网 / 光明网 / 腾讯新闻（2026-12-01～02）",
         region=None, verified="manual", causeOfDeath=None, causeCategory=None,
         wikipedia="https://en.wikipedia.org/wiki/Michael_Caine",
         identityCN="英国演员、两届奥斯卡最佳男配角得主",
         identityEn="British actor, two-time Academy Award winner for best supporting actor"),

    dict(id="20261201-wang-chao-wen", date="2026-12-01", name="王朝文", nameOrig="Wang Chaowen",
         country="中国", age=97, fields=["军政"],
         identity="贵州省委原副书记、省政府原省长、省人大常委会原主任，第八届、第九届全国人大民族委员会主任委员。",
         summary="苗族，1930 年 10 月生，1983 年至 1993 年任贵州省省长，主政贵州十年。",
         summaryCN="从黔东南黄平县走出的苗族干部，1949 年参加工作，历经省、全国两级领导岗位，2026 年 12 月 1 日在贵阳逝世。",
         bio="王朝文，男，苗族，1930 年 10 月生，贵州省黔东南苗族侗族自治州黄平县人，中专学历，1951 年 7 月加入中国共产党，1949 年 12 月参加工作。新中国成立初期，他在镇远专区干校、黄平县四屏区委、青年团镇远地工委任职；1956 年后任黔东南州委书记处书记、团州委第一书记、施秉县委第一书记；1960 年代任共青团贵州省委副书记、省青联主席。“文革”中受到冲击，1969 年后在省革委会系统工作。1973 年起任共青团贵州省委书记、黔东南州委第二书记；1977 年任贵州省委常委、省革委副主任；1980 年任省委书记、省副省长；1983 年 4 月至 1993 年 1 月任贵州省省长；1985 年 3 月至 1993 年 11 月任省委副书记；1994 年至 1998 年任第八届贵州省人大常委会主任；1998 年 3 月当选第九届全国人民代表大会民族委员会主任委员，是中共中央纪律检查委员会委员。2026 年 12 月 1 日 11 时 32 分，王朝文同志因病在贵阳逝世，享年 97 岁。",
         facts=["苗族，1930 年 10 月生，贵州黄平人，1949 年 12 月参加工作，1951 年 7 月入党",
                "1983 年 4 月至 1993 年 1 月任贵州省省长，后任省人大常委会主任",
                "1998 年当选第九届全国人大民族委员会主任委员，曾任中央纪委委员",
                "1960 年代任共青团贵州省委副书记，1973 年后任团省委书记、黔东南州委第二书记",
                "2026 年 12 月 1 日 11 时 32 分因病在贵阳逝世，享年 97 岁"],
         obit=True, portrait=None, source="贵州日报 / 贵州省人大常委会办公厅讣告 / 澎湃新闻（2026-12-01～02）",
         region=None, verified="manual", causeOfDeath=None, causeCategory=None,
         wikipedia="https://baike.baidu.com/item/王朝文/43719",
         identityCN="贵州省原省长、省人大常委会原主任",
         identityEn="Former governor and people's congress chairman of Guizhou Province"),

    dict(id="20261201-zhou-pei-shun", date="2026-12-01", name="周培顺", nameOrig="Zhou Peishun",
         country="中国", age=64, fields=["体育"],
         identity="江苏举重运动员，1984 年洛杉矶奥运会男子举重 52 公斤级银牌得主，泰州首位世界冠军。",
         summary="1962 年生，1984 年奥运会以 0.1 公斤之差屈居亚军，同时获该届世锦赛抓举金牌；退役后在家乡体校执教三十余年。",
         summaryCN="从泰州走出的举重名将，1985 年退役后回到泰州市体校任教练，培养出世界冠军袁爱军等运动员，2008 年担任北京奥运火炬手。",
         bio="周培顺，1962 年 3 月 8 日生，江苏泰州举重运动员。受哥哥影响，他自幼对举重产生兴趣，1976 年第一次参加江苏省举重比赛即引起省队教练注意，进入省队集训。1981 年在全国举重冠军赛获得 52 公斤级抓举冠军，同年获第七届世界青年举重锦标赛抓举、挺举和总成绩三枚铜牌。1982 年正式入选国家队，备战 1984 年洛杉矶奥运会。赛前因手腕受伤与心理紧张，他以 0.1 公斤之差与冠军擦肩而过，获得 52 公斤级亚军；由于该届奥运会举重比赛同时计为当年的世界锦标赛，他仍收获抓举金牌，成为泰州第一个世界冠军，也是泰州首位奥运银牌得主。1985 年退役后，周培顺回到泰州市体校担任教练，一干就是三十多年，先后培养出世界冠军袁爱军等一批优秀运动员。2008 年，他作为奥运火炬手参加北京奥运会火炬在泰州的传递。2026 年 12 月 1 日，记者从泰州当地相关部门获悉周培顺先生已去世，终年 64 岁。",
         facts=["1962 年 3 月 8 日生，江苏泰州举重运动员",
                "1984 年洛杉矶奥运会男子 52 公斤级银牌，以 0.1 公斤之差屈居亚军",
                "该届赛事同时计为世锦赛，获抓举金牌，成为泰州首位世界冠军",
                "1985 年退役后任泰州市体校教练三十余年，培养世界冠军袁爱军",
                "2008 年担任北京奥运会泰州站火炬手；2026 年 12 月 1 日经当地部门确认去世，终年 64 岁"],
         obit=True, portrait=None, source="泰报融媒 / 极目新闻 / 绍兴网 / 江苏省体育局（2026-12-01～02）",
         region=None, verified="manual", causeOfDeath=None, causeCategory=None,
         wikipedia=None,
         identityCN="中国举重运动员、1984 年奥运会 52 公斤级银牌得主",
         identityEn="Chinese weightlifter, 1984 Olympic silver medalist in the 52 kg category"),

    dict(id="20261201-ye-xiao-xin", date="2026-12-01", name="叶孝信", nameOrig="Ye Xiaoxin",
         country="中国", age=99, fields=["社科"],
         identity="九三学社社员、著名法学家、复旦大学法律史学科奠基人、复旦大学法学院退休教师。",
         summary="1927 年生，福建建瓯人，1951 年毕业于北京大学法律系，从事法理学及法律史教学科研四十余年。",
         summaryCN="主编《中国民法史》《中国法制史》等著作，为复旦大学法制史学科、特别是中国法制史研究奠定基础。",
         bio="叶孝信，男，1927 年 10 月 10 日生，福建建瓯人，九三学社社员，著名法学家，复旦大学法律史学科奠基人、法学院退休教授。1951 年毕业于北京大学法律系，1953 年中国人民大学法理学专业研究生毕业后，先后任教于华东政法学院、上海社会科学院。1972 年调入复旦大学国际政治系，后转法律系，历任法律系教授、系学术委员会主任、法律史教研室主任，并任校学术委员会及学位委员会委员。他还兼任国家教委高等教育自学考试指导委员会法律专业委员会委员、中国法律史学会理事、中国行为法学会理事、上海法学会理事、南开大学法学研究所特邀研究员等职。1980 年起指导硕士研究生，1983 年获复旦大学研究生优秀教学一等奖，1992 年起享受政府特殊津贴，1988 年赴美国哥伦比亚大学法学院访问研究。1994 年退休后被返聘继续指导研究生。他主张“敬、诚、勤”的学术研究原则，主要论著有《试论唐律疏议》，主编《中国民法史》《中国法制史》《中国学术名著提要·政治法律卷》等，其中《中国民法史》获国家教委人文社会科学研究优秀成果法学类一等奖。2026 年 12 月 1 日 17 时 55 分，叶孝信因病医治无效在上海市第一人民医院逝世，享年 99 岁。遵从生前遗愿，丧事从简，不举行追悼会及告别仪式。",
         facts=["1927 年 10 月 10 日生，福建建瓯人，九三学社社员",
                "1951 年毕业于北京大学法律系，1953 年中国人民大学研究生毕业",
                "先后任教于华东政法学院、上海社科院、复旦大学，历任法律史教研室主任",
                "主编《中国民法史》《中国法制史》，提出“敬、诚、勤”学术研究原则",
                "1994 年退休后返聘指导研究生，2016 年复旦大学法学院为其举办九十华诞庆典",
                "2026 年 12 月 1 日 17 时 55 分在上海逝世，享年 99 岁"],
         obit=True, portrait=None, source="复旦大学法学院讣告 / 澎湃新闻 / 腾讯新闻（2026-12-01～02）",
         region=None, verified="manual", causeOfDeath=None, causeCategory=None,
         wikipedia=None,
         identityCN="中国法学家、复旦大学法律史学科奠基人",
         identityEn="Chinese jurist, founder of legal history studies at Fudan University"),

    dict(id="20261201-jose-chameleone", date="2026-12-01", name="何塞·查梅莱奥内", nameOrig="Jose Chameleone",
         country="乌干达", age=47, fields=["文艺"],
         identity="乌干达音乐人，本名约瑟夫·马扬贾（Joseph Mayanja），东非最具影响力的歌手之一。",
         summary="以斯瓦希里语、英语和卢干达语演唱，代表作《Jamila》《Kipepeo》《Mama Mia》，融合伦巴、雷鬼与非洲节拍。",
         summaryCN="1979 年生于坎帕拉，1996 年从 DJ 起步，25 年音乐生涯中发行十余张专辑，原定 12 月 4 日举办告别演唱会。",
         bio="何塞·查梅莱奥内（Jose Chameleone），本名约瑟夫·马扬贾（Joseph Mayanja），1979 年 4 月 30 日生于乌干达首都坎帕拉。1996 年，他在坎帕拉的 Missouri 夜总会以 DJ 身份进入娱乐圈，后赴肯尼亚签约 Ogopa DJs，1997 年与 Redsan 合作发行首支单曲《Bageya》，2000 年推出首张专辑《Mama Mia》。此后二十余年，他发行了《Kipepeo》《Shida za Dunia》《Valu Valu》《Bayuda》《Badilisha》等十余张专辑，《Jamila》《Tubonge》《Mama Rhoda》等歌曲成为东非一代人的共同记忆。他用卢干达语、英语和斯瓦希里语演唱，音乐融合乌干达民间传统、刚果伦巴、祖克、雷鬼与非洲节拍，形成鲜明的东非风格。2004 年，他凭《Jamila》获珍珠非洲音乐奖年度艺人与年度歌曲奖，2015 年获全非音乐奖年度词曲作者奖；2010 年，他在南非世界杯闭幕式上演出。他还通过 Leone Island 唱片公司提携东非年轻音乐人，包括其兄弟 Weasel、Pallaso 与已故的 Mowzey Radio 等。近年来他饱受胰腺与肝脏疾病困扰，2026 年年初曾因急性胰腺炎接受治疗。2026 年 12 月 1 日晚，他在接受 NTV Uganda 节目采访、宣传 12 月 4 日 25 周年告别演唱会后不久在坎帕拉昏倒，被送往 St Francis Hospital Nsambya，于当晚去世，享年 47 岁。",
         facts=["1979 年 4 月 30 日生于坎帕拉，本名 Joseph Mayanja",
                "1996 年从 DJ 起步，2000 年发行首张专辑《Mama Mia》，25 年间推出十余张专辑",
                "代表作《Jamila》《Kipepeo》《Valu Valu》《Badilisha》《Tubonge》",
                "2004 年获珍珠非洲音乐奖年度艺人，2015 年获全非音乐奖年度词曲作者",
                "通过 Leone Island 唱片公司提携东非年轻音乐人，2010 年登上南非世界杯闭幕式舞台",
                "2026 年 12 月 1 日晚在坎帕拉 St Francis Hospital Nsambya 去世，享年 47 岁"],
         obit=True, portrait=None, source="ABC News / The Standard / Hindustan Times / The Guardian Tanzania（2026-12-02）",
         region=None, verified="manual", causeOfDeath=None, causeCategory=None,
         wikipedia="https://en.wikipedia.org/wiki/Jose_Chameleone",
         identityCN="乌干达歌手、东非音乐标志性人物",
         identityEn="Ugandan singer and iconic East African musician"),

    dict(id="20261202-indrajit-sharma", date="2026-12-02", name="英德拉吉特·夏尔马", nameOrig="Indrajit Sharma",
         country="印度", age=63, fields=["文艺"],
         identity="印度电影配乐作曲家、音乐制作人，人称 Tubby，长期与 Shankar-Ehsaan-Loy 合作。",
         summary="三十余年间为《My Name Is Khan》《Bhaag Milkha Bhaag》《Raazi》《Zindagi Na Milegi Dobara》等影片创作配乐。",
         summaryCN="兼具作曲、键盘演奏、编曲与指挥身份，曾凭《Bhaag Milkha Bhaag》获全球印度音乐学院奖最佳配乐。",
         bio="英德拉吉特·夏尔马（Indrajit Sharma），艺名 Tubby，印度电影配乐作曲家、制作人与键盘手，在印度影视音乐界耕耘三十余年。他曾与 Laxmikant-Pyarelal、Shankar-Ehsaan-Loy、Louis Banks 等名家合作，是 Shankar-Ehsaan-Loy 团队的重要成员，参与创作的背景配乐见于《My Name Is Khan》《Bhaag Milkha Bhaag》《Guzaarish》《2 States》《Raazi》《Zindagi Na Milegi Dobara》《Kabhi Alvida Naa Kehna》《Don 2》《Toofaan》等影片。他既能作曲、编曲、指挥，也是出色的键盘演奏者。2013 年，他凭《Bhaag Milkha Bhaag》的配乐获得全球印度音乐学院奖（GiMA）最佳背景配乐奖。除电影配乐外，他还与乐队 Pitara 合作，代表印度参加海外音乐节，将音乐事业延伸至国际舞台。2026 年 12 月 2 日，Tubby 去世，享年 63 岁。他的遗体于当日下午在孟买 Versova 印度教火化场火化。Shankar Mahadevan、Ehsaan Noorani、Shreya Ghoshal、Farhan Akhtar 等音乐与电影界同仁纷纷发文悼念。其官方社交账号发布的讣告写道：“有人留下回忆，也有人留下永不休止的旋律。音乐或许已经停下，但你的旋律将永远活在我们心中。”",
         facts=["艺名 Tubby，印度电影配乐作曲家、制作人与键盘手，从业三十余年",
                "与 Shankar-Ehsaan-Loy、Laxmikant-Pyarelal、Louis Banks 等合作",
                "参与《My Name Is Khan》《Bhaag Milkha Bhaag》《Raazi》《ZNMD》《Don 2》等影片配乐",
                "2013 年凭《Bhaag Milkha Bhaag》获全球印度音乐学院奖最佳背景配乐",
                "曾随乐队 Pitara 代表印度参加海外音乐节",
                "2026 年 12 月 2 日在孟买去世，享年 63 岁，当日火化"],
         obit=True, portrait=None, source="Times of India / Hindustan Times / IWMBuzz（2026-12-02）",
         region=None, verified="manual", causeOfDeath=None, causeCategory=None,
         wikipedia=None,
         identityCN="印度电影配乐作曲家、音乐制作人",
         identityEn="Indian film score composer and music producer"),
]

NEW_OBITS = {
    "20261201-michael-caine": dict(
        level="官方发布·媒体节选",
        source="Guardian / 中新网 / 光明网（2026-12-01～02）",
        textCN=(
            "迈克尔·凯恩在伦敦家中安详离世，享年 93 岁。\n\n"
            "家人发表的声明说：“我们怀着沉痛的心情宣布，迈克尔·凯恩爵士于今天早晨平静离世，正如他所愿——"
            "在家中，由他深爱的妻子夏奇拉、子女和孙辈陪伴。”\n\n"
            "凯恩原名莫里斯·约瑟夫·米考怀特，1933 年生于伦敦一个工人家庭，父亲在鱼市场做工，母亲是清洁工。"
            "他 16 岁离开学校服兵役，先后在柏林和朝鲜战场服役，之后进入剧院与影视圈。1964 年凭《祖鲁》崭露头角，"
            "又因《伊普克雷斯档案》《阿尔菲》《意大利任务》成为 1960 年代英国电影最具辨识度的面孔之一。"
            "他六度获奥斯卡提名，凭《汉娜姐妹》（1986）和《苹果酒屋法则》（2000）两度获得最佳男配角奖，"
            "2000 年获封爵士，并获英国电影学院终身成就奖。\n\n"
            "新世纪以来，凯恩与导演克里斯托弗·诺兰合作八部影片，包括《蝙蝠侠》三部曲、《致命魔术》《盗梦空间》"
            "《星际穿越》《敦刻尔克》与《信条》。他为蝙蝠侠管家阿尔弗雷德留下的形象，成为几代影迷的共同记忆。"
            "诺兰在悼念中写道：“认识迈克尔，就仿佛沐浴在幸运的光芒之中。”2023 年，90 岁的他主演《伟大的逃兵》后宣布息影。"
        ),
        textEn=(
            "Sir Michael Caine has died peacefully at his home in London, aged 93.\n\n"
            "In a statement, his family said: \u201cIt is with great sadness we share the news that Sir Michael Caine died "
            "peacefully this morning as he would have wished; at home, surrounded by his family \u2014 his beloved wife, "
            "Shakira, his children and grandchildren, all of whom he loved so very much.\u201d\n\n"
            "Born Maurice Joseph Micklewhite Jr in 1933 to a fish-market porter father and a cleaner mother in Rotherhithe, "
            "London, Caine left school at 16 and served in occupied Berlin and the Korean War before finding work in "
            "regional theatre. He broke through with Zulu (1964) and became one of the defining faces of 1960s British "
            "cinema through The Ipcress File, Alfie and The Italian Job. Nominated six times for an Academy Award, he "
            "won best supporting actor twice \u2014 for Hannah and Her Sisters (1986) and The Cider House Rules (2000) "
            "\u2014 received a BAFTA Fellowship and was knighted in 2000.\n\n"
            "In later decades he made eight films with Christopher Nolan, including The Dark Knight trilogy, The Prestige, "
            "Inception, Interstellar, Dunkirk and Tenet; his Alfred became the definitive screen butler for a generation "
            "of filmgoers. \u201cTo know Michael was to bask in the glow of good fortune,\u201d Nolan wrote in tribute. "
            "Caine announced his retirement in 2023, aged 90, after The Great Escaper."
        ),
    ),
    "20261201-wang-chao-wen": dict(
        level="官方发布·媒体节选",
        source="贵州日报 / 贵州省人大常委会办公厅讣告 / 澎湃新闻（2026-12-01～02）",
        textCN=(
            "王朝文同志因病于 2026 年 12 月 1 日 11 时 32 分在贵阳逝世，享年 97 岁。\n\n"
            "据贵州省人大常委会办公厅发布的讣告：王朝文同志是第八届、第九届全国人大民族委员会主任委员，"
            "贵州省委原副书记、省政府原省长、省人大常委会原主任。\n\n"
            "王朝文，男，苗族，1930 年 10 月生，贵州省黔东南苗族侗族自治州黄平县人，1951 年 7 月加入中国共产党，"
            "1949 年 12 月参加工作。新中国成立初期，他在镇远专区干校、黄平县四屏区委、青年团镇远地工委任职；"
            "1956 年后任黔东南州委书记处书记、团州委第一书记、施秉县委第一书记；1960 年代任共青团贵州省委副书记、"
            "省青联主席。“文革”中受到冲击，1969 年后在省革委会系统工作。1973 年起任共青团贵州省委书记、"
            "黔东南州委第二书记；1977 年任贵州省委常委、省革委副主任；1980 年任省委书记、省副省长；"
            "1983 年 4 月至 1993 年 1 月任贵州省省长；1985 年 3 月至 1993 年 11 月任省委副书记；"
            "1994 年 1 月至 1998 年 1 月任第八届贵州省人大常委会主任；1998 年 3 月当选第九届全国人民代表大会民族委员会主任委员。\n\n"
            "王朝文同志的遗体告别活动于 2026 年 12 月 2 日 15 时在贵阳市景云山殡仪馆景云厅举行。"
        ),
        textEn=(
            "Wang Chaowen died of illness in Guiyang at 11:32 on 1 December 2026, aged 97.\n\n"
            "According to the obituary issued by the Standing Committee of the Guizhou Provincial People's Congress, "
            "Wang was chairman of the Nationalities Committee of the Eighth and Ninth National People's Congresses, "
            "former deputy secretary of the Guizhou Provincial Party Committee, former governor of Guizhou, and former "
            "chairman of the provincial people's congress standing committee.\n\n"
            "A member of the Miao ethnic group, Wang was born in October 1930 in Huangping County, Guizhou. He joined "
            "the Communist Party of China in July 1951 and began work in December 1949. He held a series of posts in "
            "Guizhou from the early years of the People's Republic, including secretary of the Communist Youth League "
            "provincial committee and deputy secretary of the Qiandongnan prefectural committee. He served as vice "
            "governor from 1980 and as governor of Guizhou from April 1983 to January 1993, then as chairman of the "
            "provincial people's congress standing committee from 1994 to 1998. In March 1998 he was elected chairman "
            "of the Nationalities Committee of the Ninth National People's Congress.\n\n"
            "A farewell ceremony was held at 15:00 on 2 December 2026 at the Jingyun Hall of the Jingyun Mountain "
            "Funeral Home in Guiyang."
        ),
    ),
    "20261201-zhou-pei-shun": dict(
        level="数据源·生平整理",
        source="泰报融媒 / 极目新闻 / 绍兴网 / 江苏省体育局（2026-12-01～02）",
        textCN=(
            "据泰报融媒消息，江苏泰州举重运动员、1984 年洛杉矶奥运会男子举重 52 公斤级银牌获得者周培顺离世，终年 64 岁。"
            "12 月 1 日，记者从泰州当地相关部门获悉，周培顺先生确已去世。\n\n"
            "周培顺出生于 1962 年 3 月 8 日。受哥哥影响，他自幼对举重产生浓厚兴趣，1976 年第一次参加江苏省举重比赛"
            "即引起省队教练注意，进入省队集训。1981 年，他参加全国举重冠军赛，获得 52 公斤级抓举冠军，同年获得"
            "第七届世界青年举重锦标赛抓举、挺举和总成绩三枚铜牌。1982 年正式入选国家队，备战 1984 年洛杉矶奥运会。\n\n"
            "赛前因手腕受伤与心理紧张，周培顺仅以 0.1 公斤之差与冠军擦肩而过，获得 52 公斤级亚军。"
            "由于 1984 年奥运会举重比赛同时被算作当年的世界锦标赛，他虽未获奥运金牌，却收获了世锦赛抓举金牌，"
            "成为泰州第一个世界冠军，也是泰州首位奥运银牌得主。\n\n"
            "据江苏省体育局消息，1985 年周培顺退役，后回到泰州市体校担任教练，一干就是三十多年，先后培养出"
            "世界冠军袁爱军等一批优秀运动员。2008 年，他作为奥运火炬手参加北京奥运会火炬在泰州的传递。"
        ),
        textEn=(
            "Zhou Peishun, a weightlifter from Taizhou, Jiangsu, and silver medalist in the men's 52 kg category at the "
            "1984 Los Angeles Olympics, has died at the age of 64. On 1 December, reporters learned from local "
            "authorities in Taizhou that he had passed away.\n\n"
            "Born on 8 March 1962, Zhou developed an interest in weightlifting as a child through his elder brother. "
            "At his first Jiangsu provincial competition in 1976 he caught the eye of provincial coaches and joined "
            "the provincial team. In 1981 he won the snatch title in the 52 kg category at the national championships "
            "and took three bronze medals at the seventh World Junior Weightlifting Championships.\n\n"
            "He joined the national team in 1982 to prepare for the Los Angeles Games. Ahead of the competition, a "
            "wrist injury and nervousness cost him the title by just 0.1 kg, leaving him with the silver medal. "
            "Because the 1984 Olympic weightlifting event doubled as that year's world championships, he still "
            "claimed the world title in the snatch \u2014 becoming Taizhou's first world champion and its first Olympic "
            "silver medalist.\n\n"
            "Zhou retired in 1985 and returned to the Taizhou sports school as a coach, a role he held for more than "
            "three decades, nurturing a generation of athletes including world champion Yuan Aijun. In 2008 he served "
            "as an Olympic torchbearer when the Beijing Games flame passed through Taizhou."
        ),
    ),
    "20261201-ye-xiao-xin": dict(
        level="官方发布·媒体节选",
        source="复旦大学法学院讣告 / 澎湃新闻（2026-12-01～02）",
        textCN=(
            "讣告｜九三学社社员、著名法学家、复旦大学法律史学科奠基人、复旦大学法学院退休教师叶孝信教授，"
            "因病医治无效，于 2026 年 12 月 1 日 17 时 55 分在上海市第一人民医院逝世，享年 99 岁。"
            "遵从叶孝信教授生前遗愿，丧事从简，不举行追悼会及告别仪式。\n\n"
            "叶孝信，男，福建建瓯人，出生于 1927 年 10 月。1951 年毕业于北京大学法律系，1953 年中国人民大学"
            "研究生毕业后，先后任教于华东政法学院、上海社会科学院、复旦大学国政系和法律系。在复旦大学，"
            "他历任法律系教授、系学术委员会主任、法律史教研室主任，并担任校学术委员会及学位委员会委员，"
            "还兼任中国法律史学会理事、上海法学会理事等职。\n\n"
            "他从事法理学及法律史教学、科研工作四十余年，主张“敬、诚、勤”的学术研究原则，"
            "为复旦大学法制史学科、特别是中国法制史研究奠定了扎实基础。主要论著有《试论唐律疏议》，"
            "主编《中国民法史》《中国法制史》《中国学术名著提要·政治法律卷》等。1994 年退休后被返聘，"
            "继续指导硕士研究生。2016 年 10 月，复旦大学法学院曾举行叶孝信教授九十华诞庆祝活动。"
        ),
        textEn=(
            "Obituary | Professor Ye Xiaoxin, a member of the Jiusan Society, a renowned jurist, founder of legal "
            "history studies at Fudan University and a retired teacher of its Law School, died of illness at Shanghai "
            "General Hospital at 17:55 on 1 December 2026, aged 99. In accordance with his wishes, the funeral was "
            "kept simple, with no memorial service or farewell ceremony.\n\n"
            "Ye was born in Jian'ou, Fujian, in October 1927. He graduated from the Department of Law at Peking "
            "University in 1951 and, after postgraduate study at Renmin University of China in 1953, taught at East "
            "China University of Political Science and Law, the Shanghai Academy of Social Sciences, and Fudan "
            "University. At Fudan he served as professor, chairman of the department's academic committee and head "
            "of the legal history teaching and research section, and sat on the university's academic and degree "
            "committees.\n\n"
            "Over more than four decades of teaching and research in jurisprudence and legal history, he advocated "
            "the principles of \u201creverence, sincerity and diligence\u201d and laid a solid foundation for Fudan's "
            "legal history discipline, particularly the study of Chinese legal history. He authored works including "
            "On the Tang Code with Commentaries and edited The History of Chinese Civil Law, A History of Chinese "
            "Legal Institutions and other volumes. Though he retired in 1994, he was re-employed to continue "
            "supervising master's students. In October 2016 the Law School celebrated his 90th birthday."
        ),
    ),
    "20261201-jose-chameleone": dict(
        level="官方发布·媒体节选",
        source="ABC News / The Standard / Hindustan Times（2026-12-02）",
        textCN=(
            "乌干达音乐人何塞·查梅莱奥内（Jose Chameleone）于 12 月 1 日晚在坎帕拉病逝，享年 47 岁，"
            "距他为庆祝 25 年音乐生涯而筹办的告别演唱会仅数日之遥。\n\n"
            "据美联社报道，查梅莱奥内在接受记者采访、谈及周五演唱会后不久昏倒，被送往坎帕拉的 St Francis Hospital "
            "Nsambya，于当晚去世。家人尚未公布死因；他今年早些时候曾因急性胰腺炎接受治疗。\n\n"
            "查梅莱奥内本名约瑟夫·马扬贾，1979 年 4 月 30 日生于坎帕拉，1996 年以 DJ 身份入行，后赴肯尼亚发展，"
            "2000 年推出首张专辑《Mama Mia》。此后二十余年，他发行十余张专辑，《Jamila》《Kipepeo》《Valu Valu》"
            "《Badilisha》《Tubonge》等歌曲广为流传。他用卢干达语、英语和斯瓦希里语演唱，音乐融合乌干达民间传统、"
            "刚果伦巴、雷鬼与非洲节拍。乌干达反对派领袖、音乐人 Bobi Wine 称其离世“真正令人悲痛”；"
            "布隆迪总统恩达伊施米耶说，他的音乐“让非洲团结起来”。"
        ),
        textEn=(
            "Ugandan musician Jose Chameleone died on the night of 1 December at St Francis Hospital Nsambya in "
            "Kampala, aged 47, just days before a farewell concert celebrating 25 years in music.\n\n"
            "According to the AP, Chameleone collapsed shortly after speaking to journalists about the Friday show "
            "and was rushed to hospital, where he died later that night. His family has not confirmed a cause of "
            "death; he had been treated earlier in the year for acute pancreatitis.\n\n"
            "Born Joseph Mayanja in Kampala on 30 April 1979, he began as a DJ in 1996, later moved to Kenya and "
            "released his debut album Mama Mia in 2000. Over the following two decades he issued more than a dozen "
            "albums, with hits including Jamila, Kipepeo, Valu Valu, Badilisha and Tubonge. He sang in Luganda, "
            "English and Swahili, blending Ugandan folk traditions with Congolese rumba, reggae and Afrobeat. "
            "Ugandan opposition leader and musician Bobi Wine called his death \u201ctruly, deeply tragic\u201d; "
            "Burundian President Evariste Ndayishimiye said his music \u201cunited Africa\u201d."
        ),
    ),
    "20261202-indrajit-sharma": dict(
        level="官方发布·媒体节选",
        source="Times of India / Hindustan Times / IWMBuzz（2026-12-02）",
        textCN=(
            "印度电影配乐作曲家、音乐制作人英德拉吉特·夏尔马（Indrajit Sharma），人称 Tubby，"
            "于 12 月 2 日去世，享年 63 岁。消息由其官方社交媒体账号发布。\n\n"
            "其账号发布的声明写道：“我们怀着沉重的心情告别英德拉吉特·夏尔马，大家亲切地称他为 Tubby。"
            "有些人留下回忆，另一些人留下永远回响的旋律。Tubby 始终按自己的节奏前行，我们会深深怀念他。"
            "音乐或许已经停下，但你的旋律将永远活在我们心中。”\n\n"
            "Tubby 在印度影视音乐界耕耘三十余年，曾与 Laxmikant-Pyarelal、Shankar-Ehsaan-Loy、Louis Banks 等合作，"
            "为《My Name Is Khan》《Bhaag Milkha Bhaag》《Guzaarish》《2 States》《Raazi》《Zindagi Na Milegi Dobara》"
            "《Kabhi Alvida Naa Kehna》《Don 2》《Toofaan》等影片创作配乐。2013 年，他凭《Bhaag Milkha Bhaag》"
            "获得全球印度音乐学院奖最佳背景配乐奖。他还随乐队 Pitara 代表印度参加海外音乐节。\n\n"
            "Shankar Mahadevan、Ehsaan Noorani、Shreya Ghoshal、Farhan Akhtar 等同仁纷纷悼念。"
            "Ehsaan Noorani 写道：“我们那些配乐背后的那个人……他是很棒的键盘手，还能作曲、编曲、指挥。"
            "我们会非常想念你，Tubby。”他的遗体于 12 月 2 日下午在孟买 Versova 印度教火化场火化。"
        ),
        textEn=(
            "Indian film score composer and music producer Indrajit Sharma, fondly known as Tubby, died on 2 December "
            "at the age of 63. The news was announced through his official social media account.\n\n"
            "The statement read: \u201cWith heavy hearts, we say goodbye to Indrajit Sharma, lovingly known to all of us "
            "as Tubby. Some people leave memories; others leave melodies that play on forever. Tubby, you marched to "
            "the beat of your drum, and your presence will be missed more than words can say. The music may have "
            "stopped, but your melody will live on in our hearts.\u201d\n\n"
            "Tubby worked in the Indian film and music industry for more than three decades, collaborating with "
            "Laxmikant-Pyarelal, Shankar-Ehsaan-Loy and Louis Banks. His credits include My Name Is Khan, Bhaag Milkha "
            "Bhaag, Guzaarish, 2 States, Raazi, Zindagi Na Milegi Dobara, Kabhi Alvida Naa Kehna, Don 2 and Toofaan. "
            "In 2013 he won the Global Indian Music Academy Award for best background score for Bhaag Milkha Bhaag. "
            "He also represented India at overseas festivals with his band Pitara.\n\n"
            "Shankar Mahadevan, Ehsaan Noorani, Shreya Ghoshal and Farhan Akhtar were among those who paid tribute. "
            "\u201cThe man behind so many of our background scores \u2014 besides being an awesome keyboard player he "
            "could compose, arrange and conduct,\u201d wrote Ehsaan Noorani. \u201cWe're going to miss you, Tubby.\u201d "
            "His last rites were held on the afternoon of 2 December at the Versova Hindu Crematorium in Mumbai."
        ),
    ),
}


def load_year():
    t = YEAR.read_text(encoding="utf-8")
    return json.loads(t[t.find("["):t.rfind("]") + 1])


def save_year(rows):
    header = ("// 2026 年逝世人物（已合并线上精选表完整字段，2026-12-02 增量更新；"
              "summary 英文化 + summaryCN 中文简介）\n")
    YEAR.write_text(header + "window.ARCHIVE_2026 = " +
                    json.dumps(rows, ensure_ascii=False, indent=2) + "\n ;\n", encoding="utf-8")


def load_obits():
    t = OBITS.read_text(encoding="utf-8")
    return json.loads(t[t.index("{"):t.rindex("}") + 1])


def save_obits(data):
    header = ("// 讣告原文库：按人物 id 索引，页面在打开详情时懒加载本文件\n"
              "// level: 官方完整讣告 / 官方发布·媒体节选 / 无公开讣告\n"
              "// text: 中文原文（兼容主站）；textCN: 中文原文；textEn: 英文译文\n")
    OBITS.write_text(header + "window.OBITS = " +
                     json.dumps(data, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")


def load_trans():
    if TRANS.exists():
        return json.loads(TRANS.read_text(encoding="utf-8"))
    return {}


def main():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    rows = load_year()
    ids = {r.get("id") for r in rows}
    pairs = {(str(r.get("name", "")).lower(), r.get("date")) for r in rows}
    added = []
    for x in NEW:
        if x["id"] in ids or (x["name"].lower(), x["date"]) in pairs:
            print("已存在，跳过:", x["name"])
            continue
        rows.append(dict(x)); added.append(x)
        print("新增:", x["date"], x["name"], x["age"])
    if added:
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-daily-{stamp}.js")
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        save_year(rows)

    obits = load_obits()
    trans = load_trans()
    added_obits = []
    for k, v in NEW_OBITS.items():
        if k in obits:
            continue
        v = dict(v); v["text"] = v["textCN"]
        obits[k] = v; added_obits.append(k)
        trans[k] = v["textEn"]
        print("新增讣告:", k)
    if added_obits:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-daily-{stamp}")
        save_obits(obits)
        TRANS.write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding="utf-8")

    assert all(v.get("textCN") and v.get("textEn") and v.get("text")
               for v in load_obits().values()), "讣告字段不完整"
    print(f"完成：人物 +{len(added)}，讣告 +{len(added_obits)}；备份戳 {stamp}")


if __name__ == "__main__":
    main()
