#!/usr/bin/env python3
"""补录 2026-11-28~30 新增逝世人物与双语讣告（数据 + 讣告一次写入）。

来源：
- dead-people.com REST API（11-28/29 发布，含迟到发布的 11-28 人物）
- 中国音乐学院讣告（2026-11-29 发布，腾讯新闻/澎湃新闻转载）
- 中央美术学院讣告（2026-11-29 发布，腾讯新闻转载）
- 张裕葡萄酒公众号讣告（澎湃新闻 2026-11-30 报道）

去重：id + 姓名/日期 双重；写前备份 archive-data/2026.js 与 data/obits.js。
字段：归档记录 19 项基础字段 + identityCN / identityEn / summaryCN。
讣告：text（中文原文，兼容主站）/ textCN / textEn（英文精译）。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"

# ── 归档人物记录 ────────────────────────────────────────────────
NEW = [
    dict(id="20261128-mike-love", date="2026-11-28", name="Mike Love", nameOrig="Mike Love",
         country="美国", age=85, fields=["文艺"],
         identity="Mike Love, American Hall of Fame singer, co-founder and frontman of The Beach Boys.",
         summary="Co-founded The Beach Boys with his cousins and co-wrote 15 U.S. Top 40 hits, helping define the sound and image of the California Dream.",
         summaryCN="与表兄弟共同创立海滩男孩乐队，参与创作 15 首美国排行榜 40 强金曲，塑造了「加州梦」的音乐与形象。",
         bio=None, facts=[], obit=None, portrait=None,
         source="dead-people.com / mike-love", region=None, verified="auto",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="美国歌手，摇滚名人堂成员，海滩男孩乐队联合创始人与主唱",
         identityEn="American singer, Rock and Roll Hall of Fame inductee, co-founder and frontman of The Beach Boys"),
    dict(id="20261128-miriam-glazer-taasa", date="2026-11-28", name="Miriam Glazer-Ta’asa",
         nameOrig="Miriam Glazer-Ta’asa", country="以色列", age=97, fields=["军政"],
         identity="Miriam Glazer-Ta’asa, Yemeni-born Israeli politician, Likud member of the Knesset and Deputy Minister of Education and Culture.",
         summary="Emigrated from Yemen in 1934, led a high school for nearly three decades, then served in the Knesset from 1981 to 1988.",
         summaryCN="1934 年自也门移居巴勒斯坦，长期担任中学校长，1981—1988 年任以色列议会议员、教育文化部副部长。",
         bio=None, facts=[], obit=None, portrait=None,
         source="dead-people.com / miriam-glazer-taasa", region=None, verified="auto",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="也门出生的以色列政治家，利库德集团议员、教育文化部副部长",
         identityEn="Yemeni-born Israeli politician, Likud Knesset member and Deputy Minister of Education and Culture"),
    dict(id="20261129-joe-salvati", date="2026-11-29", name="Joe Salvati", nameOrig="Joe Salvati",
         country="美国", age=94, fields=["其他"],
         identity="Joe Salvati, American man wrongfully convicted of murder and later exonerated.",
         summary="Sentenced to life in 1968 on false testimony, released in 1997 after a journalist uncovered exculpatory evidence, and awarded $102 million in 2007.",
         summaryCN="1968 年因证人伪证被判无期徒刑，1997 年因记者发现关键证据获释，2007 年获国家赔偿 1.02 亿美元。",
         bio=None, facts=[], obit=None, portrait=None,
         source="dead-people.com / joe-salvati", region=None, verified="auto",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="美国冤案受害者，被错判谋杀罪入狱近三十年",
         identityEn="American man wrongfully convicted of murder and later exonerated"),
    dict(id="20261129-betulio-gonzalez", date="2026-11-29", name="Betulio González",
         nameOrig="Betulio González", country="委内瑞拉", age=77, fields=["体育"],
         identity="Betulio González, Venezuelan boxer, WBC and WBA world flyweight champion.",
         summary="Won world flyweight titles under the WBC and WBA in a 92-bout career; regarded as one of Venezuela's greatest world champions.",
         summaryCN="职业生涯 92 场，先后夺得 WBC 与 WBA 世界蝇量级冠军，被视为委内瑞拉最伟大的世界冠军之一。",
         bio=None, facts=[], obit=None, portrait=None,
         source="dead-people.com / betulio-gonzalez", region=None, verified="auto",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="委内瑞拉拳击手，WBC 与 WBA 世界蝇量级冠军",
         identityEn="Venezuelan boxer, WBC and WBA world flyweight champion"),
    dict(id="20261129-rayapati-sambasiva-rao", date="2026-11-29", name="Rayapati Sambasiva Rao",
         nameOrig="Rayapati Sambasiva Rao", country="印度", age=83, fields=["军政"],
         identity="Rayapati Sambasiva Rao, Indian politician, member of the Rajya Sabha and five-term member of the Lok Sabha.",
         summary="Entered the Rajya Sabha at 39 and won five Lok Sabha terms representing Narasaraopet and Guntur in Andhra Pradesh.",
         summaryCN="39 岁入选印度联邦院，此后代表安得拉邦纳拉萨拉佩特与贡图尔选区五度当选人民院议员。",
         bio=None, facts=[], obit=None, portrait=None,
         source="dead-people.com / rayapati-sambasiva-rao", region=None, verified="auto",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="印度政治家，联邦院议员、五届人民院议员",
         identityEn="Indian politician, member of the Rajya Sabha and five-term Lok Sabha member"),
    dict(id="20261129-willie-carr", date="2026-11-29", name="Willie Carr", nameOrig="Willie Carr",
         country="英国", age=76, fields=["体育"],
         identity="Willie Carr, Scottish footballer who played for Coventry City, Wolverhampton Wanderers and represented Scotland.",
         summary="Played six full internationals for Scotland while at Coventry City, and later appeared for several non-league clubs.",
         summaryCN="在考文垂城效力期间六次代表苏格兰国家队出场，退役前后辗转多支英格兰非联赛球队。",
         bio=None, facts=[], obit=None, portrait=None,
         source="dead-people.com / willie-carr", region=None, verified="auto",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="苏格兰足球运动员，效力考文垂城、狼队并代表苏格兰国家队",
         identityEn="Scottish footballer for Coventry City, Wolverhampton Wanderers and Scotland"),
    dict(id="20261125-li-chongguang", date="2026-11-25", name="李重光", nameOrig="Li Chongguang",
         country="中国", age=97, fields=["文艺"],
         identity="中国著名音乐理论家、音乐教育家，中国视唱练耳、乐理学会副会长，中国乐理学科重要奠基人之一，中国音乐学院作曲系教授。",
         summary="《音乐理论基础》作者，新中国首部系统基础乐理教材，被誉为音乐人的「新华字典」。",
         summaryCN="《音乐理论基础》作者，新中国首部系统讲授基础音乐理论的教材，重印发行量最大，被誉为音乐人的「新华字典」。",
         bio="李重光，汉族，1929 年生，山东栖霞人。1949 年考入国立北平艺术专科学校音乐系，师从江定仙研习作曲，同年随该系并入在天津组建的中央音乐学院。1955 年留校任教，面向本科及附中学生开展基本乐理、视唱练耳课程的教学与研究。1984 年调任中国音乐学院附中校长，1987 年转入作曲系任教，1994 年退休。1962 年出版的《音乐理论基础》是新中国首部系统讲授基础音乐理论的重要教材；《基本乐理简明教程》重印 40 余次、印数 40 余万册，2021 年获首届全国教材建设奖一等奖。创作歌曲、器乐曲 140 余首，出版教材、著作 20 余部，曾获第九届中国音乐金钟奖终身成就奖。2026 年 11 月 25 日 15 时 30 分因病医治无效在北京逝世，享年 97 岁。",
         facts=["1929 年生于山东栖霞，1949 年考入国立北平艺术专科学校音乐系，师从江定仙",
                "1962 年出版《音乐理论基础》，为新中国首部系统基础乐理教材",
                "《基本乐理简明教程》重印 40 余次、印数 40 余万册，2021 年获全国优秀教材一等奖",
                "创作歌曲、器乐曲 140 余首，出版教材著作 20 余部；2013 年获中国音乐金钟奖终身成就奖",
                "2026 年 11 月 25 日因病在北京逝世，享年 97 岁"],
         obit=None, portrait=None, source="中国音乐学院讣告（2026-11-29）/ 腾讯新闻、澎湃新闻",
         region=None, verified="manual", causeOfDeath="因病医治无效", causeCategory="疾病",
         wikipedia=None,
         identityCN="中国音乐理论家、音乐教育家，中国乐理学科重要奠基人之一，中国音乐学院教授",
         identityEn="Chinese music theorist and educator, a founding figure of modern Chinese music theory, professor at the China Conservatory of Music"),
    dict(id="20261128-lin-gang", date="2026-11-28", name="林岗", nameOrig="Lin Gang",
         country="中国", age=102, fields=["文艺"],
         identity="中央美术学院教授，著名油画家、美术教育家，中国美术家协会会员，新中国成长起来的第一代油画家。",
         summary="从新年画与革命历史题材走向抽象绘画，是新中国油画教育的先锋和标志性人物。",
         summaryCN="新中国成长起来的第一代油画家、油画教育的标志性人物，晚年率先转向抽象绘画探索。",
         bio="林岗，1924 年生于山东宁津。1947 年入华北联合大学文艺学院美术系学习，1949 年随华北大学与北平艺专合并成立中央美术学院，任研究部干事。1954 至 1960 年赴苏联列宁格勒列宾美术学院油画系约干松画室学习，毕业获艺术家称号。1964 年任中央美术学院油画系第二工作室主任，1985 年参与创建第四工作室并出任主任。早年创作《群英会上的赵桂兰》《新儿女英雄传》等新年画、连环画，1960—70 年代创作《东渡》《万里征途诗不尽》《峥嵘岁月》《路》等革命历史题材作品，90 年代起全面探索抽象绘画。1999 年获俄罗斯文化部普希金勋章，2014 年获第十一届造型表演艺术成就奖，2018 年获首批「中央美术学院杰出教授」称号。2026 年 11 月 28 日 12 时 27 分在北京安详辞世，享年 102 岁。",
         facts=["1924 年生于山东宁津，1947 年入华北联合大学文艺学院美术系",
                "1954—1960 年就读于苏联列宾美术学院约干松画室",
                "历任中央美院油画系第二、第四工作室主任，1999 年获普希金勋章",
                "《群英会上的赵桂兰》获全国年画一等奖，90 年代起探索抽象绘画",
                "2026 年 11 月 28 日在北京辞世，享年 102 岁"],
         obit=None, portrait=None, source="中央美术学院讣告（2026-11-29）/ 腾讯新闻、澎湃新闻",
         region=None, verified="manual", causeOfDeath=None, causeCategory=None,
         wikipedia=None,
         identityCN="中国油画家、美术教育家，中央美术学院教授，新中国第一代油画家",
         identityEn="Chinese oil painter and art educator, professor at the Central Academy of Fine Arts, among the first generation of oil painters of New China"),
    dict(id="20261125-sun-liqiang", date="2026-11-25", name="孙利强", nameOrig="Sun Liqiang",
         country="中国", age=79, fields=["商业"],
         identity="中国共产党党员，烟台张裕集团有限公司原党委书记、董事长，全国劳动模范，第十届、第十一届全国人大代表。",
         summary="1989 年临危受命执掌百年张裕，主导 A、B 股上市，把民族葡萄酒品牌推向世界。",
         summaryCN="1989 年临危受命执掌陷入低谷的百年张裕，主导 A、B 股上市，带领企业跻身全球第四大葡萄酒企业。",
         bio="孙利强，1947 年 5 月 8 日生于烟台福山，1970 年参加工作，1971 年 12 月加入中国共产党。从福山造纸厂保管员起步，历任福山磷肥厂党委副书记、福山县委副书记、烟台味精厂党委书记兼厂长等职。1989 年百年张裕陷入困境时临危受命，推进内部机制改革，组建专业化销售队伍，扭转亏损局面；1997 年主导推动 B 股上市，2000 年完成 A 股发行，使张裕成为国内葡萄酒行业首家同时拥有 A、B 股的上市公司。任内建设北京、新疆、宁夏等国内八大酒庄，收购海外六大酒庄，推动张裕跻身全球第四大葡萄酒企业。系第十届、第十一届全国人大代表，获全国劳动模范、全国五一劳动奖章等荣誉。2026 年 11 月 25 日因病医治无效在烟台逝世，享年 79 岁。",
         facts=["1947 年 5 月生于烟台福山，1970 年参加工作，1971 年加入中国共产党",
                "1989 年临危受命任张裕董事长，用市场化改革扭转企业亏损",
                "1997 年主导 B 股上市、2000 年完成 A 股发行，张裕成为行业首家 A+B 股上市公司",
                "建成国内八大酒庄、收购海外六大酒庄，推动张裕进入全球第四大葡萄酒企业",
                "2026 年 11 月 25 日因病在烟台逝世，享年 79 岁"],
         obit=None, portrait=None, source="张裕葡萄酒公众号讣告 / 澎湃新闻（2026-11-30）",
         region=None, verified="manual", causeOfDeath="因病医治无效", causeCategory="疾病",
         wikipedia=None,
         identityCN="烟台张裕集团原党委书记、董事长，全国劳动模范",
         identityEn="Former chairman of Yantai Changyu Group and a national model worker"),
]

# ── 双语讣告 ────────────────────────────────────────────────────
NEW_OBITS = {
"20261128-mike-love": dict(
  level="无公开讣告",
  textCN="迈克·洛夫（Mike Love），美国歌手、摇滚名人堂成员，海滩男孩（The Beach Boys）乐队联合创始人与主唱，于 2026 年 11 月 28 日逝世，享年 85 岁。\n\n洛夫 1941 年 3 月 15 日生于洛杉矶，1961 年开始音乐生涯，与表兄弟布赖恩、丹尼斯、卡尔·威尔逊及好友阿尔·贾丁共同组建海滩男孩。他以独特的鼻音男中音主唱录音与舞台演出，歌词围绕冲浪、汽车与爱情，塑造了「加州梦」的流行形象。他与布赖恩·威尔逊合写了 15 首进入美国排行榜 40 强的歌曲，包括《Fun, Fun, Fun》《I Get Around》《Help Me, Rhonda》《California Girls》《Good Vibrations》。1968 年起师从玛哈里希·马赫什·瑜伽学习超觉静坐，1971 年成为教师，相关体验也影响了他后来关于占星、政治与生态的歌词。1988 年海滩男孩入选摇滚名人堂；1998 年卡尔·威尔逊去世后，洛夫获得以乐队名义巡演的独家许可，并继续带领自己的乐队巡演、发行三张个人专辑。\n\n来源：dead-people.com 2026 年 11 月 28 日讣闻。",
  textEn="Mike Love, the American Hall of Fame singer and co-founder and frontman of The Beach Boys, died on November 28, 2026, aged 85.\n\nBorn in Los Angeles on March 15, 1941, Love began his music career in 1961, helping form The Beach Boys with his cousins Brian, Dennis and Carl Wilson and their friend Al Jardine. Known for his nasal baritone, he sang on the group's recordings and usually fronted it on stage. His lyrics drew on surfing, cars and romance, helping shape the popular image of the California Dream. With Brian Wilson he co-wrote 15 songs that reached the U.S. Top 40, including \"Fun, Fun, Fun,\" \"I Get Around,\" \"Help Me, Rhonda,\" \"California Girls\" and \"Good Vibrations.\" He studied Transcendental Meditation under Maharishi Mahesh Yogi from 1968 and became a teacher in 1971, an experience that informed later lyrics on astrology, politics and ecology. The Beach Boys were inducted into the Rock and Roll Hall of Fame in 1988. After Carl Wilson's death in 1998, Love received an exclusive license to tour under the group's name, continuing to tour with his edition of the band and releasing three more solo albums.\n\nSource: dead-people.com obituary, November 28, 2026.",
  source="dead-people.com / mike-love"),
"20261128-miriam-glazer-taasa": dict(
  level="无公开讣告",
  textCN="米里亚姆·格拉泽-塔阿萨（Miriam Glazer-Ta’asa），也门出生的以色列政治家、利库德集团议员，于 2026 年 11 月 28 日逝世，享年 97 岁。\n\n她生于也门胡拜什地区，1934 年随家人移居巴勒斯坦托管地，在特拉维夫内夫·泽德克社区长大，就读于塔尔皮奥特中学，1945 年加入伊尔贡并后来成为军官。以色列建国后在国防军服役。她先后在耶路撒冷希伯来大学取得学士学位、在美国犹太神学院取得硕士学位。1951 至 1980 年任贝尔·雅科夫市约翰娜·雅博廷斯基高中校长，1978 至 1980 年在莱文斯基师范学院任教。1981 至 1988 年作为利库德集团成员当选以色列议会议员，并于 1981 至 1984 年任教育与文化部副部长。\n\n来源：dead-people.com 2026 年 11 月 28 日讣闻。",
  textEn="Miriam Glazer-Ta'asa, a Yemeni-born Israeli politician who represented Likud in the Knesset, died on November 28, 2026, aged 97.\n\nBorn in the Hubaysh District of Yemen, she emigrated with her family to Mandatory Palestine in 1934 and grew up in Tel Aviv's Neve Tzedek neighborhood. She attended the Talpiot Gymnasium, joined the Irgun in 1945 and later became an officer, serving in the Israel Defense Forces after the state's establishment. She earned a bachelor's degree at the Hebrew University of Jerusalem and a master's degree at the Jewish Theological Seminary of America. From 1951 to 1980 she was headteacher of the Johanna Jabotinsky high school in Be'er Ya'akov, and lectured at the Levinsky Teachers' Seminary from 1978 to 1980. Elected to the Knesset as a Likud member, she served from 1981 to 1988 and was Deputy Minister of Education and Culture from 1981 to 1984.\n\nSource: dead-people.com obituary, November 28, 2026.",
  source="dead-people.com / miriam-glazer-taasa"),
"20261129-joe-salvati": dict(
  level="无公开讣告",
  textCN="乔·萨尔瓦蒂（Joe Salvati），美国冤案受害者，于 2026 年 11 月 29 日逝世，享年 94 岁。\n\n1965 年，马萨诸塞州切尔西一名男子爱德华·「泰迪」·迪根在小巷遇害。萨尔瓦蒂因约瑟夫·「野兽」·巴博扎的关键证词，于 1968 年 5 月被判无期徒刑。事发数小时内，联邦调查局波士顿分局致局长胡佛的备忘录就已确认真凶，却未提及萨尔瓦蒂及其同案被告；四人最终因巴博扎的伪证被定罪。1997 年，波士顿记者丹·里亚找到有助于洗清罪名的新证据，萨尔瓦蒂获释。众议院政府改革委员会随后调查检方是否隐瞒证据。2007 年，美国地区法官南希·格特纳向被撤销定罪者判赔 1.02 亿美元，指出联邦调查局探员曾为保护线人而隐瞒信息——其中文森特·「吉米熊」·弗莱米被认定为真正的凶手之一，同时是联邦调查局线人。\n\n来源：dead-people.com 2026 年 11 月 29 日讣闻。",
  textEn="Joe Salvati, an American man wrongfully convicted of murder, died on November 29, 2026, aged 94.\n\nHe was convicted in connection with the 1965 murder of Edward \"Teddy\" Deegan, who was killed in an alley in Chelsea, Massachusetts. Salvati was sentenced to life in prison in May 1968, based in significant part on testimony from Joseph \"The Animal\" Barboza. Within hours of the killing, an FBI Boston field office memo to J. Edgar Hoover identified the actual shooters but did not name Salvati or his co-defendants; the four men were later convicted on Barboza's false testimony. Salvati was released in 1997 after Boston journalist Dan Rea found evidence that helped clear him. The House Committee on Government Reform investigated whether the government had withheld relevant information. In 2007, U.S. District Judge Nancy Gertner awarded $102 million to those whose convictions had been overturned, saying FBI agents had sought to protect informants, including Vincent \"Jimmy the Bear\" Flemmi, identified as one of the actual killers and an FBI informant.\n\nSource: dead-people.com obituary, November 29, 2026.",
  source="dead-people.com / joe-salvati"),
"20261129-betulio-gonzalez": dict(
  level="无公开讣告",
  textCN="贝图利奥·冈萨雷斯（Betulio González），委内瑞拉拳击手、WBC 与 WBA 世界蝇量级冠军，于 2026 年 11 月 29 日逝世，享年 77 岁。\n\n他 1949 年 10 月 24 日生于马拉开波，本名贝图利奥·塞贡多·冈萨雷斯，是委内瑞拉拳坛最杰出的人物之一，被视作国家英雄和该国最伟大的世界冠军。1968 年 4 月 24 日在家乡职业首秀，第三回合击倒埃利奥·蒙萨特；前 10 战全胜，包括 10 回合判定战胜埃文西奥·布鲁吉略斯。1969 年与胡安·何塞·布里苏埃拉战平终结连胜，次月重赛判定取胜。10 月 10 日挑战埃克托·克里奥略，第七回合击倒对手夺得首个委内瑞拉蝇量级冠军头衔。职业生涯共 92 场，一直打到距离委内瑞拉职业拳手 40 岁强制退役年龄只剩 11 个月。\n\n来源：dead-people.com 2026 年 11 月 29 日讣闻。",
  textEn="Betulio González, a Venezuelan boxer who won world flyweight titles under the WBC and WBA, died on November 29, 2026, aged 77.\n\nBorn Betulio Segundo González in Maracaibo on October 24, 1949, he became one of the most prominent figures in Venezuelan boxing, regarded as a national hero and by many as the country's greatest world champion. He made his professional debut in his hometown on April 24, 1968, knocking out Elio Monzat in the third round. He won his first 10 fights, including a 10-round decision over Evencio Bruguillos in Caracas. A draw with Juan José Brizuela in 1969 ended that run, but González won the rematch the following month by decision. On October 10 he challenged Hector Criollo for the Venezuelan flyweight title and claimed his first belt with a seventh-round knockout. His career encompassed 92 bouts, and he continued fighting until just 11 months before Venezuela's mandatory retirement age of 40 for professional fighters.\n\nSource: dead-people.com obituary, November 29, 2026.",
  source="dead-people.com / betulio-gonzalez"),
"20261129-rayapati-sambasiva-rao": dict(
  level="无公开讣告",
  textCN="拉亚帕蒂·桑巴西瓦·拉奥（Rayapati Sambasiva Rao），印度政治家，于 2026 年 11 月 29 日逝世，享年 83 岁。\n\n他 1943 年 6 月 7 日生于安得拉邦贡图尔县翁古图鲁，39 岁时入选联邦院，是当时最年轻的议员之一，此后五度当选人民院议员，代表纳拉萨拉佩特与贡图尔选区，任职于第 11、12、14、15、16 届人民院。地方从政经历包括塔迪孔达村长和潘查亚特协会主席。他在当地完成中学教育，毕业于海得拉巴新科学学院。家中七个孩子里排行最长，父亲文卡塔·兰加·拉奥是农民、湿婆派信徒，母亲西塔拉玛玛是家庭主妇。他受英迪拉·甘地领导下的国民大会党及舅舅、政治家戈吉内尼·卡纳卡亚影响，后为泰卢固之乡党成员。\n\n来源：dead-people.com 2026 年 11 月 29 日讣闻。",
  textEn="Rayapati Sambasiva Rao, an Indian politician who served in Parliament from 1996 to 1999 and again from 2004 to 2019, died on November 29, 2026, aged 83.\n\nBorn on June 7, 1943, in Unguturu, Guntur district, he was elected to the Rajya Sabha at 39, among its youngest members, before winning five terms in the Lok Sabha. He served in the 11th, 12th, 14th, 15th and 16th Lok Sabha, representing the Narasaraopet and Guntur constituencies in Andhra Pradesh. His local public service included roles as sarpanch and president of the Panchayat Samithi in Tadikonda. He completed his secondary education there and graduated from New Science College in Hyderabad. The eldest of seven children, he was inspired by the Indian National Congress under Prime Minister Indira Gandhi and by his maternal uncle, the politician Gogineni Kanakaiah. He was a member of the Telugu Desam Party.\n\nSource: dead-people.com obituary, November 29, 2026.",
  source="dead-people.com / rayapati-sambasiva-rao"),
"20261129-willie-carr": dict(
  level="无公开讣告",
  textCN="威利·卡尔（Willie Carr），苏格兰足球运动员，于 2026 年 11 月 29 日逝世，享年 76 岁。\n\n他本名威廉·麦金南尼·卡尔，1950 年 1 月 6 日生于格拉斯哥，1963 年随家人迁居剑桥并在那里度过青少年时期。他的英格兰足球联赛生涯效力过考文垂城、米尔沃尔和伍尔弗汉普顿流浪者（狼队）；在考文垂期间六次代表苏格兰国家队出战。离开联赛后，他又效力于伍斯特城、威伦霍尔镇、梅德斯通联、斯塔福德流浪者、斯托布里奇等非联赛球队。退役后，他在伯明翰地区担任工程用品公司的销售代表。\n\n来源：dead-people.com 2026 年 11 月 29 日讣闻。",
  textEn="Willie Carr, the Scottish footballer who played for Coventry City and Wolverhampton Wanderers and represented Scotland, died on November 29, 2026, aged 76.\n\nBorn William McInanny Carr in Glasgow on January 6, 1950, he spent part of his teenage years in Cambridge after his family relocated there in 1963. His Football League career included Coventry City, Millwall and Wolverhampton Wanderers. During his time at Coventry he played in six full international matches for Scotland. He later appeared for non-league sides including Worcester City, Willenhall Town, Maidstone United, Stafford Rangers and Stourbridge. Away from football, he became a representative for an engineering supplies firm in the Birmingham area.\n\nSource: dead-people.com obituary, November 29, 2026.",
  source="dead-people.com / willie-carr"),
"20261125-li-chongguang": dict(
  level="官方发布·媒体节选",
  textCN="沉痛悼念李重光同志。我国著名音乐理论家、音乐教育家，中国视唱练耳、乐理学会副会长，我国乐理学科重要奠基人之一，中国音乐学院作曲系视唱练耳教研室教授李重光同志，因病医治无效，于 2026 年 11 月 25 日 15 时 30 分在北京逝世，享年 97 岁。遵照李重光同志本人生前遗愿和家属意愿，丧事一切从简。\n\n李重光，汉族，1929 年生，山东栖霞人。1949 年考入国立北平艺术专科学校音乐系，师从江定仙先生研习作曲，同年随该系并入在天津组建的中央音乐学院。1955 年留校任教，先后面向本科及附中学生开展基本乐理、视唱练耳课程的教学与研究。1984 年调任中国音乐学院附中校长，1987 年转入作曲系任教，1994 年退休。\n\n1962 年，他编撰的教材由人民音乐出版社出版，定名《音乐理论基础》，是新中国首部系统讲授基础音乐理论的重要教材，半个世纪以来兼具权威性与普及性，是我国重印、发行量最大的乐理教材。《基本乐理简明教程》自上世纪 90 年代起便是国内乐理教学核心教材，先后重印 40 余次、印数 40 余万册，被誉为音乐人的「新华字典」，2021 年荣获首届全国教材建设奖一等奖。先生创作歌曲、器乐曲 140 余首，发表文章数十篇，出版教材、著作 20 余部。曾获 1989 年北京市普通高等学校优秀教学成果奖、2013 年第九届中国音乐金钟奖终身成就奖。\n\n李重光先生实现了西方乐理知识体系由「译介引进」到「本土化教材定型」的关键跨越，并为中国传统乐理纳入现代音乐教学体系开拓空间。先生虽逝，风范长存！\n\n来源：中国音乐学院讣告（2026 年 11 月 29 日），腾讯新闻、澎湃新闻转载。",
  textEn="China Conservatory of Music announces with deep sorrow the passing of Professor Li Chongguang, a renowned Chinese music theorist and educator, vice-chairman of China's solfeggio and music theory association, one of the key founders of music theory as a discipline in China, and professor in the Composition Department's solfeggio teaching and research section. He died in Beijing at 15:30 on November 25, 2026, after illness, aged 97. In keeping with his own wishes and those of his family, funeral arrangements were kept simple.\n\nBorn in 1929 in Qixia, Shandong Province, Li entered the music department of the National Beiping Art School in 1949 to study composition under Jiang Dingxian. That year the department was merged into the Central Conservatory of Music then being established in Tianjin. He stayed on as a teacher in 1955, teaching and researching basic music theory and solfeggio for undergraduates and affiliated school students. In 1984 he became principal of the China Conservatory's affiliated middle school, returned to the Composition Department in 1987, and retired in 1994.\n\nHis music theory textbook, published by the People's Music Publishing House in 1962 under the title Foundations of Music Theory, was the first systematic textbook on basic music theory in New China and became the country's most widely reprinted and distributed work of its kind. A Concise Course in Basic Music Theory remained a core teaching text from the 1990s, with more than 40 reprints and over 400,000 copies in circulation; it was hailed as the \"dictionary of musicians\" and won first prize at the first National Outstanding Teaching Materials Awards in 2021. He composed more than 140 songs and instrumental works, published dozens of articles and more than 20 textbooks and books, and received the Lifetime Achievement Award of the ninth China Music Golden Bell Awards in 2013.\n\nLi accomplished the crucial transition of Western music theory in China from translated introduction to a localized, established textbook system, and opened space for incorporating Chinese traditional music theory into modern music education. Though he is gone, his example endures.\n\nSource: China Conservatory of Music obituary, November 29, 2026; reprinted by Tencent News and The Paper.",
  source="中国音乐学院讣告（2026-11-29）/ 腾讯新闻、澎湃新闻"),
"20261128-lin-gang": dict(
  level="官方发布·媒体节选",
  textCN="讣告：中央美术学院教授，著名油画家、美术教育家，中共党员，林岗先生，于 2026 年 11 月 28 日 12 时 27 分在北京安详辞世，享年 102 岁。告别仪式定于 12 月 2 日上午 9 时在北京八宝山殡仪馆兰厅举行。特此哀告。\n\n林岗，1924 年生于山东宁津，中央美术学院油画系教授、中国美术家协会会员，历任油画系第二工作室、第四工作室主任。1947 年入华北联合大学文艺学院美术系学习；1949 年随华北大学与北平艺专合并成立中央美术学院，任研究部干事；1951 年为中央美术学院研究生，兼任助教；1954 年至 1960 年赴苏联列宁格勒列宾美术学院油画系约干松画室学习，毕业获艺术家称号；1964 年任油画系第二工作室主任，1985 年参与创建第四工作室并出任主任。\n\n林岗先生既是新中国成长起来的第一代油画家，也是新中国油画教育的先锋和标志性人物。他的艺术之路从上世纪 50 年代初的新年画、连环画起步，《群英会上的赵桂兰》曾获全国年画一等奖，《新儿女英雄传》等作品影响广泛。1960、70 年代，他投身革命历史题材创作，《东渡》《万里征途诗不尽》《峥嵘岁月》《路》等作品在以真诚信仰描绘宏大主题的同时，具有个人抒情诗意的风格，表现出深沉悲悯的情怀。80 年代起，他不囿于既往的成就，一次次突破自我，从表现性的形式尝试直到 90 年代全面的抽象绘画探索，是中国美术界较早进入抽象领域的艺术家之一。\n\n1999 年获俄罗斯文化部授予的普希金勋章，并被聘为俄罗斯圣彼得堡列宾美术学院名誉教授；2014 年获第十一届造型表演艺术成就奖；2018 年获首批「中央美术学院杰出教授」称号。\n\n来源：中央美术学院讣告（2026 年 11 月 29 日），腾讯新闻转载。",
  textEn="Obituary: Professor Lin Gang, a renowned oil painter and art educator at the Central Academy of Fine Arts and a member of the Communist Party of China, passed away peacefully in Beijing at 12:27 on November 28, 2026, aged 102. The farewell ceremony will be held at 9 a.m. on December 2 in the Lan Hall of the Babaoshan Funeral Home.\n\nBorn in Ningjin, Shandong Province, in 1924, Lin was a professor in the Oil Painting Department of the Central Academy of Fine Arts and a member of the China Artists Association. He headed both the department's Second and Fourth Studios. He studied at the North China United University's School of Literature and Art from 1947; in 1949, when North China University merged with the Beiping Art School to form the Central Academy of Fine Arts, he became a research officer. In 1951 he was a graduate student and part-time teaching assistant there. From 1954 to 1960 he studied in the Yoganson studio of the Oil Painting Department at the Repin Institute of Arts in Leningrad, graduating with the title of artist. In 1964 he became head of the Second Studio, and in 1985 helped establish and then headed the Fourth Studio.\n\nLin belonged to the first generation of oil painters to grow up in New China and was a pioneering, emblematic figure in oil painting education. His artistic path began with New Year prints and picture stories in the early 1950s; Zhao Guilan at the Heroes' Meeting won a national first prize for New Year prints, while works such as The New Children and Heroes were widely influential. In the 1960s and 1970s he turned to revolutionary historical subjects, including Crossing the East and The Long March Is Not the End of the Poem, infusing grand themes with personal lyricism and deep compassion. From the 1980s he kept breaking with his own achievements, moving from expressive formal experiments to a full exploration of abstraction in the 1990s, making him one of the earliest Chinese artists to enter the abstract field.\n\nHe received the Pushkin Medal from Russia's Ministry of Culture in 1999, was named an honorary professor of the Repin Institute in St. Petersburg, won the 11th Achievement Award in Plastic and Performing Arts in 2014, and was among the first to be named a Distinguished Professor of the Central Academy of Fine Arts in 2018.\n\nSource: Central Academy of Fine Arts obituary, November 29, 2026; reprinted by Tencent News.",
  source="中央美术学院讣告（2026-11-29）/ 腾讯新闻"),
"20261125-sun-liqiang": dict(
  level="官方发布·媒体节选",
  textCN="据「张裕葡萄酒」微信公众号发布的讣告：2026 年 11 月 25 日，中国共产党党员，烟台张裕集团有限公司原党委书记、董事长孙利强同志，因病医治无效，在烟台与世长辞，享年 79 岁。11 月 27 日，孙利强告别仪式在烟台市福山殡仪馆松柏厅举行。\n\n孙利强 1947 年 5 月 8 日出生于烟台福山，1970 年参加工作，1971 年 12 月加入中国共产党，系第十届、第十一届全国人大代表，先后荣获全国劳动模范、全国五一劳动奖章等荣誉。他从福山造纸厂保管员岗位起步，历经多个岗位磨砺，曾任福山磷肥厂党委副书记、福山县委副书记、烟台味精厂党委书记兼厂长等职。\n\n1989 年，百年张裕经营陷入困境，6 条生产线停了 4 条，成品积压 7000 多吨，年底亏损 400 多万元。孙利强临危受命，坚持以市场为导向推进内部机制改革，组建专业化销售队伍，重构市场营销体系，一举扭转亏损局面。他积极争取自营进出口权，1997 年主导推动 B 股上市，2000 年完成 A 股发行，使张裕成为国内葡萄酒行业首家同时拥有 A、B 股的上市公司。\n\n担任董事长二十余年间，他一手抓技术改造，一手布局产业版图，领导建成北京、新疆、宁夏、陕西、辽宁、烟台等国内八大酒庄，收购海外六大酒庄，推动张裕跻身全球第四大葡萄酒企业，把百年民族品牌推向世界舞台。张裕评价其为「带领百年张裕走出低谷、走向世界的卓越领路人」。\n\n来源：张裕葡萄酒公众号讣告；澎湃新闻 2026 年 11 月 30 日报道。",
  textEn="According to the obituary published on the \"Changyu Wine\" WeChat account: Sun Liqiang, a member of the Communist Party of China and former Party secretary and chairman of Yantai Changyu Group, died in Yantai on November 25, 2026, after illness, aged 79. The farewell ceremony was held on November 27 at the Songbai Hall of the Fushan Funeral Home in Yantai.\n\nSun was born on May 8, 1947, in Fushan, Yantai. He began work in 1970 and joined the Communist Party in December 1971. A delegate to the 10th and 11th National People's Congresses, he was named a national model worker and received the National May 1 Labor Medal. He started as a storekeeper at the Fushan Paper Mill and held a series of posts, including deputy Party secretary of the Fushan Phosphate Fertilizer Factory, deputy secretary of the Fushan County Party Committee, and Party secretary and director of the Yantai Monosodium Glutamate Factory.\n\nIn 1989 the century-old Changyu was in deep trouble: four of its six production lines were idle, over 7,000 tons of finished goods were stockpiled, and losses exceeded four million yuan by year's end. Sun took charge at that critical moment, pushing market-oriented internal reforms, building a professional sales force and reshaping the marketing system, which reversed the losses. He secured self-managed import and export rights, led the B-share listing in 1997 and the A-share issuance in 2000, making Changyu the first wine company in China listed with both A and B shares.\n\nOver more than two decades as chairman, he combined technical upgrading with industrial expansion, building eight domestic chateaus in Beijing, Xinjiang, Ningxia, Shaanxi, Liaoning and Yantai, acquiring six overseas chateaus and lifting Changyu into the world's fourth-largest wine enterprise. Changyu described him as \"an outstanding leader who guided the century-old brand out of hardship and onto the world stage.\"\n\nSource: Changyu Wine official WeChat obituary; reported by The Paper, November 30, 2026.",
  source="张裕葡萄酒公众号讣告 / 澎湃新闻（2026-11-30）"),
}


def load_year():
    t = YEAR.read_text(encoding="utf-8")
    return json.loads(t[t.find("["):t.rfind("]") + 1])


def save_year(rows):
    header = ("// 2026 年逝世人物（已合并线上精选表完整字段，2026-11-30 增量更新；"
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
    if not added:
        print("没有需要新增的人物记录")
    else:
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-recent-{stamp}.js")
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        save_year(rows)

    obits = load_obits()
    added_obits = [k for k, v in NEW_OBITS.items() if k not in obits]
    for k in added_obits:
        v = dict(NEW_OBITS[k])
        v["text"] = v["textCN"]
        obits[k] = v
        print("新增讣告:", k)
    if added_obits:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-recent-{stamp}")
        save_obits(obits)

    assert all(v.get("textCN") and v.get("textEn") and v.get("text")
               for v in load_obits().values()), "讣告字段不完整"
    print(f"完成：人物 +{len(added)}，讣告 +{len(added_obits)}；备份戳 {stamp}")


if __name__ == "__main__":
    main()
