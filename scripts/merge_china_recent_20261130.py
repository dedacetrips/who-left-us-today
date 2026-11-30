#!/usr/bin/env python3
"""补录 11/29–11/30 官方讣告发布的国内逝世人物与双语讣告。

新增：
- 玄英：陕西人民艺术剧院一级导演，11/28 逝世，11/30 剧院发布讣告。
- 王文学：北医三院原副院长、放射病专家，11/17 逝世，11/30 医院发布缅怀文章。

去重：id + 姓名/日期；写前备份 archive-data/2026.js 与 data/obits.js。
字段：归档记录 22 项（与 2026 现有中国籍记录一致）。
讣告：text（中文原文，兼容主站）/ textCN / textEn（英文精译）。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"

NEW = [
    dict(id="20261128-xuan-ying", date="2026-11-28", name="玄英", nameOrig="Xuan Ying",
         country="中国", age=98, fields=["文艺"],
         identity="中国共产党党员、一级导演、陕西人民艺术剧院离休老干部。",
         summary="从革命文艺宣传到扎根三秦拓荒话剧，参与创排多部载入陕西话剧史册的经典剧目。",
         summaryCN="从革命烽火中走来的老文艺战士，扎根陕西话剧七十余载，参与创排《野火春风斗古城》《高山下的花环》等经典剧目。",
         bio="玄英，1928 年 11 月生于山东泰安，1948 年 11 月参加革命工作。先后在新安旅行团、华东新旅歌舞剧团、南京市文工团、南京市文化局艺术科等革命文艺团体从事文艺宣传工作。1958 年 12 月调入陕西人民艺术剧院，长期奋战在剧目创作排演、人才培育一线，1988 年 6 月经组织批准离休。他参与创排《野火春风斗古城》《霓虹灯下的哨兵》《于无声处》《高山下的花环》等载入陕西话剧史册的经典剧目，还担任话剧《驯悍记》导演，多次参加省级以上重大文艺会演。他崇尚质朴自然的艺术表达，执着追寻人物本真与生活实感；德艺双馨、淡泊谦和，把培育青年文艺人才当作义不容辞的使命，手把手扶持一代代青年演职人员成长。2026 年 11 月 28 日 17 时 31 分在上海安详辞世，享年 98 周岁。",
         facts=["1928 年 11 月生于山东泰安，1948 年 11 月参加革命工作",
                "先后在新安旅行团、华东新旅歌舞剧团、南京市文工团从事文艺宣传",
                "1958 年 12 月调入陕西人民艺术剧院，1988 年 6 月离休",
                "参与创排《野火春风斗古城》《霓虹灯下的哨兵》《于无声处》《高山下的花环》，执导《驯悍记》",
                "2026 年 11 月 28 日在上海辞世，享年 98 周岁"],
         obit=None, portrait=None,
         source="陕西人民艺术剧院讣告（2026-11-30）/ 澎湃新闻、凤凰网、北京日报",
         region=None, verified="manual",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="中国话剧导演，陕西人民艺术剧院一级导演、离休老干部",
         identityEn="Chinese theatre director, first-class director and retired cadre of the Shaanxi People's Art Theatre"),
    dict(id="20261117-wang-wenxue", date="2026-11-17", name="王文学", nameOrig="Wang Wenxue",
         country="中国", age=93, fields=["医药"],
         identity="北京大学第三医院原副院长、放射病专家、教授。",
         summary="我国放射病诊治与核辐射医学应急领域的开拓者之一，北医三院五瓣梅花院徽雏形的设计者，逝世后无偿捐献眼角膜。",
         summaryCN="我国放射病诊治、核辐射医学应急领域开拓者之一，从医六十余载，逝世后捐献眼角膜，把光明留在人间。",
         bio="王文学，北京大学第三医院原副院长、放射病专家、教授。1962 年从北京医学院毕业后扎根北医三院，从医六十余载。作为我国放射病诊治、核辐射医学应急领域的开拓者之一，他数十年深耕这一冷门却至关重要的专业领域，长期承担国家核应急医疗保障、放射职业病鉴定等重要工作，为国家公共卫生安全筑牢医疗防线。他潜心治学、笔耕不辍，沉淀下扎实深厚的学术成果。如今广为人知的北医三院五瓣梅花院徽，雏形便出自他手，蛇杖环绕数字「3」、双手托举守护的构图寄托着他对医院的深情。他为人谦和淳朴、豁达向善，行事低调。告别之际，他选择无偿捐献眼角膜。2026 年 11 月 17 日凌晨在北京安详辞世，享年 93 岁。",
         facts=["1962 年毕业于北京医学院，此后长期任职于北京大学第三医院，曾任副院长",
                "我国放射病诊治、核辐射医学应急领域开拓者之一，承担国家核应急医疗保障等工作",
                "北医三院五瓣梅花院徽雏形设计者",
                "逝世后无偿捐献眼角膜",
                "2026 年 11 月 17 日辞世，享年 93 岁"],
         obit=None, portrait=None,
         source="北京大学第三医院《九秩医者 留光人间》（2026-11-30）",
         region=None, verified="manual",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="中国放射病专家、北京大学第三医院原副院长、教授",
         identityEn="Chinese radiation medicine expert, former vice president and professor of Peking University Third Hospital"),
]

NEW_OBITS = {
"20261128-xuan-ying": dict(
  level="官方发布·媒体节选",
  textCN="中国共产党党员、一级导演、陕西人民艺术剧院离休老干部玄英同志，于 2026 年 11 月 28 日 17 时 31 分在上海安详辞世，享年 98 周岁。\n\n玄英同志 1928 年 11 月生于山东泰安，1948 年 11 月参加革命工作，是从革命烽火中走来的老文艺战士。他先后在新安旅行团、华东新旅歌舞剧团、南京市文工团、南京市文化局艺术科等革命文艺团体从事文艺宣传工作，以文艺鼓舞群众、凝聚力量。1958 年 12 月调入陕西人民艺术剧院，自此扎根三秦大地，把全部青春年华与毕生心血奉献给西北话剧事业，长期奋战在剧目创作排演、人才培育一线，1988 年 6 月经组织批准离休。\n\n七十余载革命与艺术征程，他参与创排《野火春风斗古城》《霓虹灯下的哨兵》《于无声处》《高山下的花环》等载入陕西话剧史册的经典剧目，还担任话剧《驯悍记》导演，多次参加省级以上重大文艺会演，塑造出一批有筋骨、有道德、有温度的舞台艺术形象。他崇尚质朴自然的艺术表达，摒弃浮夸炫技，执着追寻人物本真与生活实感，于平实处寄真情、于细微间见功力。\n\n他德艺双馨、淡泊谦和，把培育青年文艺人才当作义不容辞的使命，倾囊传授导表演技艺，手把手扶持一代代青年演职人员成长；离休之后仍情牵剧院发展，积极为剧目创排、剧院建设建言献策。经他悉心指点的众多后辈，如今已成为剧院业务中坚。\n\n讣告称，玄英同志的逝世是陕西人民艺术剧院的重大损失，也是陕西话剧界的重大损失。「戏比天大、扎根人民」的艺术追求，淡泊谦和、提携后学的崇高风范，将持续激励全院文艺工作者坚守艺术理想。\n\n来源：陕西人民艺术剧院讣告（2026 年 11 月 30 日），澎湃新闻、凤凰网、北京日报转载。",
  textEn="Xuan Ying, a member of the Communist Party of China, a first-class director and a retired cadre of the Shaanxi People's Art Theatre, passed away peacefully in Shanghai at 17:31 on November 28, 2026, aged 98.\n\nBorn in Tai'an, Shandong Province, in November 1928, Xuan took part in revolutionary work in November 1948 and was a veteran artist who came out of the fires of revolution. He worked in revolutionary cultural troupes including the New An Traveling Troupe, the East China New Traveling Song and Dance Troupe, the Nanjing Cultural Troupe and the Arts Section of the Nanjing Cultural Bureau, using the arts to inspire and rally the people. In December 1958 he was transferred to the Shaanxi People's Art Theatre, where he devoted his life to theatre in northwest China, working for decades at the front line of production and talent training. He retired with official approval in June 1988.\n\nOver more than seventy years onstage and in the revolutionary cause, he helped create a string of classics in the history of Shaanxi theatre, among them Guerrillas on the Plain, Sentinels Under the Neon Lights, At a Silent Place and Flowers Under the Mountain, and also directed The Taming of the Shrew. He took part in many major provincial and national theatre festivals, creating stage figures of substance, integrity and warmth. He favoured simple, natural expression over flashy technique, always searching for truth in character and life.\n\nA respected artist of both talent and integrity, he regarded the training of young artists as a duty, generously passing on directing and acting skills and supporting generation after generation of performers. Even after retirement he stayed involved in the theatre, offering advice on new productions and institutional development. Many of those he mentored have become the backbone of the company.\n\nThe obituary described his death as a major loss to the Shaanxi People's Art Theatre and to Shaanxi theatre as a whole, adding that his dedication to the art and to the people, and his modesty in nurturing younger artists, will continue to inspire the company.\n\nSource: obituary of the Shaanxi People's Art Theatre, November 30, 2026; reported by The Paper, Ifeng and Beijing Daily.",
  source="陕西人民艺术剧院讣告（2026-11-30）/ 澎湃新闻、凤凰网、北京日报"),
"20261117-wang-wenxue": dict(
  level="官方发布·媒体节选",
  textCN="北京大学第三医院原副院长、放射病专家王文学教授，于 2026 年 11 月 17 日凌晨安详辞世，享年 93 岁。\n\n1962 年，王文学从北京医学院毕业，自此扎根北医三院，从医六十余载，初心从未离场。作为我国放射病诊治、核辐射医学应急领域的开拓者之一，他数十年深耕这一冷门却至关重要的专业领域，长期承担国家核应急医疗保障、放射职业病鉴定等重要工作，默默为国家公共卫生安全筑牢坚实的医疗防线。从医六十余载，他潜心治学、笔耕不辍，沉淀下扎实深厚的学术成果，为学科发展积蓄了宝贵财富。\n\n温润多才、心怀热忱的王文学，还是北医三院院徽的最初设计者：如今广为人知的五瓣梅花院徽，雏形便出自他手，蛇杖环绕数字「3」、双手托举守护的构图，寄托着他对医院深沉绵长的热爱。他为人谦和淳朴、豁达向善，行事低调，温润热忱，以数十年的言行风骨温暖与感召着身边众人。\n\n行医一世，初心如一。九秩人生，他始终笃信医者的本分便是敬佑生命、成全他人。告别之际，他选择无偿捐献眼角膜，不带走世间一物，以这份跨越生死的馈赠把光明留在人间，让善意继续流转。「一生从医、一生向善，生于杏林、归于大爱」，是他为自己纯粹赤诚的医者一生画上的句点。\n\n来源：北京大学第三医院《九秩医者 留光人间——缅怀王文学教授》（2026 年 11 月 30 日）。",
  textEn="Professor Wang Wenxue, former vice president of Peking University Third Hospital and an expert on radiation sickness, passed away peacefully in the early hours of November 17, 2026, aged 93.\n\nAfter graduating from Beijing Medical College in 1962, Wang devoted himself to Peking University Third Hospital for more than six decades, never wavering in his original purpose. As one of the pioneers in China's diagnosis and treatment of radiation sickness and in nuclear-radiation medical emergency response, he worked for decades in a field both specialized and vital, shouldering such duties as national nuclear emergency medical support and the assessment of radiation-related occupational illness, quietly strengthening the country's public-health defences. Across a career of more than sixty years he pursued scholarship diligently and wrote steadily, building a solid body of academic work that enriched his discipline.\n\nGentle and gifted, Wang was also the original designer of the hospital's emblem: the widely recognized five-petalled plum blossom began with a sketch of his, its rod of Asclepius encircling the number 3 and a pair of hands lifting a symbol of protection, expressing his deep affection for the hospital. Humble, open-hearted and unassuming, he warmed and inspired those around him through decades of conduct.\n\nHe believed to the end that a doctor's duty is to reverence life and help others. At his passing he chose to donate his corneas, taking nothing with him and leaving the gift of sight behind, letting kindness continue beyond death. \"A life in medicine, a life of goodness; born to the healing arts, returned to great love\" was the final sentence of a pure and wholehearted medical life.\n\nSource: Peking University Third Hospital, \"A Nonagenarian Healer, Light Left Behind — In Memory of Professor Wang Wenxue,\" November 30, 2026.",
  source="北京大学第三医院《九秩医者 留光人间》（2026-11-30）"),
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
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-china-recent-{stamp}.js")
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        save_year(rows)

    obits = load_obits()
    added_obits = [k for k, v in NEW_OBITS.items() if k not in obits]
    for k in added_obits:
        v = dict(NEW_OBITS[k]); v["text"] = v["textCN"]
        obits[k] = v
        print("新增讣告:", k)
    if added_obits:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-china-recent-{stamp}")
        save_obits(obits)

    assert all(v.get("textCN") and v.get("textEn") and v.get("text")
               for v in load_obits().values()), "讣告字段不完整"
    print(f"完成：人物 +{len(added)}，讣告 +{len(added_obits)}；备份戳 {stamp}")


if __name__ == "__main__":
    main()
