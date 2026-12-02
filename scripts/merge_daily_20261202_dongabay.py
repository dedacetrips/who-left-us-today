#!/usr/bin/env python3
"""补录 12/2 遗漏人物：Dong Abay（菲律宾歌手、Yano 主唱，55 岁）。

来源（均为 2026-12-02 报道）：
- Manila Times：Filipino rock icon Dong Abay dies at 55，家属（妻子 Ninj）确认
- ABS-CBN / GMA News / Inquirer.net / Philstar / Hindustan Times / Radar PH

日期处理：亲属 12/1 16:30 在奎松市家中发现，家属 12/2 公开确认；部分媒体记为 12/2 去世。
本站采用 12-02（家属公开确认日），讣告中如实说明两种时间点，不臆断死因。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
TRANS = ROOT / "data" / "obits_en_translations.json"

PID = "20261202-dong-abay"

PERSON = dict(
    id=PID, date="2026-12-02", name="董·阿拜", nameOrig="Dong Abay",
    country="菲律宾", age=55, fields=["文艺"],
    identity="菲律宾创作歌手、另类摇滚乐队 Yano 创始主唱，1990 年代菲律宾摇滚复兴的代表人物。",
    summary="以融合社会观察、幽默与批判的歌词著称，代表作《Banal Na Aso, Santong Kabayo》《Esem》《Tsinelas》。",
    summaryCN="原名 Westdon Martin Abay，1971 年生于马尼拉；乐队之外投身环保与社会运动，2026 年 12 月 2 日家属确认去世。",
    bio="董·阿拜（Dong Abay），原名 Westdon Martin Abay，1971 年 4 月 5 日生于菲律宾马尼拉，创作歌手、另类摇滚乐队 Yano 的创始主唱，也是 1990 年代菲律宾摇滚复兴运动的重要人物。他在菲律宾大学迪利曼校区求学期间加入演唱抗议歌曲的合唱团 Patatag，1994 年离校全职投入音乐，后于 2006 年返校完成菲律宾研究学位。1993 年，他与吉他手 Eric Gancio、贝斯手 Onie Badiang 组建 Yano；1994 年发行的同名首张专辑成为热门，作品以直白而尖锐的歌词讨论宗教虚伪、政府腐败与普通菲律宾人的日常困境，《Banal Na Aso, Santong Kabayo》《Trapo》《Kumusta Na?》《Esem》《Tsinelas》《Mc'Jo》等歌曲广为流传。在第三张专辑《Tara》录制期间离开 Yano 后，他于 2002 年与 Badiang 组建 Pan，专辑《Parnaso ng Payaso》中的《Hula》获 Awit 奖最佳民谣/流行录音；2005 年推出 EP《Sampol》，2006 年发行专辑《Flipino》，其后还有概念专辑《Rebulto》。2014 年他组建 Dong Abay Music Organization（D.A.M.O.），2017 年发行《Humanidad》。除音乐外，他还涉足诗歌、摄影、装置与行为艺术，创办 Abay School of Songwriting 指导年轻创作者，并出演 Lav Diaz 的《Phantosmia》（2024，威尼斯电影节首映）等独立电影。2012 年，他将自己绑在碧瑶市一棵松树上，抗议为商业开发砍伐松树，引发广泛关注。据奎松市警方报告，亲属于 2026 年 12 月 1 日 16 时 30 分在其奎松市家中发现他；家属随后于 12 月 2 日公开确认其去世，妻子 Ninj Reyes-Abay 向 GMA News 证实。死因未公开。",
    facts=[
        "原名 Westdon Martin Abay，1971 年 4 月 5 日生于马尼拉，菲律宾创作歌手",
        "1993 年组建 Yano，1994 年同名专辑成名，《Banal Na Aso, Santong Kabayo》《Esem》《Tsinelas》等代表作",
        "后组建 Pan 与 D.A.M.O.，作品《Hula》获 Awit 奖，发行《Flipino》《Humanidad》等专辑",
        "2012 年以绑树行为艺术抗议碧瑶市砍伐松树，长期投身环保与社会议题",
        "出演 Lav Diaz《Phantosmia》（2024）等独立电影，创办歌曲创作学校",
        "亲属 12/1 在其奎松市家中发现，家属 12/2 公开确认去世，享年 55 岁，死因未公开",
    ],
    obit=True, portrait=None,
    source="Manila Times / ABS-CBN / GMA News / Inquirer.net / Philstar（2026-12-02）",
    region=None, verified="manual", causeOfDeath=None, causeCategory=None,
    wikipedia="https://en.wikipedia.org/wiki/Dong_Abay",
    identityCN="菲律宾创作歌手、Yano 乐队主唱",
    identityEn="Filipino singer-songwriter, frontman of the band Yano",
)

TEXT_CN = (
    "菲律宾摇滚歌手、Yano 乐队创始主唱董·阿拜（Dong Abay）去世，享年 55 岁。"
    "他的妻子 Ninj Reyes-Abay 于 12 月 2 日向媒体证实：“是的，Dong 已经走了。”\n\n"
    "据奎松市警方报告，亲属于 12 月 1 日下午 4 时 30 分在其奎松市家中发现他；"
    "家属随后于 12 月 2 日公开确认去世。部分媒体将 12 月 2 日记为去世日期。"
    "目前死因尚未公布，家属也未说明守灵与葬礼安排。\n\n"
    "董·阿拜原名 Westdon Martin Abay，1971 年 4 月 5 日生于马尼拉，是 1990 年代菲律宾另类摇滚复兴的代表人物。"
    "1993 年，他与吉他手 Eric Gancio、贝斯手 Onie Badiang 组建 Yano，1994 年发行的同名首张专辑一举成名。"
    "《Banal Na Aso, Santong Kabayo》《Esem》《Tsinelas》《Kumusta Na?》等歌曲以尖锐而不失幽默的歌词，"
    "谈论宗教虚伪、政府腐败与普通人的生活困境，成为一代菲律宾人的共同记忆。\n\n"
    "离开 Yano 后，他先后组建 Pan 与 Dong Abay Music Organization，推出《Flipino》《Humanidad》等专辑，"
    "并持续以诗歌、摄影、装置与行为艺术表达理念。2012 年，他将自己绑在碧瑶市的松树上抗议砍伐，引发广泛关注。"
    "他还创办歌曲创作学校，指导年轻创作者，并出演 Lav Diaz 的《Phantosmia》（2024）等独立电影。"
)

TEXT_EN = (
    "Filipino rock singer and Yano frontman Dong Abay has died at the age of 55. "
    "His wife, Ninj Reyes-Abay, confirmed the news to the media on December 2: "
    "\u201cYes, Dong has passed away.\u201d\n\n"
    "According to a Quezon City Police District report, relatives found him at their home in Quezon City at 4:30 p.m. "
    "on December 1; his family publicly confirmed his death the following day. Some outlets dated the death to December 2. "
    "No cause of death has been disclosed, and the family has not announced wake or funeral arrangements.\n\n"
    "Born Westdon Martin Abay on April 5, 1971, in Manila, he was a defining figure of the Philippine alternative rock "
    "revival of the 1990s. He formed Yano in 1993 with guitarist Eric Gancio and bassist Onie Badiang, and the band's "
    "self-titled 1994 debut became a major hit. Songs such as Banal Na Aso, Santong Kabayo, Esem, Tsinelas and "
    "Kumusta Na? paired sharp, humorous lyrics with commentary on religious hypocrisy, government corruption and "
    "everyday struggles, becoming anthems for a generation.\n\n"
    "After leaving Yano he formed Pan and later the Dong Abay Music Organization, releasing albums including Flipino "
    "and Humanidad, and continued to work through poetry, photography, installation and performance art. In 2012 he "
    "tied himself to a pine tree in Baguio to protest tree-cutting. He also founded a songwriting school and appeared "
    "in independent films including Lav Diaz's Phantosmia (2024)."
)

OBIT = dict(level="官方发布·媒体节选",
            source="Manila Times / ABS-CBN / GMA News（2026-12-02）",
            textCN=TEXT_CN, textEn=TEXT_EN, text=TEXT_CN)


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


def main():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    rows = load_year()
    if any(r.get("id") == PID for r in rows):
        print("人物已存在，跳过"); return
    shutil.copy2(YEAR, YEAR.parent / f"2026.before-dongabay-{stamp}.js")
    rows.append(PERSON)
    rows.sort(key=lambda r: r.get("date", ""), reverse=True)
    save_year(rows)
    print("新增人物:", PERSON["date"], PERSON["name"], PERSON["age"])

    obits = load_obits()
    if PID not in obits:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-dongabay-{stamp}")
        obits[PID] = OBIT
        save_obits(obits)
        trans = json.loads(TRANS.read_text(encoding="utf-8")) if TRANS.exists() else {}
        trans[PID] = TEXT_EN
        TRANS.write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding="utf-8")
        print("新增讣告:", PID)

    assert all(v.get("textCN") and v.get("textEn") and v.get("text") for v in load_obits().values())
    print("完成，备份戳", stamp)


if __name__ == "__main__":
    main()
