#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""补录诗人江一苇（本名李金奎）及讣告（据官方讣告与公开报道，不编造）。

江一苇：中国作家协会会员、第四届「甘肃诗歌八骏」、甘肃优秀诗人，
本名李金奎，1982 年 6 月生于甘肃渭源，基层医务工作者（渭源县田家河乡卫生院）。
2026 年 12 月 3 日因病抢救无效在甘肃渭源逝世，终年 44 岁。
来源：甘肃省作家协会 2026-12-04 讣告、澎湃新闻、极目新闻。
本站按官方讣告口径 44 岁（个别媒体作 45 岁，不采用）。

注意：首页约定 summary=中文、summaryEn=英文；档案约定 summary=英文、summaryCN=中文。
本脚本直接把英文摘要写入 summaryEn，避免语言错配。
"""
import json
import re
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PERSON = dict(
    id="20261203-jiang-yiwei",
    date="2026-12-03",
    name="江一苇",
    nameOrig="Jiang Yiwei",
    country="中国",
    age=44,
    fields=["文艺"],
    identityCN="中国作家协会会员、诗人，第四届「甘肃诗歌八骏」之一",
    identityEn="Chinese poet and member of the China Writers Association",
    summaryCN=("扎根陇中乡土，以质朴澄澈的诗书写渭水山川与普通众生的悲欢，"
               "曾获徐志摩诗歌奖、华文青年诗人奖等多项大奖；2026 年 12 月 3 日因病逝世，终年 44 岁。"),
    summaryEn=("A poet rooted in the rural landscapes of central Gansu, whose plain and lucid verses "
               "chronicle ordinary lives and the emotions of everyday people. A member of the China "
               "Writers Association, he won the Xu Zhimo Poetry Prize and the Chinese-language Young "
               "Poet Award. He died of illness on 3 December 2026, aged 44."),
    bio=("江一苇，本名李金奎，1982 年 6 月生于甘肃渭源，中国作家协会会员、诗人，第四届「甘肃诗歌八骏」之一。"
         "他长期坚守基层医务岗位，生前在甘肃定西渭源县田家河乡卫生院工作，一边行医守护乡里，一边潜心文学创作。"
         "他 2010 年开始诗歌创作，2011 年起发表作品，2021 年加入中国作家协会，诗作散见于《诗刊》《人民文学》"
         "《星星》等数十家刊物，并曾参加《诗刊》社第三十四届青春诗会。先后获《诗刊》诗歌阅读馆 2017 年度"
         "（第二届）十大好诗奖、第四届「中国·天水」李杜诗歌奖、《诗探索》第十九届华文青年诗人奖、"
         "第六届中国徐志摩诗歌奖、甘肃省第八届黄河文学奖等多项奖项，出版诗集《摸天空》《献诗》，"
         "部分诗作被译成外文。其诗歌质朴纯粹、澄澈沉静，立足渭水山川与乡土烟火，聚焦普通众生的日常与悲欢，"
         "以温润克制的文字书写乡土肌理、人间温情与生命哲思。代表作《墓志铭》写道：「我的一生只在做两件事："
         "写诗和原谅别人。写诗是为了有借口活着，原谅别人是为了原谅自己。」2026 年 12 月 3 日，"
         "江一苇因病抢救无效在甘肃渭源逝世，终年 44 岁。"),
    bioEn=("Jiang Yiwei, originally named Li Jinkui, was born in June 1982 in Weiyuan, Gansu. "
           "A poet and member of the China Writers Association, he was named one of the fourth cohort of "
           "Gansu's \u201cEight Finest Poets\u201d. He worked for years as a grassroots medical worker at the "
           "Tianjiahe Township Health Centre in Weiyuan, serving his community by day and writing poetry "
           "in his spare time. He began writing poetry in 2010 and published from 2011, joining the China "
           "Writers Association in 2021. His poems appeared in dozens of journals including Poetry Monthly, "
           "People's Literature and Stars, and he attended the 34th Youth Poetry Conference hosted by "
           "Poetry Monthly. He won numerous awards, among them the Xu Zhimo Poetry Prize, the Chinese-language "
           "Young Poet Award, the Li-Du Poetry Award and the Yellow River Literature Award, and published "
           "the collections Touching the Sky and Offerings, with some works translated into foreign languages. "
           "His poetry, plain and lucid, is rooted in the landscapes and everyday life of rural Gansu. "
           "He died of illness in Weiyuan on 3 December 2026, aged 44."),
    facts=[
        "本名李金奎，1982 年 6 月生于甘肃渭源，基层医务工作者，生前任职渭源县田家河乡卫生院",
        "2010 年开始诗歌创作，2011 年起发表作品，2021 年加入中国作家协会",
        "参加《诗刊》社第三十四届青春诗会，诗作见于《诗刊》《人民文学》《星星》等",
        "获第六届中国徐志摩诗歌奖、《诗探索》华文青年诗人奖、李杜诗歌奖、甘肃省黄河文学奖等",
        "获评第四届「甘肃诗歌八骏」，出版诗集《摸天空》《献诗》，部分诗作译介到国外",
        "代表作《墓志铭》广为流传，诗句「写诗是为了有借口活着，原谅别人是为了原谅自己」",
        "2026 年 12 月 3 日因病抢救无效在甘肃渭源逝世，终年 44 岁",
    ],
    factsEn=[
        "Originally named Li Jinkui; born June 1982 in Weiyuan, Gansu; grassroots medical worker at Tianjiahe Township Health Centre",
        "Began writing poetry in 2010, published from 2011, joined the China Writers Association in 2021",
        "Attended the 34th Youth Poetry Conference; poems featured in Poetry Monthly, People's Literature and Stars",
        "Won the Xu Zhimo Poetry Prize, Chinese-language Young Poet Award, Li-Du Poetry Award and Yellow River Literature Award",
        "Named among Gansu's \u201cEight Finest Poets\u201d; published Touching the Sky and Offerings; works translated abroad",
        "His poem Epitaph is widely known, including the line about writing poetry as an excuse to live",
        "Died of illness in Weiyuan, Gansu on 3 December 2026, aged 44",
    ],
    obit=True,
    portrait=None,
    source="甘肃省作家协会讣告 / 澎湃新闻 / 极目新闻（2026-12-03～04）",
)

OBIT = dict(
    level="官方讣告·媒体节选",
    source="甘肃省作家协会 2026-12-04 讣告 / 澎湃新闻 / 极目新闻",
    textCN=("中国作家协会会员、第四届甘肃诗歌八骏、甘肃省优秀诗人江一苇同志（本名李金奎），"
            "因病抢救无效，于 2026 年 12 月 3 日在甘肃渭源逝世，终年 44 岁。\n\n"
            "江一苇同志生于陇中、扎根故土，一生兼具仁心与诗心。长期以来，他坚守基层医务岗位，"
            "默默服务乡里、守护一方民生康健；工作之余潜心文学创作，数十年来笔耕不辍，深耕乡土诗歌领域，"
            "是陇原大地成长起来的优秀青年诗人。\n\n"
            "江一苇同志诗歌风格质朴纯粹、澄澈沉静，立足渭水山川、乡土烟火，聚焦普通众生的日常与悲欢，"
            "以温润克制的文字书写乡土肌理、人间温情与生命哲思，跳出浮华矫饰，形成独树一帜的个人诗学特质。"
            "曾参加《诗刊》社第三十四届青春诗会，获《诗刊》阅读馆 2017 年度（第二届）十大好诗奖、"
            "第四届「中国·天水」李杜诗歌奖、《诗探索》第十九届华文青年诗人奖、第六届中国徐志摩诗歌奖、"
            "甘肃省第八届黄河文学奖等多项奖项，出版《摸天空》《献诗》等多部诗集，作品被广泛收录、广为传播，"
            "深受诗坛同仁与读者认可。\n\n"
            "江一苇同志为人朴实正直、谦和低调，待人真诚热忱、温润坦荡；创作坚守初心、悲悯仁厚。"
            "正值创作鼎盛之年，却骤然辞世，英年早逝、文星陨落，是甘肃文坛、西部诗坛的重大损失。"
            "诗存山海，风骨长存。"),
    textEn=("Jiang Yiwei (born Li Jinkui), a member of the China Writers Association, one of Gansu's "
            "\u201cEight Finest Poets\u201d and an outstanding poet of the province, died of illness in Weiyuan, "
            "Gansu on 3 December 2026, aged 44, after emergency treatment failed.\n\n"
            "Born in central Gansu and deeply rooted in his homeland, he embodied both a healer's "
            "compassion and a poet's sensibility. For years he held a grassroots medical post, quietly "
            "serving his village and safeguarding local health, while devoting his spare time to literary "
            "creation. He wrote steadily for decades in the field of rural poetry and became one of the "
            "finest young poets to emerge from Gansu.\n\n"
            "His poetry was plain and pure, lucid and still, rooted in the mountains and rivers of the "
            "Wei River valley and the smoke and fire of rural life. Focusing on the everyday joys and "
            "sorrows of ordinary people, he wrote of local texture, human warmth and the philosophy of "
            "life in warm, restrained language, free of flashy ornament, forging a distinctive poetic voice. "
            "He attended the 34th Youth Poetry Conference hosted by Poetry Monthly and won many awards, "
            "including the Xu Zhimo Poetry Prize, the Chinese-language Young Poet Award, the Li-Du Poetry "
            "Award and the Yellow River Literature Award. He published collections such as Touching the "
            "Sky and Offerings, widely anthologised and read.\n\n"
            "He was simple and upright, humble and low-key, sincere and warm in dealing with others, and "
            "steadfast and compassionate in his writing. His sudden death at the height of his creative "
            "powers is a great loss to Gansu's and western China's literary circles. His poems endure, "
            "and so does his integrity."),
)


def dump_pretty(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)


def dump_compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def write(path, text):
    (ROOT / path).write_text(text, encoding="utf-8")


def main():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    pid = PERSON["id"]

    # ---------- 1) archive-data/2026.js ----------
    s = read("archive-data/2026.js")
    m = re.search(r"window\.ARCHIVE_2026\s*=\s*(\[[\s\S]*\])\s*;?\s*$", s)
    arr = json.loads(m.group(1))
    if any(x["id"] == pid for x in arr):
        print("档案已存在，跳过")
        return
    rec = dict(PERSON)
    rec["identity"] = rec["identityCN"]
    rec["summary"] = rec["summaryEn"]   # 档案 summary = 英文摘要
    rec["summaryCN"] = PERSON["summaryCN"]
    rec["summaryEn"] = PERSON["summaryEn"]
    arr.append(rec)
    shutil.copy2(ROOT / "archive-data/2026.js", ROOT / "archive-data" / f"2026.before-jiang-{stamp}.js")
    arr.sort(key=lambda r: (r.get("date", ""), r.get("id", "")), reverse=True)
    write("archive-data/2026.js", s[:m.start(1)] + dump_pretty(arr) + s[m.end(1):])
    print("档案新增:", PERSON["date"], PERSON["name"])

    # ---------- 2) data/deaths.js ----------
    s = read("data/deaths.js")
    m = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*$", s)
    dd = json.loads(m.group(1))
    cols = dd["cols"]
    ci = {c: i for i, c in enumerate(cols)}
    row = []
    for c in cols:
        if c == "identity":
            v = PERSON["identityCN"]
        elif c == "summary":
            v = PERSON["summaryCN"]     # 首页 summary = 中文
        elif c == "summaryEn":
            v = PERSON["summaryEn"]     # 首页 summaryEn = 英文
        else:
            v = PERSON.get(c)
        row.append(v)
    dd["rows"].append(row)
    dd["rows"].sort(key=lambda r: (r[1], r[0]), reverse=True)
    shutil.copy2(ROOT / "data/deaths.js", ROOT / "data" / f"deaths.js.before-jiang-{stamp}")
    write("data/deaths.js", s[:m.start(1)] + dump_compact(dd) + s[m.end(1):])
    lookup = {r[0]: r for r in dd["rows"]}
    print("首页新增，总行数:", len(dd["rows"]))

    # ---------- 3) preview / rest（保持首屏 50 条，按日期倒序重切）----------
    ps = read("data/deaths-preview.js")
    rs = read("data/deaths-rest.js")
    pm = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*\nwindow\.DEATHS_META", ps)
    pmm = re.search(r"window\.DEATHS_META = (\{[\s\S]*\});\s*$", ps)
    rm = re.search(r"window\.DEATHS_REST = (\{[\s\S]*\});\s*$", rs)
    preview = json.loads(pm.group(1))
    meta = json.loads(pmm.group(1))

    # 江一苇 date=12-03，按排序不会进入首屏 50 条，但为稳妥统一重切
    all_rows = dd["rows"]
    preview["rows"] = all_rows[:50]
    rest_rows = all_rows[50:]

    counts = {}
    for r in all_rows:
        for f in r[ci["fields"]] or []:
            counts[f] = counts.get(f, 0) + 1
    meta["total"] = len(all_rows)
    meta["dateMax"] = max(r[1] for r in all_rows)
    for key in meta.get("fieldCounts", {}):
        meta["fieldCounts"][key] = counts.get(key, 0)

    shutil.copy2(ROOT / "data/deaths-preview.js", ROOT / "data" / f"deaths-preview.js.before-jiang-{stamp}")
    shutil.copy2(ROOT / "data/deaths-rest.js", ROOT / "data" / f"deaths-rest.js.before-jiang-{stamp}")
    ps_out = ps[:pmm.start(1)] + dump_compact(meta) + ps[pmm.end(1):]
    ps_out = ps_out[:pm.start(1)] + dump_compact(preview) + ps_out[pm.end(1):]
    write("data/deaths-preview.js", ps_out)
    write("data/deaths-rest.js", rs[:rm.start(1)] + json.dumps(
        {"rows": rest_rows}, ensure_ascii=False, separators=(",", ":")) + rs[rm.end(1):])
    print("首屏:", len(preview["rows"]), " 后台:", len(rest_rows))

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
    idx["total"] += 1
    write("archive-data/archive-index.js", s[:m.start(1)] + dump_compact(idx) + s[m.end(1):])
    print("索引 2026 count:", y2026["count"])

    # ---------- 5) obits ----------
    s = read("data/obits.js")
    m = re.search(r"window\.OBITS = (\{[\s\S]*\});\s*$", s)
    obits = json.loads(m.group(1))
    if pid not in obits:
        v = dict(OBIT)
        v["text"] = v["textCN"]
        obits[pid] = v
        shutil.copy2(ROOT / "data/obits.js", ROOT / "data" / f"obits.js.before-jiang-{stamp}")
        write("data/obits.js", s[:m.start(1)] + dump_pretty(obits) + s[m.end(1):])
        print("讣告新增:", pid)

    # ---------- 校验 ----------
    print("\n=== 校验 ===")
    assert len(preview["rows"]) + len(rest_rows) == len(all_rows), "分片数量不一致"
    assert meta["total"] == len(all_rows), "meta 总数不一致"
    assert all(v.get("textCN") and v.get("textEn") and v.get("text") for v in obits.values())
    print("deaths.js rows =", len(all_rows))
    print("preview + rest =", len(preview["rows"]) + len(rest_rows))
    print("archive count =", len(arr), " obits =", len(obits))


if __name__ == "__main__":
    main()
