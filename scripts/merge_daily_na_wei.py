#!/usr/bin/env python3
"""补录 那威（叶赫那拉·声威）——按公布日 2026-12-03 归档。

死期核查：12-03 多家媒体（新京报/现代快报/英达确认）报道其去世，死因心血管疾病，
终年 58 岁。但**具体死亡日期未披露**（百科仅写"2026 年 12 月"，商务负责人称
"后续将发布官方通告"）。按用户决定"按公布日 12-03 收"，来源与生平中明确标注
死期未披露，不编造具体死亡日期。

身份：中国内地主持人、演员、五子棋棋手，中国连珠开拓者、五子棋荣誉九段，
2017 年 9 月任国际连珠联盟名誉主席。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
TRANS = ROOT / "data" / "obits_en_translations.json"

PERSON = dict(
    id="20261203-na-wei",
    date="2026-12-03",
    name="那威",
    nameOrig="Na Wei",
    country="中国",
    age=58,
    fields=["传媒", "影视", "体育"],
    identity="中国内地主持人、演员、五子棋棋手，中国连珠开拓者、五子棋荣誉九段。",
    summary="Known for his sharp wit and trademark suspenders, he hosted programs including Shuoba and Na Xiaozui, and was a pioneer of Chinese renju (five-in-a-row).",
    summaryCN="1968 年生于吉林长春，毕业于哈尔滨工业大学；主持《说吧》《那小嘴》《阳光大道》等节目，是中国连珠运动开拓者、五子棋荣誉九段。12-03 媒体公布其因心血管疾病去世，终年 58 岁，具体死期未披露。",
    bio=(
        "那威（叶赫那拉·声威），1968 年 1 月 30 日生于吉林省长春市，毕业于哈尔滨工业大学，"
        "中国内地主持人、演员、五子棋棋手。他身形魁梧、谈吐风趣，以背带裤形象和犀利点评为观众熟知，"
        "曾主持凤凰卫视《说吧》、旅游卫视《那小嘴》、中央电视台《阳光大道》、北京卫视《才高八斗》《越猜越开心》"
        "《男人世界》等多档节目。\n\n"
        "主持人身份之外，那威是中国连珠（五子棋）的开拓者，被授予五子棋荣誉九段。"
        "自 20 世纪 90 年代初期以来，他对连珠在中国的普及与发展、尤其在北京地区的推动作出积极贡献，"
        "也为中国连珠融入国际行列、加强国际交流作出贡献。1996 年，他开始主持《黑白世界》连珠讲座。"
        "2017 年 9 月任国际连珠联盟名誉主席，生前任中国职工文化体育协会棋牌分会顾问。\n\n"
        "演员生涯中，他出演过《大内密探灵灵狗》《警察故事2013》《异人之下》《家和万事兴之双喜临门》"
        "《带着孩子结婚》《丁香花开》《地下交通站》等影视作品，近年来在《正阳门下小女人》《精英律师》"
        "《一场遇见爱情的旅行》《鸣龙少年》《共饮一江水》等剧中客串，并参演电影《风味快餐车》《人间一天》"
        "《改邪归正》《忽如一夜春风来》等。2025 年自编自导自演电影《猫心鼠胆》；2026 年参演英达执导的话剧"
        "《钦差大臣》，同年 11 月 14、15 日仍在演出。其个人社交媒体最后一条视频更新于 2026 年 10 月 30 日，"
        "内容为请学五子棋的学生吃饭。\n\n"
        "2026 年 12 月 3 日，社交平台有博主发文悼念，晚间现代快报记者致电其微博工作联系人何小姐，"
        "对方称消息属实；新京报经多方交叉核实，其好友称已从家属处确认那威去世；与那威关系交好的英达确认，"
        "他因心血管疾病去世，终年 58 岁。其商务负责人表示具体情况不便透露、后续将发布官方通告。"
        "截至本条归档时，**具体死亡日期未披露**，公开资料仅记其卒于 2026 年 12 月。"
    ),
    facts=[
        "1968 年 1 月 30 日生于吉林长春，毕业于哈尔滨工业大学；中国内地主持人、演员、五子棋棋手",
        "主持《说吧》《那小嘴》《男人世界》《阳光大道》《才高八斗》等节目，以背带裤形象与犀利点评著称",
        "中国连珠（五子棋）开拓者、五子棋荣誉九段，1996 年主持《黑白世界》连珠讲座",
        "2017 年 9 月任国际连珠联盟名誉主席，生前任中国职工文化体育协会棋牌分会顾问",
        "参演《精英律师》《鸣龙少年》《异人之下》《地下交通站》及电影《改邪归正》《忽如一夜春风来》等",
        "2026 年参演英达执导话剧《钦差大臣》，11 月 14、15 日仍在演出",
        "12-03 媒体公布死讯，英达确认因心血管疾病去世，终年 58 岁；具体死亡日期未披露",
    ],
    obit=True, portrait=None,
    source="新京报 / 现代快报 / 北京日报·艺绽 / 腾讯新闻（2026-12-03，具体死期未披露）",
    region=None, verified="manual",
    causeOfDeath="心血管疾病", causeCategory="疾病",
    wikipedia=None,
    identityCN="主持人、演员、五子棋棋手",
    identityEn="Chinese television host, actor and renju (five-in-a-row) player",
    bioEn=(
        "Na Wei (Yehenara Shengwei), born on 30 January 1968 in Changchun, Jilin Province, was a "
        "Chinese television host, actor and renju (five-in-a-row) player. A graduate of Harbin "
        "Institute of Technology, he was widely recognised for his burly build, sharp commentary "
        "and trademark suspenders. He hosted numerous programmes, including Shuoba on Phoenix "
        "TV, Na Xiaozui on Travel Channel, Yangguang Dadao on CCTV, and several shows on Beijing "
        "TV.\n\n"
        "Beyond broadcasting, Na was a pioneer of renju in China and was awarded an honorary "
        "ninth dan in the game. From the early 1990s he promoted renju across China, especially "
        "in Beijing, and helped bring the Chinese renju community into international competition. "
        "In 1996 he began hosting the Heibai Shijie renju lecture series. He became honorary "
        "president of the International Renju Federation in September 2017 and served as an "
        "adviser to the chess and card branch of the China Employee Culture and Sports Association.\n\n"
        "As an actor he appeared in films and series including The Inspector Wears Skirts, Police "
        "Story 2013, Under One Person, Di Xia Jiao Tong Zhan, The Elite Lawyer, Drawing Sword and "
        "Fei Chang Feng Wei, among many others. In 2026 he performed in Ying Da's stage play The "
        "Inspector General, still on stage on 14 and 15 November. His last social media post, on "
        "30 October 2026, showed him treating his renju students to a meal.\n\n"
        "On 3 December 2026, tributes appeared on social media. That evening a work contact told "
        "Modern Express the news was true, and Beijing News confirmed the death through multiple "
        "sources, with a friend saying the family had confirmed it. Ying Da, a close friend, said "
        "Na died of cardiovascular disease, aged 58. His business representative said details "
        "were inconvenient to disclose and that an official announcement would follow. As of this entry, "
        "the exact date of death has not been disclosed; public records give only December 2026."
    ),
    factsEn=[
        "Born 30 January 1968 in Changchun, Jilin; graduate of Harbin Institute of Technology; host, actor and renju player",
        "Hosted Shuoba, Na Xiaozui, Men Ren Shijie, Yangguang Dadao and other programmes; known for suspenders and sharp wit",
        "Pioneer of Chinese renju, honorary ninth dan; began the Heibai Shijie renju lecture series in 1996",
        "Honorary president of the International Renju Federation from September 2017",
        "Acted in The Elite Lawyer, Minglong Shaonian, Under One Person and films including Gaixie Guizheng",
        "Performed in Ying Da's stage play The Inspector General in November 2026",
        "Death announced 3 December 2026; friend Ying Da said he died of cardiovascular disease, aged 58; exact date undisclosed",
    ],
)

OBIT = dict(
    level="媒体报道·多方核实",
    source="新京报 / 现代快报 / 北京日报·艺绽 / 腾讯新闻（2026-12-03）",
    sourceEn="Beijing News, Modern Express, Beijing Daily, Tencent News (3 December 2026)",
    textCN=(
        "12 月 3 日，社交平台有博主发文悼念主持人、演员那威。当晚 8 时，现代快报记者致电那威个人微博页面"
        "标注的工作联系人何小姐，对方遗憾表示消息属实，目前没时间接受采访。\n\n"
        "新京报记者经多方交叉核实获悉，知名男主持人、演员那威去世。那威好友告诉记者，他已从那威家属处"
        "确认了去世的消息。记者就此事向那威商务负责人求证，对方表示目前具体情况不便透露，后续将发布官方通告。"
        "另据和那威关系交好的英达确认，那威因心血管疾病去世，终年 58 岁。\n\n"
        "那威，1968 年 1 月 30 日生于吉林省长春市，毕业于哈尔滨工业大学，中国内地主持人、演员、五子棋棋手，"
        "生前任中国职工文化体育协会棋牌分会顾问，2017 年 9 月任国际连珠联盟名誉主席。"
        "曾主持《说吧》《那小嘴》《男人世界》《阳光大道》等多档节目，1996 年开始主持《黑白世界》连珠讲座，"
        "是中国连珠的开拓者、五子棋荣誉九段。\n\n"
        "截至本条归档时，公开报道与资料**未披露具体死亡日期**，仅记其卒于 2026 年 12 月。"
    ),
    textEn=(
        "On 3 December 2026, tributes to television host and actor Na Wei appeared on social media. "
        "That evening, a work contact listed on his Weibo page told Modern Express the news was "
        "true, though she had no time for an interview.\n\n"
        "Beijing News confirmed the death of the well-known host and actor through multiple sources. "
        "A friend told the newspaper he had confirmed it with Na's family. His business "
        "representative said details were inconvenient to disclose and that an official "
        "announcement would follow. Ying Da, a close friend, confirmed that Na died of "
        "cardiovascular disease, aged 58.\n\n"
        "Born on 30 January 1968 in Changchun, Jilin Province, Na graduated from Harbin Institute "
        "of Technology. He was a host, actor and renju player, an adviser to the chess and card "
        "branch of the China Employee Culture and Sports Association, and from September 2017 "
        "honorary president of the International Renju Federation. He hosted programmes including "
        "Shuoba, Na Xiaozui, Men Ren Shijie and Yangguang Dadao, and began the Heibai Shijie renju "
        "lecture series in 1996, becoming a pioneer of the game in China and an honorary ninth dan.\n\n"
        "As of this entry, the exact date of his death has not been disclosed in public reports; "
        "records give only December 2026."
    ),
)
OBIT["text"] = OBIT["textCN"]


def load_year():
    t = YEAR.read_text(encoding="utf-8")
    return json.loads(t[t.find("["):t.rfind("]") + 1])


def save_year(rows):
    header = ("// 2026 年逝世人物（已合并线上精选表完整字段，2026-12-04 增量更新；"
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
    if PERSON["id"] in {r.get("id") for r in rows}:
        print("人物已存在，跳过:", PERSON["name"])
    else:
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-nowei-{stamp}.js")
        rows.append(dict(PERSON))
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        save_year(rows)
        print("新增人物:", PERSON["date"], PERSON["name"], PERSON["age"])

    obits = load_obits()
    trans = json.loads(TRANS.read_text(encoding="utf-8")) if TRANS.exists() else {}
    if PERSON["id"] in obits:
        print("讣告已存在，跳过")
    else:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-nowei-{stamp}")
        obits[PERSON["id"]] = dict(OBIT)
        trans[PERSON["id"]] = OBIT["textEn"]
        save_obits(obits)
        TRANS.write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding="utf-8")
        print("新增讣告:", PERSON["id"])
    print(f"完成，备份戳 {stamp}")


if __name__ == "__main__":
    main()
