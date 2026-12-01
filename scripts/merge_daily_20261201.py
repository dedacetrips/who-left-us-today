#!/usr/bin/env python3
"""补录 12/1 新发布的逝世人物与双语讣告。

新增：
- 刘世德：中国社科院荣誉学部委员、古典文学专家，12/1 北京逝世，官方讣告（澎湃/腾讯）。
- Vladimir Sangi：俄罗斯尼夫赫作家、政论家，12/1 逝世（dead-people.com）。
- Abhijit Gangopadhyay：印度政治家、法学家、国会议员，12/1 逝世（dead-people.com）。
- N. Prabhakaran：印度马拉雅拉姆语作家，11/30 逝世（dead-people.com）。
- Jamar Cain：美式橄榄球球员、教练，11/30 逝世（dead-people.com）。
- Paul McGuinness：爱尔兰经纪人，U2 长期经纪人，11/30 逝世（dead-people.com）。
- Ondřej Weissmann：捷克冰球运动员、教练，11/30 逝世（dead-people.com）。
- Kim Byong-Joon：韩国政治家、前教育部长，11/30 逝世（dead-people.com）。
- Vijaya Rajadhyaksha：印度马拉地语作家，11/30 逝世（dead-people.com）。
- Chris Haiveta：巴布亚新几内亚政治家，11/30 逝世（dead-people.com）。
- Haloti Ngata：美式橄榄球运动员，11/30 逝世（dead-people.com）。

去重：id + 姓名/日期；写前备份 archive-data/2026.js 与 data/obits.js。
讣告：text（中文原文，兼容主站）/ textCN / textEn（英文）。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
TRANS = ROOT / "data" / "obits_en_translations.json"

NEW = [
    dict(id="20261201-liu-shi-de", date="2026-12-01", name="刘世德", nameOrig="Liu Shide",
         country="中国", age=94, fields=["社科", "文艺"],
         identity="中国社会科学院荣誉学部委员、文学研究所研究员、博士生导师。",
         summary="一生致力于中国古代小说与戏曲研究，中国三国演义学会原会长、中国红楼梦学会原副会长。",
         summaryCN="从清华到北大、扎根社科院文学所半个世纪，中国古代小说版本学与明清文学研究的代表性学者。",
         bio="刘世德，男，1932 年 12 月生，汉族，原籍山西临汾，生于北京，长于上海，九三学社社员。1951 年 9 月考入清华大学中文系，1952 年院系调整并入北京大学中文系，1955 年毕业；同年分配至中国科学院文学研究所工作，后任中国社会科学院文学研究所研究员、中国社会科学院研究生院教授、博士生导师。他还兼职担任中国艺术研究院红楼梦研究所研究员，华侨大学、湖北大学教授，丽水学院首席教授；社会职务包括中国古代文学学会副会长、中国三国演义学会会长、中国红楼梦学会副会长、中国水浒学会副会长、中国戏曲学会常务理事，《文学遗产》《红楼梦学刊》编委。刘世德从事文学研究，主攻中国古代文学，学术专长是古代小说、戏曲研究，在学术界提出创立中国古代小说版本学的构想，著有《红楼梦版本探微》《曹雪芹祖籍辨证》等。2006 年当选为中国社会科学院荣誉学部委员。2026 年 12 月 1 日因病医治无效在北京医院逝世，享年 94 岁。",
         facts=["1932 年 12 月生，原籍山西临汾，生于北京，长于上海，九三学社社员",
                "1951 年考入清华大学中文系，1952 年并入北京大学中文系，1955 年毕业",
                "1955 年起任职中国科学院文学研究所（今中国社科院文学所），任研究员、博导",
                "中国三国演义学会原会长、中国红楼梦学会原副会长，2006 年当选社科院荣誉学部委员",
                "主攻古代小说与戏曲研究，提出创立中国古代小说版本学构想，著有《红楼梦版本探微》",
                "2026 年 12 月 1 日在北京医院逝世，享年 94 岁"],
         obit=None, portrait=None,
         source="澎湃新闻 / 腾讯新闻（2026-12-01）",
         region=None, verified="manual",
         causeOfDeath=None, causeCategory=None, wikipedia="https://baike.baidu.com/item/刘世德/65522",
         identityCN="中国古典文学研究专家、中国社会科学院荣誉学部委员",
         identityEn="Chinese classical literature scholar, honorary academician of the Chinese Academy of Social Sciences"),
    dict(id="20261201-vladimir-sangi", date="2026-12-01", name="Vladimir Sangi", nameOrig="Vladimir Sangi",
         country="俄罗斯", age=91, fields=["文艺"],
         identity="尼夫赫族作家、政论家，用尼夫赫语与俄语写作。",
         summary="苏联作家协会成员、俄罗斯作家协会主席，长期为萨哈林岛原住民权益与文化发声。",
         bio="Vladimir Sangi, a Nivkh writer and publicist who wrote in Nivkh and Russian, died December 1, 2026, aged 91. He was born in 1935 in the nomadic settlement of Nabil, now a village in Sakhalin Oblast. Sangi graduated from Herzen University in 1959 and joined the Union of Soviet Writers in 1962. He completed advanced literary courses in 1965 and joined the Communist Party of the Soviet Union in 1967. After settling in Moscow in the mid-1960s, he became chairman of the Union of Russian Writers in 1975. Following perestroika, he returned to Sakhalin, where in 1993 he was elected chief of the tribes of eastern Sakhalin and the Tym River basin. He was also a member of the International League for Human Rights under the United Nations Economic and Social Council. His honors included the Order of the Badge of Honour, the Order of Friendship and the Order For Merit in Culture and Art, as well as the Jubilee Medal for the 100th anniversary of Lenin's birth.",
         facts=["1935 年生于萨哈林州纳比尔（原游牧聚落），尼夫赫族",
                "1959 年毕业于赫尔岑大学，1962 年加入苏联作家协会",
                "1975 年任俄罗斯作家协会主席，1993 年当选萨哈林东部与特米河流域部落首领",
                "联合国经社理事会国际人权联盟成员",
                "获荣誉勋章、友谊勋章、文化艺术功勋勋章等"],
         obit=None, portrait=None, source="dead-people.com（2026-12-01）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="俄罗斯尼夫赫族作家、政论家",
         identityEn="Nivkh writer and publicist in Russia"),
    dict(id="20261201-abhijit-gangopadhyay", date="2026-12-01", name="Abhijit Gangopadhyay", nameOrig="Abhijit Gangopadhyay",
         country="印度", age=64, fields=["军政"],
         identity="印度政治家、法学家，2024 年起任国会议员，曾任加尔各答高等法院法官。",
         summary="早年投身孟加拉戏剧，后半生横跨司法与议会政治，2024 年当选国会议员。",
         bio="Abhijit Gangopadhyay, an Indian politician and jurist who served as a member of Parliament from 2024, died on December 1, 2026, aged 64. He also served as a judge of the Calcutta High Court. Born in Kolkata on August 20, 1962, he attended Mitra Institution (Main), completing his schooling there in 1979, and later studied law at Hazra Law College. His career spanned the judiciary and parliamentary politics. He was born to Gobindo Ganguly and Shovana Ganguly, and was also known as Abhijit Ganguly. His biography records an involvement in Bengali theatre during his college years: he acted with the theatre group Amitra Chanda and last appeared in a play in 1986.",
         facts=["1962 年 8 月 20 日生于加尔各答，1979 年完成中学学业",
                "在 Hazra Law College 学习法律",
                "曾任加尔各答高等法院法官",
                "2024 年起任印度国会议员",
                "大学时期参与孟加拉戏剧，1986 年最后一次登台演出"],
         obit=None, portrait=None, source="dead-people.com（2026-12-01）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="印度政治家、法学家、前加尔各答高等法院法官",
         identityEn="Indian politician and jurist, former judge of the Calcutta High Court"),
    dict(id="20261130-n-prabhakaran", date="2026-11-30", name="N. Prabhakaran", nameOrig="N. Prabhakaran",
         country="印度", age=73, fields=["文艺"],
         identity="印度马拉雅拉姆语作家，兼编辑、专栏作者与教育工作者。",
         summary="创作涵盖小说、诗歌、戏剧与文学批评，2022 年获喀拉拉邦文学学院院士称号。",
         bio="N. Prabhakaran, an Indian writer known for his work in Malayalam, died November 30, 2026, aged 73. His writing ranged across short stories, novels, novellas, poetry, plays, essays, travelogues, screenplays and literary criticism; he also worked as an editor, columnist and educator. Born in Parassinikkadavu, in Kerala's Kannur district, on December 30, 1952, he was the eldest of five children of N. Kunhambu and A. Kalliani. He spent his childhood in Madayi, attending Madayi L.P. School and Government High School, before studying at Payyannur College and Government Brennen College in Thalassery. He later served as a lecturer in the Malayalam department of Lekshmipuram College of Arts and Science. Prabhakaran began writing in 1966 and established himself with the short story \"Ottayante Pappan,\" published in 1971, which won first prize in a college-student short-story competition organized by the Malayalam weekly Mathrubhumi Azhchappathippu for its Vishu special issue. His contributions were recognized with the 2022 Kerala Sahitya Akademi Fellowship.",
         facts=["1952 年 12 月 30 日生于喀拉拉邦坎努尔县，五兄妹中的长子",
                "就读于 Payyannur College 与塔拉塞里 Government Brennen College",
                "曾任 Lekshmipuram 文理学院马拉雅拉姆语系讲师",
                "1966 年开始写作，1971 年以短篇《Ottayante Pappan》成名",
                "2022 年获喀拉拉邦文学学院院士（Fellowship）"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="印度马拉雅拉姆语作家、教育家",
         identityEn="Indian Malayalam-language writer and educator"),
    dict(id="20261130-jamar-cain", date="2026-11-30", name="Jamar Cain", nameOrig="Jamar Cain",
         country="美国", age=46, fields=["体育"],
         identity="美式橄榄球运动员、教练，曾任丹佛野马队防守线教练。",
         summary="从职业球员转型防守线教练，2023 年起执教 NFL 丹佛野马队直至去世。",
         bio="Jamar Cain, an American football player and coach who served as a defensive line coach and Denver Broncos assistant, died November 30, 2026, aged 46. Born in Sacramento on October 1, 1980, he attended Sacramento City College and New Mexico State University. Cain played professional football and later coached defensive lines for various college football programs. In 2023, he joined the Broncos as an assistant coach, serving with the NFL team until his death. Cain was the uncle of Omarr Norman-Lott, a defensive tackle for the Kansas City Chiefs. He was married to DeCarla, and they had two children.",
         facts=["1980 年 10 月 1 日生于萨克拉门托",
                "就读于萨克拉门托城市学院与新墨西哥州立大学",
                "球员生涯后转任多所大学防守线教练",
                "2023 年起任 NFL 丹佛野马队助理教练直至去世",
                "妻子 DeCarla，育有两个孩子"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="美国美式橄榄球运动员、教练",
         identityEn="American football player and coach"),
    dict(id="20261130-paul-mcguinness", date="2026-11-30", name="Paul McGuinness", nameOrig="Paul McGuinness",
         country="爱尔兰", age=75, fields=["商业", "文艺"],
         identity="爱尔兰艺人经纪人，1978 至 2013 年担任 U2 乐队经纪人。",
         summary="创办 Principle Management，与 U2 合作长达 35 年，兼音乐出版人、唱片与电影制作人。",
         bio="Paul McGuinness, the Irish talent manager who managed U2 from 1978 to 2013, died on November 30, 2026, aged 75. He was born in Rinteln, West Germany, at a British military hospital where his father was serving with the Royal Air Force. His father, Philip McGuinness, was from Liverpool, and his mother, Sheila, was a schoolteacher from County Kerry; he had two siblings. He attended Clongowes Wood College, a Jesuit boarding school in Ireland, then enrolled at Trinity College Dublin, where he directed plays, edited the magazine T.C.D. Miscellany and promoted gigs, before leaving without a degree. McGuinness began his management career in 1978, founding Principle Management Limited, a Dublin-based company for managing popular music acts. His work with U2 became the defining long-term association of his career, spanning 35 years. Alongside management, his professional roles included music publisher, record producer and film producer. He received the Ambassador of Conscience Award.",
         facts=["生于西德林特尔恩的英军医院，父亲为英国皇家空军军官",
                "就读爱尔兰 Clongowes Wood College 与都柏林圣三一学院",
                "1978 年创办 Principle Management Limited",
                "1978—2013 年担任 U2 乐队经纪人，合作长达 35 年",
                "兼任音乐出版人、唱片与电影制作人，获良心大使奖"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="爱尔兰艺人经纪人，U2 乐队前经纪人",
         identityEn="Irish talent manager, former manager of U2"),
    dict(id="20261130-ondrej-weissmann", date="2026-11-30", name="Ondřej Weissmann", nameOrig="Ondřej Weissmann",
         country="捷克", age=76, fields=["体育"],
         identity="捷克冰球运动员、教练，长期效力于 TJ Litvínov。",
         summary="在捷克超级联赛征战 14 个赛季，后任捷克国家男子冰球队助理教练。",
         bio="Ondřej Weissmann, a Czech ice hockey player and coach associated with TJ Litvínov, died on November 30, 2026, aged 76. Born in Duchcov on October 28, 1959, he was a Czechoslovak ice hockey player whose professional playing career included 14 seasons in the Czech Extraliga. That extended run formed the playing chapter of a career that later also took him into coaching. Weissmann served as an assistant coach with the Czech Republic men's national ice hockey team. His life and career began in Czechoslovakia and continued in Czech hockey, across professional play and coaching.",
         facts=["1959 年 10 月 28 日生于杜赫佐夫（原捷克斯洛伐克）",
                "在捷克超级联赛效力 14 个赛季",
                "长期效力于 TJ Litvínov",
                "曾任捷克国家男子冰球队助理教练"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="捷克冰球运动员、教练",
         identityEn="Czech ice hockey player and coach"),
    dict(id="20261130-kim-byong-joon", date="2026-11-30", name="Kim Byong-Joon", nameOrig="Kim Byong-Joon",
         country="韩国", age=72, fields=["军政"],
         identity="韩国政治家、前副总理兼教育部长官。",
         summary="曾任韩国副总理兼教育人力资源开发部长官，2016 年一度被提名为国务总理后撤回。",
         bio="Kim Byong-Joon, a South Korean politician and former minister of education, died on November 30, 2026, aged 72. Born on March 26, 1954, in Goryeong, North Gyeongsang Province, he pursued his education in South Korea and the United States. He earned a bachelor's degree from Yeungnam University in 1976 and a master's degree from Hankuk University of Foreign Studies in 1979, then received a doctorate from the University of Delaware in 1984. His affiliations included Kookmin University. In public service, Kim served as Deputy Prime Minister and Minister of Education and Human Resources Development, and held senior posts at the Presidential Office of National Policies. In November 2016, President Park Geun-hye designated him as South Korea's prime minister on November 2, but withdrew the designation on November 8. He died in Gangnam, Seoul, on November 30, 2026.",
         facts=["1954 年 3 月 26 日生于庆尚北道高灵",
                "1976 年延南大学学士，1979 年韩国外国语大学硕士，1984 年美国特拉华大学博士",
                "曾任副总理兼教育人力资源开发部长官",
                "曾任总统府国家政策企划首席秘书官",
                "2016 年 11 月被提名为国务总理，六天后撤回",
                "2026 年 11 月 30 日在首尔江南逝世"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="韩国政治家、前副总理兼教育部长官",
         identityEn="South Korean politician, former deputy prime minister and education minister"),
    dict(id="20261130-vijaya-rajadhyaksha", date="2026-11-30", name="Vijaya Rajadhyaksha", nameOrig="Vijaya Rajadhyaksha",
         country="印度", age=93, fields=["文艺", "社科"],
         identity="印度马拉地语作家、学者，孟买大学博士。",
         summary="毕生研究与教授马拉地文学，曾任 SNDT 女子大学马拉地语系主任，获印度文学学院奖。",
         bio="Vijaya Rajadhyaksha, an Indian writer, died November 30, 2026, aged 93. Born in 1933, she was a Marathi writer from Maharashtra, and her education and professional life were closely tied to the study and teaching of Marathi literature. She studied at Rajaram College in Kolhapur, then earned a doctorate from Mumbai University. Her academic career included a teaching post at Elphinstone College, affiliated with Mumbai University, where she taught Marathi literature. She later served as head of the Marathi department at SNDT Women's University in Mumbai. Rajadhyaksha received the Sahitya Akademi Award. Her books included Anvayartha (2000), The Song of Life and Other Stories (2020), and Om Shanti (2022).",
         facts=["1933 年生于马哈拉施特拉邦，马拉地语作家",
                "就读于科尔哈普尔 Rajaram College，获孟买大学博士学位",
                "曾任孟买大学附属埃尔芬斯通学院马拉地文学教师",
                "曾任孟买 SNDT 女子大学马拉地语系主任",
                "获印度文学学院奖（Sahitya Akademi Award）",
                "著有《Anvayartha》《The Song of Life and Other Stories》《Om Shanti》"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="印度马拉地语作家、学者",
         identityEn="Indian Marathi-language writer and scholar"),
    dict(id="20261130-chris-haiveta", date="2026-11-30", name="Chris Haiveta", nameOrig="Chris Haiveta",
         country="巴布亚新几内亚", age=67, fields=["军政"],
         identity="巴布亚新几内亚政治家，潘古党党首、国会议员。",
         summary="历任副总理、反对党领袖、财政部长与海湾省省长，1997 年桑德莱恩事件中辞职。",
         bio="Chris Haiveta, a Papua New Guinean politician, died November 30, 2026, aged 67. Also known as Christopher Seseve Haiveta, he was head of the Pangu Party of Papua New Guinea and a member of the National Parliament. His public career included senior roles in the national government as well as repeated service as governor of Gulf Province. In 1993, he was named deputy prime minister. From August 1993 through September 1994, he served as leader of the opposition. He later served as minister of finance in the government of Julius Chan from 1994 to 1997. Haiveta and Chan resigned in 1997 during the Sandline Affair. Soon afterward, Haiveta briefly held the foreign affairs portfolio. That year, he became governor of Gulf Province for the first time; he lost the governorship in 1998, returned to it in 2002, and left the provincial office after the July 2007 election.",
         facts=["巴布亚新几内亚潘古党党首、国会议员",
                "1993 年任副总理，1993—1994 年任反对党领袖",
                "1994—1997 年任财政部长",
                "1997 年桑德莱恩事件中随朱利叶斯·陈辞职，后短暂任外交部长",
                "三度出任海湾省省长，2007 年 7 月落选离任"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="巴布亚新几内亚政治家、潘古党党首",
         identityEn="Papua New Guinean politician, leader of the Pangu Party"),
    dict(id="20261130-haloti-ngata", date="2026-11-30", name="Haloti Ngata", nameOrig="Haloti Ngata",
         country="美国", age=42, fields=["体育"],
         identity="美式橄榄球运动员，NFL 防守截锋，2025 年入选大学橄榄球名人堂。",
         summary="2006 年首轮被巴尔的摩乌鸦队选中，13 个赛季五进职业碗，汤加裔。",
         bio="Haloti Ngata, the American football player who played defensive tackle in the NFL, died November 30, 2026, aged 42. Born Etuini Haloti Ngata in Inglewood, California, he attended Highland High School in Salt Lake City, where he was a three-year starter on the defensive line. As a senior, he recorded more than 200 tackles and helped lead the team to the state quarterfinals. Ngata went on to play college football for Oregon, earning consensus All-American honors. The Baltimore Ravens selected him in the first round of the 2006 NFL draft, launching a 13-season career. He spent nine seasons with Baltimore and was voted to five Pro Bowls. Before the 2015 season, the Ravens traded him to the Detroit Lions. Ngata later played one season with the Philadelphia Eagles in 2018 before retiring. His career was recognized in 2025, when he was inducted into the College Football Hall of Fame. Ngata was of Tongan ancestry.",
         facts=["生于加州英格尔伍德，汤加裔",
                "盐湖城 Highland 高中防守线三年首发，高年级逾 200 次擒抱",
                "俄勒冈大学效力，获一致公认全美最佳阵容",
                "2006 年 NFL 选秀首轮被巴尔的摩乌鸦队选中",
                "乌鸦队九季、五进职业碗，后效力雄狮队与老鹰队，共 13 季",
                "2025 年入选大学橄榄球名人堂"],
         obit=None, portrait=None, source="dead-people.com（2026-11-30）",
         region=None, verified="auto", causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="美国美式橄榄球运动员、前 NFL 防守截锋",
         identityEn="American football player, former NFL defensive tackle"),
]

NEW_OBITS = {
"20261201-liu-shi-de": dict(
  level="官方发布·媒体节选",
  textCN="中国社会科学院荣誉学部委员、文学研究所研究员、博士生导师，中国三国演义学会原会长、中国红楼梦学会原副会长刘世德同志，因病医治无效，于 2026 年 12 月 1 日在北京医院逝世，享年 94 岁。\n\n刘世德，男，1932 年 12 月生，汉族，原籍山西临汾，生于北京，长于上海，九三学社社员。1951 年 9 月考入清华大学中文系，1952 年院系调整并入北京大学中文系，于 1955 年毕业。同年，他分配至中国科学院文学研究所工作，后任中国社会科学院文学研究所研究员、中国社会科学院研究生院教授、博士生导师。\n\n刘世德还兼职担任中国艺术研究院红楼梦研究所研究员，华侨大学、湖北大学教授，丽水学院首席教授。他的社会职务包括：中国古代文学学会副会长，中国三国演义学会会长，中国红楼梦学会副会长，中国水浒学会副会长，中国戏曲学会常务理事，中国古代戏曲学会常务理事，《文学遗产》《红楼梦学刊》编委。\n\n刘世德从事文学研究，主攻中国古代文学，学术专长是古代小说、戏曲研究。他在学术界提出创立中国古代小说版本学的构想，著有《红楼梦版本探微》《曹雪芹祖籍辨证》等，2006 年当选为中国社会科学院荣誉学部委员。\n\n来源：澎湃新闻、腾讯新闻（2026 年 12 月 1 日）。",
  textEn="Liu Shide, honorary academician of the Chinese Academy of Social Sciences, researcher and doctoral supervisor at its Institute of Literature, former president of the Chinese Association for the Study of \"Romance of the Three Kingdoms\" and former vice president of the Chinese Association for the Study of \"Dream of the Red Chamber,\" died of illness at Beijing Hospital on December 1, 2026, aged 94.\n\nLiu Shide was born in December 1932 into a Han Chinese family originally from Linfen, Shanxi Province; he was born in Beijing and raised in Shanghai, and was a member of the Jiusan Society. In September 1951 he entered the Chinese Department of Tsinghua University, which merged into the Chinese Department of Peking University during the 1952 reorganization, and graduated in 1955. That same year he was assigned to the Institute of Literature of the Chinese Academy of Sciences, later serving as researcher at the Institute of Literature of the Chinese Academy of Social Sciences, professor at its Graduate School and doctoral supervisor.\n\nHe also held concurrent posts as researcher at the Institute for the Study of \"Dream of the Red Chamber\" of the Chinese Academy of Arts, professor at Huaqiao University and Hubei University, and chief professor at Lishui University. His professional roles included vice president of the Chinese Association for Ancient Literature, president of the Association for the Study of \"Romance of the Three Kingdoms,\" vice president of the associations for \"Dream of the Red Chamber\" and \"Water Margin,\" standing council member of the Chinese and Ancient Drama associations, and editorial board member of Literary Heritage and the Journal of \"Dream of the Red Chamber\" Studies.\n\nLiu devoted his research to ancient Chinese literature, specializing in classical fiction and drama. He proposed the establishment of a textual scholarship of ancient Chinese fiction and authored works including An Inquiry into the Editions of \"Dream of the Red Chamber\" and A Study of Cao Xueqin's Ancestral Home. In 2006 he was elected an honorary academician of the Chinese Academy of Social Sciences.\n\nSource: The Paper and Tencent News, December 1, 2026.",
  source="澎湃新闻 / 腾讯新闻（2026-12-01）"),
"20261201-vladimir-sangi": dict(
  level="数据源·生平整理",
  textCN="弗拉基米尔·桑吉（Vladimir Sangi），尼夫赫族作家、政论家，用尼夫赫语与俄语写作，于 2026 年 12 月 1 日逝世，享年 91 岁。\n\n他 1935 年生于萨哈林州一个名叫纳比尔的游牧聚落（今为村庄），1959 年毕业于赫尔岑大学，1962 年加入苏联作家协会，1965 年完成高等文学课程，1967 年加入苏联共产党。1960 年代中期定居莫斯科后，他于 1975 年出任俄罗斯作家协会主席。\n\n改革时期后，他回到萨哈林岛，1993 年当选萨哈林东部及特米河流域各部落的首领。他还是联合国经济及社会理事会下属国际人权联盟的成员。他先后获荣誉勋章、友谊勋章、文化艺术功勋勋章，以及纪念列宁诞辰 100 周年的纪念奖章。\n\n桑吉的一生把尼夫赫语与俄语的文学创作、作家组织工作，以及他出生地萨哈林岛原住民社群的事务紧密连在一起。\n\n来源：dead-people.com，2026 年 12 月 1 日。",
  textEn="Vladimir Sangi, a Nivkh writer and publicist who wrote in Nivkh and Russian, died on December 1, 2026, aged 91. He was born in 1935 in the nomadic settlement of Nabil, now a village in Sakhalin Oblast. Sangi graduated from Herzen University in 1959 and joined the Union of Soviet Writers in 1962. He completed advanced literary courses in 1965 and joined the Communist Party of the Soviet Union in 1967. After settling in Moscow in the mid-1960s, he became chairman of the Union of Russian Writers in 1975. Following perestroika, he returned to Sakhalin, where in 1993 he was elected chief of the tribes of eastern Sakhalin and the Tym River basin. He was also a member of the International League for Human Rights under the United Nations Economic and Social Council. His honours included the Order of the Badge of Honour, the Order of Friendship and the Order For Merit in Culture and Art, as well as the Jubilee Medal commemorating the 100th anniversary of Vladimir Ilyich Lenin's birth. His career connected literary work in Nivkh and Russian with roles in writers' organizations and in the Sakhalin communities where he was born.\n\nSource: dead-people.com, December 1, 2026.",
  source="dead-people.com（2026-12-01）"),
"20261201-abhijit-gangopadhyay": dict(
  level="数据源·生平整理",
  textCN="阿布吉特·甘戈帕迪亚伊（Abhijit Gangopadhyay），印度政治家、法学家，2024 年起任国会议员，曾任加尔各答高等法院法官，于 2026 年 12 月 1 日逝世，享年 64 岁。\n\n他 1962 年 8 月 20 日生于加尔各答，1979 年毕业于 Mitra Institution（Main），随后在 Hazra Law College 学习法律。他的职业生涯横跨司法与议会政治。他原名 Abhijit Ganguly，父母为 Gobindo Ganguly 与 Shovana Ganguly。\n\n他的生平还记录了大学时代对孟加拉戏剧的投入：他曾在 Amitra Chanda 剧团演出，最后一次登台是在 1986 年。求学、法律训练、高等法院任职、国会议员角色与舞台生涯，构成了他人生中各自鲜明的段落。\n\n来源：dead-people.com，2026 年 12 月 1 日。",
  textEn="Abhijit Gangopadhyay, an Indian politician and jurist who served as a member of Parliament from 2024, died on December 1, 2026, aged 64. He also served as a judge of the Calcutta High Court. Born in Kolkata on August 20, 1962, he attended Mitra Institution (Main), completing his schooling there in 1979, and later studied law at Hazra Law College. His career spanned the judiciary and parliamentary politics. He was born to Gobindo Ganguly and Shovana Ganguly, and was also known as Abhijit Ganguly. His biography records an involvement in Bengali theatre during his college years: he acted with the theatre group Amitra Chanda and last appeared in a play in 1986. His school education, legal studies, service on the high court, parliamentary role and stage work mark distinct parts of his life.\n\nSource: dead-people.com, December 1, 2026.",
  source="dead-people.com（2026-12-01）"),
"20261130-n-prabhakaran": dict(
  level="数据源·生平整理",
  textCN="N·普拉巴卡兰（N. Prabhakaran），印度马拉雅拉姆语作家，兼编辑、专栏作者与教育工作者，于 2026 年 11 月 30 日逝世，享年 73 岁。\n\n他的创作涵盖短篇小说、长篇小说、中篇小说、诗歌、戏剧、随笔、游记、电影剧本与文学批评。他 1952 年 12 月 30 日生于喀拉拉邦坎努尔县的 Parassinikkadavu，是 N. Kunhambu 与 A. Kalliani 五个孩子中的长子。童年在马达伊度过，就读于当地小学与政府高中，后进入 Payyannur College 与塔拉塞里的 Government Brennen College，并在 Lekshmipuram 文理学院担任马拉雅拉姆语系讲师。\n\n普拉巴卡兰 1966 年开始写作，1971 年以短篇小说《Ottayante Pappan》确立地位——这篇作品在马拉雅拉姆语周刊 Mathrubhumi Azhchappathippu 的维舒节专刊大学生短篇小说比赛中获一等奖。2022 年，他获喀拉拉邦文学学院院士称号（Kerala Sahitya Akademi Fellowship），以表彰其对马拉雅拉姆文学的贡献。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="N. Prabhakaran, an Indian writer known for his work in Malayalam, died on November 30, 2026, aged 73. His writing ranged across short stories, novels, novellas, poetry, plays, essays, travelogues, screenplays and literary criticism; he also worked as an editor, columnist and educator. Born in Parassinikkadavu, in Kerala's Kannur district, on December 30, 1952, he was the eldest of five children of N. Kunhambu and A. Kalliani. He spent his childhood in Madayi, where he attended Madayi L.P. School and Government High School, before studying at Payyannur College and Government Brennen College in Thalassery. He later served as a lecturer in the Malayalam department of Lekshmipuram College of Arts and Science. Prabhakaran began writing in 1966 and established himself with the short story \"Ottayante Pappan,\" published in 1971, which won first prize in a short-story competition for college students organized by the Malayalam weekly Mathrubhumi Azhchappathippu for its Vishu special issue. His contributions to Malayalam literature were recognized with the 2022 Kerala Sahitya Akademi Fellowship.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
"20261130-jamar-cain": dict(
  level="数据源·生平整理",
  textCN="贾马尔·凯恩（Jamar Cain），美式橄榄球运动员、教练，曾任丹佛野马队防守线教练，于 2026 年 11 月 30 日逝世，享年 46 岁。\n\n他 1980 年 10 月 1 日生于萨克拉门托，就读于萨克拉门托城市学院与新墨西哥州立大学。凯恩先做职业球员，后在多所大学橄榄球队执教防守线。2023 年，他加入丹佛野马队担任助理教练，一直效力至去世。\n\n他是堪萨斯城酋长队防守截锋奥马尔·诺曼-洛特的叔叔，与妻子 DeCarla 育有两个孩子。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="Jamar Cain, an American football player and coach who served as a defensive line coach and Denver Broncos assistant, died on November 30, 2026, aged 46. Born in Sacramento on October 1, 1980, he attended Sacramento City College and New Mexico State University. Cain played professional football and later coached defensive lines for various college football programs. In 2023, he joined the Broncos as an assistant coach, serving with the NFL team until his death. Cain was the uncle of Omarr Norman-Lott, a defensive tackle for the Kansas City Chiefs. He was married to DeCarla, and they had two children.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
"20261130-paul-mcguinness": dict(
  level="数据源·生平整理",
  textCN="保罗·麦金尼斯（Paul McGuinness），爱尔兰艺人经纪人，1978 至 2013 年担任 U2 乐队经纪人，于 2026 年 11 月 30 日逝世，享年 75 岁。\n\n他生于西德林特尔恩的一所英军医院，父亲菲利普·麦金尼斯来自利物浦、当时在皇家空军服役，母亲希拉是来自凯里郡的教师，家中还有两个兄弟姐妹。他就读于爱尔兰耶稣会寄宿学校 Clongowes Wood College，后进入都柏林圣三一学院，在校期间导演戏剧、编辑《T.C.D. Miscellany》杂志并操办演出，最终未获学位离校。\n\n1978 年，麦金尼斯创办总部位于都柏林的 Principle Management Limited，开启经纪生涯。与 U2 的合作成为他职业生涯中最长久、最具标志性的关系，长达 35 年。除经纪工作外，他还兼任音乐出版人、唱片制作人与电影制作人，并获颁良心大使奖（Ambassador of Conscience Award）。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="Paul McGuinness, the Irish talent manager who managed U2 from 1978 to 2013, died on November 30, 2026, aged 75. He was born in Rinteln, West Germany, at a British military hospital where his father was serving with the Royal Air Force. His father, Philip McGuinness, was from Liverpool, and his mother, Sheila, was a schoolteacher from County Kerry; he had two siblings. He attended Clongowes Wood College, a Jesuit boarding school in Ireland, then enrolled at Trinity College Dublin, where he directed plays, edited the magazine T.C.D. Miscellany and promoted gigs, before leaving without a degree. McGuinness began his management career in 1978, founding Principle Management Limited, a Dublin-based company for managing popular music acts. His work with U2 became the defining long-term association of his career, spanning 35 years. Alongside management, his professional roles included music publisher, record producer and film producer. He received the Ambassador of Conscience Award.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
"20261130-ondrej-weissmann": dict(
  level="数据源·生平整理",
  textCN="翁德雷·魏斯曼（Ondřej Weissmann），捷克冰球运动员、教练，长期效力于 TJ Litvínov，于 2026 年 11 月 30 日逝世，享年 76 岁。\n\n他 1959 年 10 月 28 日生于杜赫佐夫（原捷克斯洛伐克），作为捷克斯洛伐克冰球运动员，职业生涯在捷克超级联赛征战 14 个赛季。这段漫长的联赛生涯构成了他球员时代的主体，此后他转入教练岗位，曾任捷克国家男子冰球队助理教练。\n\n魏斯曼的人生与职业生涯始于捷克斯洛伐克，贯穿捷克冰坛，横跨职业比赛与教练工作两个阶段。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="Ondřej Weissmann, a Czech ice hockey player and coach associated with TJ Litvínov, died on November 30, 2026, aged 76. Born in Duchcov on October 28, 1959, he was a Czechoslovak ice hockey player whose professional playing career included 14 seasons in the Czech Extraliga. That extended run formed the playing chapter of a career that later also took him into coaching. Weissmann served as an assistant coach with the Czech Republic men's national ice hockey team. His life and career began in Czechoslovakia and continued in Czech hockey, across professional play and coaching.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
"20261130-kim-byong-joon": dict(
  level="数据源·生平整理",
  textCN="金秉准（Kim Byong-Joon），韩国政治家、前教育部长官，于 2026 年 11 月 30 日在首尔江南逝世，享年 72 岁。\n\n他 1954 年 3 月 26 日生于庆尚北道高灵，在韩国与美国求学：1976 年获延南大学学士学位，1979 年获韩国外国语大学硕士学位，1984 年获美国特拉华大学博士学位，曾任教于国民大学。\n\n从政期间，金秉准担任副总理兼教育人力资源开发部长官，并在总统府国家政策企划部门担任要职。2016 年 11 月 2 日，朴槿惠总统提名他出任国务总理，但提名于 11 月 8 日撤回，最终未能组阁。他的公共生涯既包括教育部门的事务，也包括一段短暂而未果的总理提名。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="Kim Byong-Joon, a South Korean politician and former minister of education, died in Gangnam, Seoul, on November 30, 2026, aged 72. Born on March 26, 1954, in Goryeong, North Gyeongsang Province, he pursued his education in South Korea and the United States. He earned a bachelor's degree from Yeungnam University in 1976 and a master's degree from Hankuk University of Foreign Studies in 1979, then received a doctorate from the University of Delaware in 1984; his affiliations included Kookmin University. In public service, Kim served as Deputy Prime Minister and Minister of Education and Human Resources Development, and held senior posts at the Presidential Office of National Policies. In November 2016, President Park Geun-hye designated him as South Korea's prime minister on November 2, but withdrew the designation on November 8. His public career thus included both service in the education ministry and a brief, ultimately uncompleted nomination to lead the government.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
"20261130-vijaya-rajadhyaksha": dict(
  level="数据源·生平整理",
  textCN="维贾亚·拉贾迪亚克沙（Vijaya Rajadhyaksha），印度马拉地语作家、学者，于 2026 年 11 月 30 日逝世，享年 93 岁。\n\n她 1933 年生于马哈拉施特拉邦，求学与职业生涯始终围绕马拉地文学的研究与教学。她就读于科尔哈普尔的 Rajaram College，后获孟买大学博士学位；学术生涯包括在孟买大学附属的埃尔芬斯通学院教授马拉地文学，此后出任孟买 SNDT 女子大学马拉地语系主任。\n\n拉贾迪亚克沙获印度文学学院奖（Sahitya Akademi Award），著有《Anvayartha》（2000）、《The Song of Life and Other Stories》（2020）与《Om Shanti》（2022）等作品，出版生涯跨越二十余年。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="Vijaya Rajadhyaksha, an Indian writer, died on November 30, 2026, aged 93. Born in 1933, she was a Marathi writer from Maharashtra, and her education and professional life were closely tied to the study and teaching of Marathi literature. She studied at Rajaram College in Kolhapur, then earned a doctorate from Mumbai University. Her academic career included a teaching post at Elphinstone College, affiliated with Mumbai University, where she taught Marathi literature. She later served as head of the Marathi department at SNDT Women's University in Mumbai. Rajadhyaksha received the Sahitya Akademi Award. Her books included Anvayartha (2000), The Song of Life and Other Stories (2020), and Om Shanti (2022), documenting published work across more than two decades.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
"20261130-chris-haiveta": dict(
  level="数据源·生平整理",
  textCN="克里斯·海韦塔（Chris Haiveta，又名 Christopher Seseve Haiveta），巴布亚新几内亚政治家、潘古党党首、国会议员，于 2026 年 11 月 30 日逝世，享年 67 岁。\n\n他的从政生涯既包括国家政府要职，也多次出任海湾省省长。1993 年他被任命为副总理；1993 年 8 月至 1994 年 9 月任反对党领袖；1994 至 1997 年在朱利叶斯·陈政府中任财政部长。1997 年桑德莱恩事件（Sandline Affair）中，海韦塔与陈一同辞职，此后不久又短暂执掌外交部门。同年他首次出任海湾省省长，1998 年落选，2002 年重返该职，2007 年 7 月选举失利后离开省级岗位。\n\n他的政治生涯横跨党派领导、议会服务、内阁职务、反对党领袖与省级治理等多个阶段。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="Chris Haiveta, a Papua New Guinean politician, died on November 30, 2026, aged 67. Also known as Christopher Seseve Haiveta, he was head of the Pangu Party of Papua New Guinea and a member of the National Parliament. His public career included senior roles in the national government as well as repeated service as governor of Gulf Province. In 1993, he was named deputy prime minister. From August 1993 through September 1994, he served as leader of the opposition. He later served as minister of finance in the government of Julius Chan from 1994 to 1997. Haiveta and Chan resigned in 1997 during the Sandline Affair. Soon afterward, Haiveta briefly held the foreign affairs portfolio. That year, he became governor of Gulf Province for the first time; he lost the governorship in 1998, returned to it in 2002, and left the provincial office after the July 2007 election. His political work thus encompassed party leadership, parliamentary service, cabinet office, opposition leadership and provincial administration.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
"20261130-haloti-ngata": dict(
  level="数据源·生平整理",
  textCN="哈洛蒂·恩加塔（Haloti Ngata），美式橄榄球运动员、NFL 防守截锋，2025 年入选大学橄榄球名人堂，于 2026 年 11 月 30 日逝世，享年 42 岁。\n\n他本名 Etuini Haloti Ngata，生于加利福尼亚州英格尔伍德，汤加裔。就读于盐湖城 Highland 高中时，他在防守线连续三年担任首发，高年级完成逾 200 次擒抱，帮助球队打进州级四分之一决赛。此后他在俄勒冈大学打球，获一致公认的全美最佳阵容（consensus All-American）。\n\n2006 年 NFL 选秀中，巴尔的摩乌鸦队于首轮选中他，开启长达 13 个赛季的职业生涯。他在乌鸦队效力九季，五次入选职业碗；2015 赛季前被交易至底特律雄狮队，2018 年在费城老鹰队打了一个赛季后退役。2025 年，他入选大学橄榄球名人堂。\n\n来源：dead-people.com，2026 年 11 月 30 日。",
  textEn="Haloti Ngata, the American football player who played defensive tackle in the NFL, died on November 30, 2026, aged 42. Born Etuini Haloti Ngata in Inglewood, California, he attended Highland High School in Salt Lake City, where he was a three-year starter on the defensive line. As a senior, he recorded more than 200 tackles and helped lead the team to the state quarterfinals. Ngata went on to play college football for Oregon, earning consensus All-American honors. The Baltimore Ravens selected him in the first round of the 2006 NFL draft, launching a 13-season career in the league. He spent nine seasons with Baltimore and was voted to five Pro Bowls. Before the 2015 season, the Ravens traded him to the Detroit Lions. Ngata later played one season with the Philadelphia Eagles in 2018 before retiring. His career was recognized in 2025, when he was inducted into the College Football Hall of Fame. Ngata was of Tongan ancestry.\n\nSource: dead-people.com, November 30, 2026.",
  source="dead-people.com（2026-11-30）"),
}


def load_year():
    t = YEAR.read_text(encoding="utf-8")
    return json.loads(t[t.find("["):t.rfind("]") + 1])


def save_year(rows):
    header = ("// 2026 年逝世人物（已合并线上精选表完整字段，2026-12-01 增量更新；"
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
