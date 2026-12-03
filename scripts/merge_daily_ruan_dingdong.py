#!/usr/bin/env python3
"""补录 阮定东——南京大屠杀幸存者，死期明确为 2026-12-03 早上。

来源：新华社（记者邱冰清，南京 12-03 电）、侵华日军南京大屠杀遇难同胞纪念馆、
央视新闻、中新网。享年 89 岁，1937-05-04 生。1937 年 12 月日军侵占南京时
仅数月大，祖父阮家田为保护他在燕子矶江边被日军刺成重伤、3 天后去世；
2013 年祖父被确认为遇难者、姓名镌刻纪念馆名单墙。阮定东长大后从军报国、
成为军医并立三等功，长期参与证言采集与历史讲述。其去世后在册在世幸存者仅剩 19 位。

死期明确（12-03 早上），符合"严格按实际死亡日期"的收录口径。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
TRANS = ROOT / "data" / "obits_en_translations.json"

PERSON = dict(
    id="20261203-ruan-ding-dong",
    date="2026-12-03",
    name="阮定东",
    nameOrig="Ruan Dingdong",
    country="中国",
    age=89,
    fields=["社科", "军政"],
    identity="南京大屠杀幸存者，从军报国成为一名军医，长年参与幸存者证言采集与历史讲述。",
    summary="He was only months old when Japanese forces occupied Nanjing in December 1937; his grandfather was stabbed while shielding him at the Yanziji riverside and died three days later.",
    summaryCN="祖父阮家田 2013 年被确认为南京大屠杀遇难者、名字镌刻于纪念馆名单墙；他长大后成为军医并立三等功，生前说“有幸存者在，侵略历史想赖是赖不掉的”。",
    bio=(
        "阮定东，1937 年 5 月 4 日生于南京水西门附近的柳叶街，南京大屠杀幸存者。"
        "1937 年 12 月日军进犯南京时，他才几个月大。爷爷阮家田在南京水西门的住房被日本飞机炸毁，"
        "全家六口人逃向江北老家；爷爷抱着他走得慢，没能和全家一道上船。逃到燕子矶江边时，"
        "爷爷为了保护怀中的阮定东，被日本兵刺伤大腿及腹部，因伤势过重，3 天后去世，年仅 47 岁。"
        "2013 年，其祖父阮家田被确认为南京大屠杀遇难者，姓名镌刻于侵华日军南京大屠杀遇难同胞纪念馆的遇难者名单墙。"
        "此后，阮定东长期带领家族成员参与祭奠，并作为幸存者参与证言采集与历史讲述活动。"
        "他生前口述：“1937 年 12 月日本鬼子进入南京，首先是炮火轰炸，到处抢杀……一路逃到燕子矶时，"
        "爷爷抱着我走得慢就遭到了日本鬼子的拦截，用刺刀刺，我的爷爷被刺成重伤，出血太多无法医疗，没几天就去世了。”"
        "长大后，阮定东立志当解放军，成为了一名军医，还曾立下三等功。"
        "老人生前说：“有我们这些幸存者在，侵略历史想赖是赖不掉的。我们回忆这段历史，是要让侵略者承认这段历史、"
        "反省这段历史。”据侵华日军南京大屠杀遇难同胞纪念馆消息，阮定东于 2026 年 12 月 3 日早上离世，享年 89 岁。"
        "截至目前，由南京市侵华日军受害者援助与南京大屠杀历史记忆传承协会登记在册的在世幸存者仅剩 19 位。"
    ),
    facts=[
        "1937 年 5 月 4 日生于南京水西门附近柳叶街，南京大屠杀幸存者",
        "1937 年 12 月日军侵占南京时仅数月大，祖父阮家田为保护他在燕子矶江边被日军刺成重伤、3 天后去世",
        "2013 年祖父阮家田被确认为南京大屠杀遇难者，姓名镌刻于纪念馆遇难者名单墙",
        "长大后从军报国，成为军医并立下三等功",
        "长期带领家族成员参与祭奠，作为幸存者参与证言采集与历史讲述",
        "生前说“有我们这些幸存者在，侵略历史想赖是赖不掉的”",
        "2026 年 12 月 3 日早上离世，享年 89 岁；在册在世幸存者仅剩 19 位",
    ],
    obit=True, portrait=None,
    source="新华社 / 侵华日军南京大屠杀遇难同胞纪念馆 / 央视新闻（2026-12-03）",
    region=None, verified="manual",
    causeOfDeath=None, causeCategory=None,
    wikipedia=None,
    identityCN="南京大屠杀幸存者、军医",
    identityEn="Chinese Nanjing Massacre survivor and military physician",
    bioEn=(
        "Ruan Dingdong, born on 4 May 1937 near Liuye Street by Shuiximen in Nanjing, was a survivor "
        "of the Nanjing Massacre. He was only a few months old when Japanese forces attacked the city "
        "in December 1937. His grandfather Ruan Jiatian's home near Shuiximen was destroyed by Japanese "
        "bombs, and the family of six fled toward their hometown north of the Yangtze. Carrying the "
        "infant Ruan, the grandfather fell behind and missed the boat. At the Yanziji riverside, he "
        "was stabbed in the thigh and abdomen by Japanese soldiers while shielding the baby in his arms, "
        "and died of his wounds three days later, aged 47. In 2013 his grandfather was officially "
        "confirmed as a victim of the Nanjing Massacre, his name inscribed on the memorial hall's wall "
        "of victims. Thereafter Ruan led his family in annual memorial rites and took part as a survivor "
        "in oral testimony collection and historical remembrance. He recalled: 'When the Japanese "
        "devils entered Nanjing in December 1937, there was shelling and killing everywhere... At "
        "Yanziji we were stopped by Japanese soldiers; grandfather was stabbed and bled to death a few "
        "days later.' He grew up determined to serve in the army, became a military physician and was "
        "awarded a third-class merit. 'As long as we survivors are here,' he said, 'the aggressors cannot "
        "deny this history. We remember so that they will admit and reflect on it.' According to the "
        "Memorial Hall of the Victims in Nanjing Massacre by Japanese Invaders, Ruan died on the morning "
        "of 3 December 2026, aged 89. Only 19 registered survivors remain alive."
    ),
    factsEn=[
        "Born 4 May 1937 near Liuye Street, Shuiximen, Nanjing; a Nanjing Massacre survivor",
        "Only months old in December 1937 when his grandfather Ruan Jiatian was stabbed shielding him at Yanziji and died three days later",
        "Grandfather confirmed as a massacre victim in 2013, name inscribed on the memorial wall",
        "Joined the army, became a military physician and earned a third-class merit",
        "Led family memorial rites and took part in oral testimony and historical remembrance",
        "Said: 'As long as we survivors are here, the aggressors cannot deny this history'",
        "Died on the morning of 3 December 2026, aged 89; only 19 registered survivors remain",
    ],
)

OBIT = dict(
    level="官方发布·媒体节选",
    source="新华社 / 侵华日军南京大屠杀遇难同胞纪念馆（2026-12-03）",
    sourceEn="Xinhua News Agency / Memorial Hall of the Victims in Nanjing Massacre by Japanese Invaders (3 December 2026)",
    textCN=(
        "新华社南京 12 月 3 日电（记者邱冰清）——记者从侵华日军南京大屠杀遇难同胞纪念馆获悉，"
        "南京大屠杀幸存者阮定东于 12 月 3 日早上离世，享年 89 岁。"
        "1937 年 12 月，南京被日军侵占时，阮定东才几个月大。爷爷阮家田带着全家逃难至燕子矶的江边时，"
        "被日本兵刺伤了大腿及腹部，因伤势过重，不幸离世。死里逃生的阮定东，长大后选择从军报国，"
        "成为了一名军医，还曾立下三等功。\n\n"
        "老人生前说：“有我们这些幸存者在，侵略历史想赖是赖不掉的。我们回忆这段历史，"
        "是要让侵略者承认这段历史、反省这段历史。”\n\n"
        "阮定东生于 1937 年 5 月 4 日。2013 年，其祖父阮家田被确认为南京大屠杀遇难者，"
        "姓名镌刻于纪念馆遇难者名单墙。此后，阮定东长期带领家族成员参与祭奠，"
        "并作为幸存者参与证言采集与历史讲述活动。截至目前，由南京市侵华日军受害者援助与"
        "南京大屠杀历史记忆传承协会登记在册的在世幸存者仅剩 19 位。"
    ),
    textEn=(
        "NANJING (Xinhua) -- Ruan Dingdong, a survivor of the Nanjing Massacre, died on the morning of "
        "3 December 2026 at the age of 89, according to the Memorial Hall of the Victims in Nanjing "
        "Massacre by Japanese Invaders.\n\n"
        "Ruan was only a few months old when Japanese forces occupied Nanjing in December 1937. His "
        "grandfather Ruan Jiatian was stabbed in the thigh and abdomen by Japanese soldiers while "
        "leading the family to safety at the Yanzi Riverside, and died of his wounds. Having survived "
        "the massacre, Ruan grew up determined to serve his country in the army, becoming a military "
        "physician and earning a third-class merit.\n\n"
        "'As long as we survivors are here, the aggressors cannot deny this history,' he said in his "
        "lifetime. 'We remember this history so that the aggressors will acknowledge and reflect on it.'\n\n"
        "Born on 4 May 1937, Ruan had led his family in memorial rites since his grandfather was "
        "confirmed as a victim of the massacre in 2013, his name inscribed on the memorial wall. "
        "He also took part in oral testimony collection and historical remembrance as a survivor. "
        "Only 19 registered survivors remain alive."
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
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-ruan-{stamp}.js")
        rows.append(dict(PERSON))
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        save_year(rows)
        print("新增人物:", PERSON["date"], PERSON["name"], PERSON["age"])

    obits = load_obits()
    trans = json.loads(TRANS.read_text(encoding="utf-8")) if TRANS.exists() else {}
    if PERSON["id"] in obits:
        print("讣告已存在，跳过")
    else:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-ruan-{stamp}")
        obits[PERSON["id"]] = dict(OBIT)
        trans[PERSON["id"]] = OBIT["textEn"]
        save_obits(obits)
        TRANS.write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding="utf-8")
        print("新增讣告:", PERSON["id"])

    print(f"完成，备份戳 {stamp}")


if __name__ == "__main__":
    main()
