#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""补录 12-05 新过世人物与讣告（据公开报道与官方讣告，不编造）。

本次新增（逝世日期均为 2026-12-05）：
1. 尹小芳：著名越剧表演艺术家、尹派第一代传人，上海瑞金医院逝世，95 岁（福建芳华越剧院等讣告）。
   注：部分媒体报道作 96 岁（虚岁），讣告与百科作 95 周岁，本站按 95 岁。
2. 李豪宰（Lee Ho-jae）：韩国资深舞台剧／影视演员，首尔病逝，85 岁（韩国国立剧团官方发布）。
3. 田军：青海众控太阳能发电有限公司董事长、光热发电行业开拓者，因病逝世，69 岁（公司讣告）。
4. 雅努什·马格东（Janusz Magdon）：波兰裸拳拳击手，比赛中倒地后不治，38 岁（赛事方 Gromda 发布）。

同步写入：archive-data/2026.js、data/deaths.js、data/deaths-preview.js、
data/deaths-rest.js、archive-data/archive-index.js、data/obits.js，最后重建 SRI。
"""
import json
import re
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
DEATHS = ROOT / "data" / "deaths.js"
PREVIEW = ROOT / "data" / "deaths-preview.js"
REST = ROOT / "data" / "deaths-rest.js"
INDEX = ROOT / "archive-data" / "archive-index.js"
OBITS = ROOT / "data" / "obits.js"

NEW = [
    dict(
        id="20261205-yin-xiao-fang", date="2026-12-05", name="尹小芳", nameOrig="Yin Xiaofang",
        country="中国", age=95, fields=["文艺"],
        identity="著名越剧表演艺术家，越剧尹派艺术第一代传人，一级演员，原上海虹口越剧团团长。",
        summaryCN=("越剧尹派宗师尹桂芳嫡传弟子，以《何文秀》《沙漠王子》《浪荡子·叹钟点》等重振尹派声威，"
                   "代师传艺，培育茅威涛、赵志刚、王君安等传人，成就越剧「十生九尹」。"),
        summary=("A first-generation inheritor of Yue opera's Yin school and a disciple of Yin Guifang, "
                 "she revived the style with He Wenxiu, Desert Prince and Langdangzi, and trained a generation "
                 "of leading actors including Mao Weitao and Zhao Zhigang."),
        bio=("尹小芳，1931 年 10 月生于上海，原名钱汶均，著名越剧表演艺术家、越剧尹派艺术第一代传人、"
             "一级演员、中共党员，曾任上海虹口越剧团团长，受聘为复旦大学、同济大学特聘艺术顾问。"
             "她 13 岁在沪学艺，1946 年正式拜入尹桂芳门下并改名「尹小芳」。1948 年，17 岁的她在上海"
             "《大王戏剧》「越剧后起之秀」评选中以 1036 票当选冠军。1957 年调入浙江越剧一团，主演"
             "《御河桥》《父子恨》，1958 年《御河桥》在上海连演满座一个月；1959 年起任教浙江省艺校，"
             "参与培养该校越剧表演专业最早一批学生。1979 年 9 月，她在「尹桂芳越剧流派演唱会」上演唱"
             "《浪荡子·叹钟点》，被视为尹派由低谷走向振兴的标志；1980 年赴福州协助尹桂芳重建芳华越剧团，"
             "复排《何文秀》。1982 年进入虹口越剧团后，整理主演《何文秀》《沙漠王子》，新编《张羽煮海》"
             "《浪子成龙》《毛遂自荐》等。她发展的尹派「弦下调」被广为传唱，唱腔深情含蓄、柔而有骨。"
             "1994 年获文化部艺术局颁发的杰出艺术家荣誉证书。尹桂芳曾亲笔题写「小芳爱徒，承上启下」相赠。"
             "2026 年 12 月 5 日，尹小芳在上海瑞金医院逝世，享年 95 周岁。"),
        bioEn=("Yin Xiaofang, born in Shanghai in October 1931 and originally named Qian Wenjun, was a renowned "
               "Yue opera performer, a first-generation inheritor of the Yin school, and a first-class actor. "
               "She served as head of the Hongkou Yue Opera Troupe and studied under the school's founder, "
               "Yin Guifang, from 1946. In 1948, aged 17, she won the \u201cYue Opera Rising Star\u201d contest in "
               "Shanghai with 1,036 votes. She starred in The Bridge at Yuhe and Father and Son's Hatred "
               "from 1957, and from 1959 taught at the Zhejiang Art School, training its first cohort of "
               "Yue opera performers. Her 1979 performance of a Yin-school aria at the Yin Guifang school "
               "concert was seen as a turning point in the style's revival, and in 1980 she helped rebuild "
               "the Fanghua Yue Opera Troupe. She developed the Yin school's xiandiao tunedown style and "
               "trained many leading actors, including Mao Weitao, Zhao Zhigang, Wang Jun'an and Xiao Ya. "
               "She received a distinguished artist certificate from the Ministry of Culture in 1994. "
               "Yin Guifang once inscribed for her \u201cbeloved disciple Xiaofang, carrying forward the tradition\u201d. "
               "She died at Ruijin Hospital in Shanghai on 5 December 2026, aged 95."),
        facts=[
            "1931 年 10 月生于上海，原名钱汶均，13 岁学艺，1946 年师从尹桂芳",
            "1948 年以 1036 票获上海「越剧后起之秀」评选冠军",
            "1957 年调入浙江越剧一团，1958 年《御河桥》在沪连演满座一个月；1959 年起任教浙江省艺校",
            "1979 年在尹派演唱会演唱《浪荡子·叹钟点》，被视为尹派复兴标志",
            "1982 年入虹口越剧团，整理主演《何文秀》《沙漠王子》，发展尹派「弦下调」",
            "培养茅威涛、赵志刚、王君安、萧雅等传人，1994 年获杰出艺术家荣誉证书",
            "2026 年 12 月 5 日在上海瑞金医院逝世，享年 95 周岁",
        ],
        factsEn=[
            "Born in Shanghai in October 1931 as Qian Wenjun; began training at 13 and studied under Yin Guifang from 1946",
            "Won Shanghai's Yue Opera Rising Star contest in 1948 with 1,036 votes",
            "Joined Zhejiang Yue Opera Troupe No.1 in 1957; taught at Zhejiang Art School from 1959",
            "Her 1979 Yin-school concert performance marked the style's revival",
            "Developed the Yin school's xiandiao tunedown style and starred in He Wenxiu and Desert Prince",
            "Trained Mao Weitao, Zhao Zhigang, Wang Jun'an and Xiao Ya; received a Ministry of Culture certificate in 1994",
            "Died at Ruijin Hospital in Shanghai on 5 December 2026, aged 95",
        ],
        obit=True, portrait=None,
        source="福建芳华越剧院讣告 / 腾讯新闻 / 潮新闻（2026-12-05～06）",
        region=None, verified="manual", causeOfDeath=None, causeCategory=None, wikipedia=None,
        identityCN="越剧表演艺术家、尹派第一代传人",
        identityEn="Chinese Yue opera performer, first-generation inheritor of the Yin school",
    ),
    dict(
        id="20261205-lee-ho-jae", date="2026-12-05", name="李豪宰", nameOrig="Lee Ho-jae",
        country="韩国", age=85, fields=["影视", "文艺"],
        identity="韩国资深舞台剧及影视演员，韩国国立剧团演员，大韩民国艺术院会员。",
        summaryCN=("从艺 63 年，以独角戏《卖药人》演出逾千场奠定剧坛地位，影视代表作有《阳光先生》"
                   "《秘密森林》《太白山脉》《国家破产之日》；逝世前一晚仍在舞台上演出。"),
        summary=("A towering figure of Korean theatre with a 63-year career, he performed the one-man play "
                 "The Medicine Peddler over 1,000 times and appeared in Mr. Sunshine, Stranger and Default. "
                 "He died the day after his final stage performance."),
        bio=("李豪宰（Lee Ho-jae），1941 年生于首尔，韩国资深舞台剧及影视演员。高中毕业于徽文高中后，"
             "考入韩国戏剧学院（今首尔艺术大学前身）首届，与申久、全茂松等同窗。1963 年以话剧《人鼠之间》"
             "出道；1973 年主演吴泰锡编剧并执导的独角戏《卖药人》，在剧中自如切换方言、民谣与盘索里说唱，"
             "累计演出逾 1000 场，奠定其在韩国剧坛的地位。1975 至 1980 年为韩国国立剧团成员，主演《等待戈多》"
             "《人民公敌》《李尔王》《哈姆雷特》等中外名剧。影视方面，出演《太白山脉》《黑司祭们》《国家破产之日》"
             "等电影，以及《田园日记》《朝鲜王朝五百年》《秘密森林》《阳光先生》等剧集；在《阳光先生》中饰演"
             "女主角高爱信的祖父高士弘，为中国观众熟知。2011 年获宝冠文化勋章，2018 年当选大韩民国艺术院会员，"
             "并曾获百想艺术大赏戏剧部门最佳男演员奖、李海浪戏剧奖、东亚戏剧奖。2026 年 12 月 2 日，他在"
             "国立剧团话剧《安特洛波利斯Ⅴ：安提戈涅／尾声》中饰演盲眼先知提瑞西阿斯，12 月 4 日晚完成"
             "人生最后一次登台；12 月 5 日上午病情急转送医，转入重症监护室抢救无效，于当晚 19 时 39 分"
             "在首尔逝世，享年 85 岁。"),
        bioEn=("Lee Ho-jae, born in Seoul in 1941, was a veteran Korean stage, film and television actor. "
               "A graduate of the first class of the Korea Theater Academy (predecessor of Seoul Institute "
               "of the Arts), he debuted in 1963 in Of Mice and Men. His breakthrough came with the one-man "
               "play The Medicine Peddler (1973), which he performed more than 1,000 times, moving freely "
               "between dialects, folk songs and pansori. A member of the National Theater Company of Korea "
               "from 1975 to 1980, he starred in Waiting for Godot, An Enemy of the People, King Lear and "
               "Hamlet. On screen he appeared in The Taebaek Mountains, The Priests and Default, and in "
               "dramas including Country Diaries, Stranger and Mr. Sunshine, where he played the "
               "protagonist's grandfather. He received the Bogwan Order of Cultural Merit in 2011 and was "
               "elected to the National Academy of Arts in 2018. His final stage appearance was on the "
               "evening of 4 December 2026; he died in Seoul at 19:39 on 5 December after emergency "
               "treatment, aged 85."),
        facts=[
            "1941 年生于首尔，韩国戏剧学院首届毕业，与申久、全茂松同窗",
            "1963 年以《人鼠之间》出道，1973 年独角戏《卖药人》演出逾 1000 场",
            "1975—1980 年为韩国国立剧团成员，主演《等待戈多》《人民公敌》等",
            "影视代表作《阳光先生》《秘密森林》《太白山脉》《国家破产之日》",
            "2011 年获宝冠文化勋章，2018 年当选大韩民国艺术院会员",
            "2026 年 12 月 4 日完成最后一场演出，12 月 5 日 19 时 39 分在首尔逝世，享年 85 岁",
        ],
        factsEn=[
            "Born in Seoul in 1941; first-class graduate of the Korea Theater Academy",
            "Debuted in 1963 in Of Mice and Men; performed The Medicine Peddler over 1,000 times from 1973",
            "Member of the National Theater Company of Korea, 1975–1980",
            "Known for Mr. Sunshine, Stranger, The Taebaek Mountains and Default",
            "Received the Bogwan Order of Cultural Merit (2011); elected to the National Academy of Arts (2018)",
            "Gave his final performance on 4 December 2026 and died in Seoul on 5 December, aged 85",
        ],
        obit=True, portrait=None,
        source="韩国国立剧团官方发布 / 韩联社 / 朝鲜日报 / 腾讯新闻（2026-12-06）",
        region=None, verified="manual", causeOfDeath="因病", causeCategory="疾病", wikipedia=None,
        identityCN="韩国舞台剧及影视演员",
        identityEn="South Korean stage, film and television actor",
    ),
    dict(
        id="20261205-tian-jun", date="2026-12-05", name="田军", nameOrig="Tian Jun",
        country="中国", age=69, fields=["商业", "科技"],
        identity="青海众控太阳能发电有限公司董事长，中国光热发电行业早期开拓者与奠基人之一。",
        summaryCN=("半生扎根光热发电一线，在我国光热行业起步艰难、技术路线尚未成熟之时推动技术迭代与"
                   "产业链建设，2026 年 12 月 5 日凌晨因病逝世，终年 69 岁。"),
        summary=("A pioneer of China's concentrated solar power industry, he spent decades in the field "
                 "advancing technology and building the supply chain. He died of illness on 5 December 2026, "
                 "aged 69."),
        bio=("田军，青海众控太阳能发电有限公司董事长，中国光热发电行业早期的开拓者、坚定的践行者。"
             "数十年创业路上，他扎根戈壁荒原一线、躬身实干；在光热行业起步艰难、技术路线尚未成熟之时，"
             "以远见卓识推动光热技术迭代，抓实项目建设、做强产业链条，为中国光热发电产业培育和产业链"
             "生态完善作出重要贡献，被业界视为值得尊敬的先行者与奠基人。青海众控太阳能发电有限公司成立于"
             "2019 年，位于青海省海西蒙古族藏族自治州，注册资本约 5.8 亿元，主营电力、热力生产和供应。"
             "据公司 2026 年 12 月 5 日发布的讣告，田军因病医治无效，于当日凌晨 2 时 6 分辞世，终年 69 岁。"),
        bioEn=("Tian Jun was chairman of Qinghai Zhongkong Solar Power Generation Co., Ltd. and one of the "
               "early pioneers of China's concentrated solar power (CSP) industry. Over decades he worked "
               "on the front lines in the Gobi desert, advancing CSP technology, project construction and "
               "the industrial chain at a time when the sector was still in its infancy and its technical "
               "route uncertain. He was widely regarded as a foundational figure of China's CSP industry. "
               "Founded in 2019 in Haixi Mongol and Tibetan Autonomous Prefecture, Qinghai, the company has "
               "a registered capital of about 580 million yuan and focuses on power and heat generation and "
               "supply. According to an obituary issued by the company on 5 December 2026, Tian died of "
               "illness at 02:06 that morning, aged 69."),
        facts=[
            "青海众控太阳能发电有限公司董事长",
            "中国光热发电行业早期开拓者与奠基人，长期扎根戈壁一线",
            "推动光热技术迭代、项目建设与产业链生态完善",
            "所在公司成立于 2019 年，位于青海海西州，注册资本约 5.8 亿元",
            "2026 年 12 月 5 日凌晨 2 时 6 分因病逝世，终年 69 岁",
        ],
        factsEn=[
            "Chairman of Qinghai Zhongkong Solar Power Generation Co., Ltd.",
            "An early pioneer and foundational figure of China's concentrated solar power industry",
            "Advanced CSP technology, project construction and the industrial chain",
            "The company was founded in 2019 in Haixi Prefecture, Qinghai, with about 580 million yuan in registered capital",
            "Died of illness at 02:06 on 5 December 2026, aged 69",
        ],
        obit=True, portrait=None,
        source="青海众控太阳能发电有限公司讣告 / 腾讯新闻（2026-12-05～06）",
        region=None, verified="manual", causeOfDeath="因病医治无效", causeCategory="疾病", wikipedia=None,
        identityCN="企业家、中国光热发电开拓者",
        identityEn="Chinese entrepreneur and pioneer of concentrated solar power",
    ),
    dict(
        id="20261205-janusz-magdon", date="2026-12-05", name="雅努什·马格东", nameOrig="Janusz Magdon",
        country="波兰", age=38, fields=["体育"],
        identity="波兰裸拳拳击手。",
        summaryCN=("在一次重量级裸拳比赛中被击中躯干后失去意识，送医后不治，年仅 38 岁；赛事方称"
                   "这是一场「可怕的悲剧」。"),
        summary=("A Polish bare-knuckle boxer who lost consciousness after a body blow in a heavyweight "
                 "bout and died shortly afterwards, aged 38. Promoters called it \u201ca terrible tragedy\u201d."),
        bio=("雅努什·马格东（Janusz Magdon），波兰裸拳拳击手，38 岁。2026 年 12 月 4 日，他在波兰皮翁基"
             "（Pionki）对阵 Jordy Famboum 的重量级裸拳比赛中，第一回合被一记击打躯干的拳击中后失去意识、"
             "倒在擂台上。赛事主办方 Gromda 于 12 月 5 日发布声明，宣布马格东经抢救无效去世，称这是一场"
             "「可怕的悲剧」，并评价他是一个「充满激情、力量与善意的人」，向其家人、亲友致以最深切的哀悼。"),
        bioEn=("Janusz Magdon was a Polish bare-knuckle boxer, aged 38. On 4 December 2026, during a "
               "heavyweight bout against Jordy Famboum in Pionki, Poland, he lost consciousness after a "
               "body blow in the first round and collapsed in the ring. In a statement on 5 December, "
               "promoters Gromda announced his death, calling it \u201ca terrible tragedy\u201d and describing him "
               "as \u201ca man full of passion, strength and kindness,\u201d offering condolences to his family and "
               "loved ones."),
        facts=[
            "波兰裸拳拳击手，38 岁",
            "2026 年 12 月 4 日在皮翁基重量级比赛中被击中躯干后失去意识",
            "赛事主办方 Gromda 于 12 月 5 日发布声明宣布其去世",
        ],
        factsEn=[
            "Polish bare-knuckle boxer, aged 38",
            "Lost consciousness after a body blow in a heavyweight bout in Pionki on 4 December 2026",
            "Promoters Gromda announced his death in a statement on 5 December",
        ],
        obit=True, portrait=None,
        source="赛事方 Gromda 声明 / 路透社（2026-12-05）",
        region=None, verified="manual", causeOfDeath="比赛中受伤", causeCategory="意外", wikipedia=None,
        identityCN="波兰裸拳拳击手",
        identityEn="Polish bare-knuckle boxer",
    ),
]

NEW_OBITS = {
    "20261205-yin-xiao-fang": dict(
        level="官方讣告·媒体节选",
        source="福建芳华越剧院讣告 / 潮新闻（2026-12-05）",
        textCN=("2026 年 12 月 5 日，著名越剧表演艺术家尹小芳在上海瑞金医院去世，享年 95 岁。"
                "她是越剧宗师尹桂芳嫡传弟子，以《浪荡子·叹钟点》《何文秀》《沙漠王子》等剧目重振尹派声威，"
                "更代师传艺，参与培养茅威涛、赵志刚、萧雅、王君安等尹派弟子。\n\n"
                "尹小芳，1931 年 10 月生于上海，原名钱汶均，曾任上海虹口越剧团团长。13 岁在沪学艺，"
                "1946 年正式拜入尹桂芳门下，从此改名「尹小芳」。1948 年在上海《大王戏剧》举办的"
                "「越剧后起之秀」评选中以 1036 票当选冠军。1957 年调入浙江越剧一团，主演《御河桥》"
                "《父子恨》；1959 年调浙江省艺校任教，桃李满苑。1979 年 9 月，在上海艺术研究所和上海越剧院"
                "联合举办的「尹桂芳越剧流派演唱会」上，刚动过手术、离开舞台十多年的尹小芳应邀登台，"
                "演唱尹派名段《浪荡子·叹钟点》，并与戚雅仙合作《屈原·天问》。昆曲艺术家郑传鉴评价："
                "「自从 1979 年尹派演唱会上《浪荡子·叹钟点》一曲以后，尹派如雨后春笋般地发展起来。」"
                "1980 年，她赴福州协助尹桂芳重建芳华越剧团，复排《何文秀》，在徐汇剧场演出时盛况空前。"
                "1982 年入虹口越剧团后，整理主演《何文秀》《沙漠王子》，并新编《张羽煮海》《浪子成龙》"
                "《毛遂自荐》等。1994 年，她获文化部艺术局颁发的杰出艺术家荣誉证书。\n\n"
                "1995 年，晚年的尹桂芳亲笔写下「小芳爱徒 承上启下」八字相赠，这也是尹小芳一生的写照。"
                "九十五年人生，八十余载从艺。尹韵悠长，芳音永存。"),
        textEn=("On 5 December 2026, renowned Yue opera artist Yin Xiaofang died at Ruijin Hospital in "
                "Shanghai, aged 95. A direct disciple of the Yin school founder Yin Guifang, she revived "
                "the style with works such as A Wandering Son, He Wenxiu and Desert Prince, and taught a "
                "generation of Yin-school performers including Mao Weitao, Zhao Zhigang, Xiao Ya and "
                "Wang Jun'an.\n\n"
                "Born in Shanghai in October 1931 and originally named Qian Wenjun, she became head of "
                "the Hongkou Yue Opera Troupe. She began training at 13 and formally studied under Yin "
                "Guifang from 1946, taking the name Yin Xiaofang. In 1948 she won a Shanghai young "
                "performers' contest with 1,036 votes. After joining Zhejiang Yue Opera Troupe No.1 in "
                "1957, she moved to the Zhejiang Art School in 1959 as a teacher. At the 1979 Yin Guifang "
                "school concert, her performance of a famous Yin-school aria was credited with sparking "
                "the style's revival. In 1980 she helped rebuild the Fanghua Yue Opera Troupe in Fuzhou. "
                "She received a distinguished artist certificate from the Ministry of Culture in 1994.\n\n"
                "In 1995 Yin Guifang inscribed for her \u201cbeloved disciple Xiaofang, carrying forward the "
                "tradition\u201d — a fitting summary of her life. Her artistry and kindness will long be "
                "remembered."),
    ),
    "20261205-lee-ho-jae": dict(
        level="官方发布·媒体节选",
        source="韩国国立剧团官方发布 / 韩联社 / 朝鲜日报（2026-12-06）",
        textCN=("据韩国国立剧团 12 月 6 日发布的官方消息，韩国资深演员李豪宰于 12 月 5 日晚 7 时 39 分"
                "左右在首尔因病去世，享年 85 岁。12 月 5 日上午，他因健康状况突然急剧恶化被紧急送医，"
                "转入重症监护室全力抢救后仍未能挽回生命。\n\n"
                "令人倍感唏嘘的是，就在去世前一天晚上，他依然站在韩国国立剧团的话剧舞台上正常演出。"
                "2026 年 12 月 2 日，韩国国立剧团推出话剧《安特洛波利斯Ⅴ：安提戈涅／尾声》，李豪宰在剧中"
                "饰演盲眼先知提瑞西阿斯。12 月 4 日晚，他如常完成当晚的舞台演出，这场表演竟成为他逾 60 年"
                "演艺生涯的最终谢幕。噩耗传出后，韩国国立剧团取消了 12 月 5 日下午的演出，并暂时中止该剧"
                "剩余场次的全部公演。\n\n"
                "李豪宰 1941 年出生于首尔，1963 年凭借话剧《人鼠之间》正式登台。1973 年主演独角戏《卖药人》，"
                "该剧累计演出突破 1000 场，奠定了他在韩国戏剧界的地位。此后数十年间，他主演《等待戈多》"
                "《李尔王》《哈姆雷特》《人民公敌》等大量中外名剧，也在《阳光先生》《秘密森林》等剧集及"
                "《黑司祭们》《国家破产之日》等电影中留下令人印象深刻的角色。2011 年获韩国政府颁授宝冠"
                "文化勋章，2018 年当选大韩民国艺术院会员。灵堂设于首尔大学医院殡仪馆，出殡仪式定于 12 月 8 日。"),
        textEn=("According to an official statement from the National Theater Company of Korea on 6 December, "
                "veteran actor Lee Ho-jae died of illness in Seoul at about 19:39 on 5 December, aged 85. "
                "His condition had deteriorated sharply that morning; he was taken to hospital and moved "
                "to intensive care, but could not be saved.\n\n"
                "Remarkably, he had been performing on stage the previous evening. He was playing the blind "
                "prophet Tiresias in the National Theater Company's Anthropolis V: Antigone/Epilogue, and "
                "the 4 December evening show became the final performance of a career spanning more than "
                "60 years. The company cancelled the 5 December matinee and suspended the remaining shows.\n\n"
                "Born in Seoul in 1941, Lee debuted in 1963 in Of Mice and Men. His one-man play The Medicine "
                "Peddler (1973) was staged more than 1,000 times and established his standing in Korean "
                "theatre. He starred in Waiting for Godot, King Lear, Hamlet and An Enemy of the People, and "
                "appeared in dramas including Mr. Sunshine and Stranger and films including The Priests and "
                "Default. He received the Bogwan Order of Cultural Merit in 2011 and was elected to the "
                "National Academy of Arts in 2018. The funeral procession is scheduled for 8 December."),
    ),
    "20261205-tian-jun": dict(
        level="官方讣告·媒体节选",
        source="青海众控太阳能发电有限公司讣告 / 腾讯新闻（2026-12-05）",
        textCN=("12 月 5 日，青海众控太阳能发电有限公司发布讣告，公司董事长田军因病医治无效，"
                "于 2026 年 12 月 5 日凌晨 2 时 6 分辞世，终年 69 岁。\n\n"
                "青海众控表示，田军一生矢志新能源事业，半生扎根光热发电领域，是国内光热行业早期的开拓者、"
                "坚定的践行者。数十年创业路上，他不畏戈壁荒原，始终扎根一线、躬身实干。在光热行业起步艰难、"
                "技术路线尚未成熟之时，以远见卓识推动光热技术迭代，抓实项目建设、做强产业链条，为我国光热"
                "发电产业培育、产业链生态完善作出了重要贡献，在行业内享有崇高声望，是光热行业值得尊敬的"
                "先行者与奠基人。他的猝然离去，是公司的巨大损失。"),
        textEn=("On 5 December, Qinghai Zhongkong Solar Power Generation Co., Ltd. issued an obituary "
                "announcing that its chairman, Tian Jun, had died of illness at 02:06 that morning, aged 69.\n\n"
                "The company said Tian devoted his life to new energy and spent decades in the concentrated "
                "solar power field, becoming one of China's early pioneers and steadfast practitioners in "
                "the sector. Undaunted by the Gobi wilderness, he worked on the front lines, advancing CSP "
                "technology, project construction and the industrial chain at a time when the industry was "
                "still struggling to take shape. He made important contributions to China's CSP industry "
                "and earned high regard as a respected forerunner and founder. His sudden passing is a "
                "great loss to the company."),
    ),
    "20261205-janusz-magdon": dict(
        level="官方发布·媒体节选",
        source="赛事方 Gromda 声明 / 路透社（2026-12-05）",
        textCN=("据路透社 12 月 5 日报道，波兰裸拳拳击手雅努什·马格东（Janusz Magdon）在一场比赛后去世，"
                "年仅 38 岁。\n\n"
                "赛事主办方 Gromda 表示，马格东在周五于皮翁基（Pionki）对阵 Jordy Famboum 的重量级比赛"
                "第一回合被一记击打躯干的拳击中后失去意识、倒在擂台上。Gromda 在社交媒体上发文称："
                "「我们怀着深切的悲痛宣布雅努什·马格东离世。这是一场可怕的悲剧……雅努什将永远留在我们的"
                "记忆中，他是一个充满激情、力量与善意的人。我们向他的家人、亲友致以最深切的哀悼。」"),
        textEn=("Polish bare-knuckle boxer Janusz Magdon has died after losing consciousness following a "
                "body blow during a heavyweight bout in Pionki, event promoters Gromda said on 5 December. "
                "He was 38.\n\n"
                "The 38-year-old collapsed in the first round of his fight with Jordy Famboum on Friday. "
                "\u201cIt is with deep regret and sadness that we announce the death of Janusz Magdon,\u201d Gromda "
                "posted on social media. \u201cThis is a terrible tragedy... Janusz will remain in our memories "
                "as a man full of passion, strength and kindness. We offer our sincerest condolences and "
                "deepest sympathy to Janusz's family, loved ones and friends."),
    ),
}


def sri_b64(path):
    import base64
    import hashlib
    return "sha384-" + base64.b64encode(hashlib.sha384(path.read_bytes()).digest()).decode("ascii")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def write(path, text):
    (ROOT / path).write_text(text, encoding="utf-8")


def dump_pretty(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)


def dump_compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def main():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    new_ids = {x["id"] for x in NEW}

    # ---------- 1) archive-data/2026.js ----------
    s = read("archive-data/2026.js")
    m = re.search(r"window\.ARCHIVE_2026\s*=\s*(\[[\s\S]*\])\s*;?\s*$", s)
    arr = json.loads(m.group(1))
    have = {x["id"] for x in arr}
    added = []
    for x in NEW:
        if x["id"] in have:
            print("档案已存在，跳过:", x["name"])
            continue
        rec = dict(x)
        rec["identity"] = rec["identityCN"]
        rec.setdefault("summaryCN", rec["summary"])
        arr.append(rec)
        added.append(rec)
        print("档案新增:", x["date"], x["name"], x["age"])
    if added:
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-1206-{stamp}.js")
        arr.sort(key=lambda r: (r.get("date", ""), r.get("id", "")), reverse=True)
        write("archive-data/2026.js", s[:m.start(1)] + dump_pretty(arr) + s[m.end(1):])

    # ---------- 2) data/deaths.js ----------
    s = read("data/deaths.js")
    m = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*$", s)
    dd = json.loads(m.group(1))
    cols = dd["cols"]
    ci = {c: i for i, c in enumerate(cols)}
    have = {r[0] for r in dd["rows"]}
    for rec in added:
        if rec["id"] in have:
            continue
        row = []
        for c in cols:
            if c == "identity":
                v = rec.get("identityCN") or rec.get("identity")
            elif c == "summary":
                v = rec.get("summaryCN") or rec.get("summary")
            elif c == "summaryEn":
                v = None
            else:
                v = rec.get(c)
            row.append(v)
        dd["rows"].insert(0, row)
    dd["rows"].sort(key=lambda r: (r[1], r[0]), reverse=True)
    shutil.copy2(DEATHS, DEATHS.parent / f"deaths.js.before-1206-{stamp}")
    write("data/deaths.js", s[:m.start(1)] + dump_compact(dd) + s[m.end(1):])
    lookup = {r[0]: r for r in dd["rows"]}

    # ---------- 3) preview / rest ----------
    ps = read("data/deaths-preview.js")
    rs = read("data/deaths-rest.js")
    pm = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*\nwindow\.DEATHS_META", ps)
    pmm = re.search(r"window\.DEATHS_META = (\{[\s\S]*\});\s*$", ps)
    rm = re.search(r"window\.DEATHS_REST = (\{[\s\S]*\});\s*$", rs)
    preview = json.loads(pm.group(1))
    meta = json.loads(pmm.group(1))
    rest = json.loads(rm.group(1))

    # 新增记录入 preview 首位，原 preview 尾部等量移入 rest（保持首屏 50 条）
    new_rows = [lookup[k] for k in new_ids if k in lookup]
    existing_ids = {r[0] for r in preview["rows"]}
    fresh = [r for r in new_rows if r[0] not in existing_ids]
    moved = []
    for r in fresh:
        moved.append(preview["rows"].pop())
    preview["rows"] = fresh + preview["rows"]
    rest_ids = {r[0] for r in rest["rows"]}
    for r in moved:
        if r[0] not in rest_ids:
            rest["rows"].insert(0, r)

    counts = {}
    for row in dd["rows"]:
        for f in row[ci["fields"]] or []:
            counts[f] = counts.get(f, 0) + 1
    meta["total"] = len(dd["rows"])
    meta["dateMax"] = max(r[1] for r in dd["rows"])
    for key in meta.get("fieldCounts", {}):
        meta["fieldCounts"][key] = counts.get(key, 0)

    shutil.copy2(PREVIEW, PREVIEW.parent / f"deaths-preview.js.before-1206-{stamp}")
    shutil.copy2(REST, REST.parent / f"deaths-rest.js.before-1206-{stamp}")
    ps_out = ps[:pmm.start(1)] + dump_compact(meta) + ps[pmm.end(1):]
    ps_out = ps_out[:pm.start(1)] + dump_compact(preview) + ps_out[pm.end(1):]
    write("data/deaths-preview.js", ps_out)
    write("data/deaths-rest.js", rs[:rm.start(1)] + dump_compact(rest) + rs[rm.end(1):])

    # ---------- 4) archive-index ----------
    s = read("archive-data/archive-index.js")
    m = re.search(r"window\.ARCHIVE_INDEX = (\{[\s\S]*\});\s*$", s)
    idx = json.loads(m.group(1))
    y2026 = next(y for y in idx["years"] if y["year"] == "2026")
    y2026["count"] = len(arr)
    y2026["dateMax"] = max(r["date"] for r in arr)
    fc = {}
    for r in arr:
        for f in r.get("fields") or []:
            fc[f] = fc.get(f, 0) + 1
    y2026["fields"] = fc
    ages = [r["age"] for r in arr if isinstance(r.get("age"), (int, float))]
    y2026["avgAge"] = round(sum(ages) / len(ages))
    idx["total"] += len(added)
    write("archive-data/archive-index.js", s[:m.start(1)] + dump_compact(idx) + s[m.end(1):])

    # ---------- 5) obits ----------
    s = read("data/obits.js")
    m = re.search(r"window\.OBITS = (\{[\s\S]*\});\s*$", s)
    obits = json.loads(m.group(1))
    added_obits = []
    for k, v in NEW_OBITS.items():
        if k in obits:
            continue
        v = dict(v)
        v["text"] = v["textCN"]
        obits[k] = v
        added_obits.append(k)
        print("讣告新增:", k)
    if added_obits:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-1206-{stamp}")
        write("data/obits.js", s[:m.start(1)] + dump_pretty(obits) + s[m.end(1):])

    print("\n=== 校验 ===")
    assert all(v.get("textCN") and v.get("textEn") and v.get("text") for v in obits.values())
    print("deaths.js rows =", len(dd["rows"]))
    print("preview rows =", len(preview["rows"]), " rest rows =", len(rest["rows"]))
    print("preview+rest =", len(preview["rows"]) + len(rest["rows"]))
    print("meta total =", meta["total"], " dateMax =", meta["dateMax"])
    print("archive count =", len(arr), " index 2026 =", y2026["count"])
    print("obits =", len(obits))
    print("新增人物 +%d，新增讣告 +%d，备份戳 %s" % (len(added), len(added_obits), stamp))


if __name__ == "__main__":
    main()
