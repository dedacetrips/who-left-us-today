#!/usr/bin/env python3
"""补录 Jiro Tsunoda（角田次郎）——死期明确为 2026-12-02 深夜。

经死期核查：仅收录实际死亡日期落在 12-02/12-03 的人物。
- Jiro Tsunoda：日本共同社/每日新闻 12-03 报道，家属证实 12-02（周三）深夜
  因喉癌在东京医院去世，90 岁。死期明确 → 收录，按 12-02 归档。
  《恐怖新闻》(Kyofu Shinbun) 作者，1970 年代日本神秘漫画热潮引领者。

排除（报道在这两天但死期更早）：Isaac Roosevelt(11-28)、Nami Akimoto(11-29)、
Thomas Noguchi(约11-29)、Sho Sekihara(11-29)；死期未披露：Chi McBride/叶俭/加藤諦三。

讣告为媒体报道级（非官方讣告），据每日新闻/Kyodo 原文撰写，不编造。
"""
import json, shutil, sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
TRANS = ROOT / "data" / "obits_en_translations.json"

PERSON = dict(
    id="20261202-jiro-tsunoda",
    date="2026-12-02",
    name="角田次郎",
    nameOrig="Jiro Tsunoda",
    country="日本",
    age=90,
    fields=["文艺"],
    identity="日本漫画家，以《恐怖新闻》引领 1970 年代日本神秘漫画热潮。",
    summary="Kyofu Shinbun (Terror Newspaper), in which a schoolboy receives a midnight newspaper foretelling the next day's accident and loses 100 days of life with each issue, sparked Japan's occult manga boom in the 1970s.",
    summaryCN="1955 年出道，曾与手冢治虫、赤冢不二夫同为常盘庄年轻漫画家群体成员；1982 年出版超自然现象专著。",
    bio=(
        "角田次郎（Jiro Tsunoda），日本漫画家，1955 年出道，是 1970 年代日本神秘（Occult）漫画热潮的代表人物。"
        "他出生于东京，出道后加入聚集于东京常盘庄（Tokiwaso）的年轻漫画家群体，与手冢治虫、赤冢不二夫等知名漫画家为邻。"
        "其代表作《恐怖新闻》（Kyofu Shinbun，又译《恐怖报纸》）讲述一名中学生午夜收到一份预言次日将发生事故的报纸，"
        "而每读一期便会折寿一百天；该作于 1970 年代在日本掀起神秘漫画风潮。"
        "角田对超自然现象有浓厚兴趣，1982 年出版了相关主题的专著。其弟广（Hiro Tsunoda）是音乐人。"
        "据家属透露，角田次郎因喉癌于 2026 年 12 月 2 日（周三）深夜在东京一家医院去世，享年 90 岁。"
    ),
    facts=[
        "日本漫画家，1955 年出道，1970 年代神秘漫画热潮代表人物",
        "代表作《恐怖新闻》（Kyofu Shinbun），讲述每读一期折寿百日的预言报纸",
        "出生于东京，曾与手冢治虫、赤冢不二夫同为常盘庄年轻漫画家群体成员",
        "1982 年出版超自然现象主题专著",
        "其弟 Hiro Tsunoda 为音乐人",
        "2026 年 12 月 2 日深夜因喉癌在东京医院去世，享年 90 岁",
    ],
    obit=True, portrait=None,
    source="Kyodo / The Mainichi（2026-12-03）",
    region=None, verified="manual",
    causeOfDeath="喉癌", causeCategory="疾病",
    wikipedia=None,
    identityCN="日本漫画家、《恐怖新闻》作者",
    identityEn="Japanese manga artist, creator of Kyofu Shinbun (Terror Newspaper)",
    bioEn=(
        "Jiro Tsunoda was a Japanese manga artist who debuted in 1955 and became a leading figure "
        "of Japan's occult manga boom in the 1970s. Born in Tokyo, he joined the circle of young "
        "manga artists who gathered at the Tokiwaso apartment building, where well-known artists "
        "such as Osamu Tezuka and Fujio Akatsuka lived. His hit work Kyofu Shinbun (Terror "
        "Newspaper) tells of a schoolboy who receives a newspaper at midnight describing an "
        "accident that will happen the next day, with each issue he reads taking 100 days off his "
        "life; it sparked a wave of occult comics in 1970s Japan. His strong interest in psychic "
        "phenomena led him to publish a book on the subject in 1982. His younger brother, Hiro "
        "Tsunoda, is a musician. According to his family, Tsunoda died of laryngeal cancer late "
        "on Wednesday, 2 December 2026, at a Tokyo hospital. He was 90."
    ),
    factsEn=[
        "Japanese manga artist who debuted in 1955 and led Japan's 1970s occult manga boom",
        "Best known for Kyofu Shinbun (Terror Newspaper), about a prophetic newspaper that costs 100 days of life per issue",
        "Born in Tokyo; part of the Tokiwaso circle alongside Osamu Tezuka and Fujio Akatsuka",
        "Published a book on psychic phenomena in 1982",
        "His younger brother Hiro Tsunoda is a musician",
        "Died of laryngeal cancer late on 2 December 2026 at a Tokyo hospital, aged 90",
    ],
)

OBIT = dict(
    level="媒体报道·家属证实",
    source="Kyodo / The Mainichi（2026-12-03）",
    sourceEn="Kyodo News / The Mainichi (3 December 2026)",
    textCN=(
        "共同社东京 12 月 3 日电——据家属透露，以超自然题材作品引领 1970 年代日本神秘漫画热潮的漫画家"
        "角田次郎（Jiro Tsunoda），因喉癌于 12 月 2 日（周三）深夜在东京一家医院去世，享年 90 岁。\n\n"
        "角田次郎出生于东京，1955 年出道，曾加入聚集于东京常盘庄的年轻漫画家群体，"
        "与手冢治虫、赤冢不二夫等知名漫画家为邻。其代表作《恐怖新闻》（Kyofu Shinbun）讲述一名中学生"
        "午夜收到一份预言次日将发生事故的报纸，而每读一期便会折寿一百天，该作于 1970 年代在日本掀起"
        "神秘漫画风潮。角田对超自然现象有浓厚兴趣，1982 年出版了相关主题的专著。其弟广（Hiro Tsunoda）"
        "是音乐人。"
    ),
    textEn=(
        "TOKYO (Kyodo) -- Jiro Tsunoda, a manga artist whose tales of the supernatural led an "
        "occult comics boom in Japan in the 1970s, has died at a Tokyo hospital, his family said. "
        "He was 90.\n\n"
        "Tsunoda, known for his hit work \"Kyofu Shinbun\" (Terror Newspaper), died of laryngeal "
        "cancer late Wednesday, according to his family. In \"Kyofu Shinbun,\" a schoolboy receives "
        "a newspaper at midnight describing an accident that will happen the next day. Each issue "
        "he reads is said to take 100 days off his life.\n\n"
        "Born in Tokyo, Tsunoda made his debut in 1955 and joined a circle of young manga artists "
        "who gathered at Tokiwaso, a Tokyo apartment building where well-known manga artists such "
        "as Osamu Tezuka and Fujio Akatsuka lived. Tsunoda's strong interest in psychic phenomena "
        "led him to publish a book on the topic in 1982. His younger brother, Hiro Tsunoda, is a "
        "musician."
    ),
)
OBIT["text"] = OBIT["textCN"]


def load_year():
    t = YEAR.read_text(encoding="utf-8")
    return json.loads(t[t.find("["):t.rfind("]") + 1])


def save_year(rows):
    header = ("// 2026 年逝世人物（已合并线上精选表完整字段，2026-12-03 增量更新；"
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
    if PERSON["id"] in ids:
        print("人物已存在，跳过:", PERSON["name"])
    else:
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-jiro-{stamp}.js")
        rows.append(dict(PERSON))
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        save_year(rows)
        print("新增人物:", PERSON["date"], PERSON["name"], PERSON["age"])

    obits = load_obits()
    trans = json.loads(TRANS.read_text(encoding="utf-8")) if TRANS.exists() else {}
    if PERSON["id"] in obits:
        print("讣告已存在，跳过")
    else:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-jiro-{stamp}")
        obits[PERSON["id"]] = dict(OBIT)
        trans[PERSON["id"]] = OBIT["textEn"]
        save_obits(obits)
        TRANS.write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding="utf-8")
        print("新增讣告:", PERSON["id"])

    print(f"完成，备份戳 {stamp}")


if __name__ == "__main__":
    main()
