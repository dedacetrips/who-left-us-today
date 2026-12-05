#!/usr/bin/env python3
"""修复 12-01 至 12-04 新增数据中的中英配套翻译问题。

问题清单：
1. 卢荣景：summary 误为中文；bioEn / factsEn 为空。
2. 那威：summary 误为中文。
3. Vladimir Sangi：bio 误为英文（与 bioEn 相同）。
4. Abhijit Gangopadhyay：bio 误为英文（与 bioEn 相同）。
5. 首页分片漏掉卢荣景，preview+rest 合计 9711 条，需补为 9712 条。

产出：
- archive-data/2026.js
- data/deaths.js
- data/deaths-preview.js
- data/deaths-rest.js
然后调用 scripts/build_sri.py 重建 SRI。
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SUMMARY_LU_EN = (
    "Rose from a grassroots carpenter to provincial party secretary, advancing rural reform "
    "and industrialisation during his tenure in Anhui; died in Hefei on 4 December 2026, aged 94."
)

BIO_LU_EN = (
    "Lu Rongjing, born in 1933 in Lujiang, Anhui, was an outstanding member of the Communist Party "
    "of China and a loyal communist fighter, and former secretary of the Anhui Provincial Committee "
    "of the CPC and former chairman of the Anhui CPPCC. Starting from grassroots work as a carpenter, "
    "he spent most of his career in Anhui, serving as secretary of the provincial party committee and "
    "chairman of the provincial CPPCC. He was a member of the 13th, 14th and 15th Central Committees "
    "of the CPC, a delegate to the 14th, 15th and 16th Party Congresses, a deputy to the 7th National "
    "People's Congress, and a member of the Standing Committee of the 9th and 10th National Committees "
    "of the CPPCC. During his tenure in Anhui he promoted rural reform, industrialisation and "
    "infrastructure development, making important contributions to the province's economic and social "
    "development and party building. According to China News Service on 4 December 2026, he died of "
    "illness in Hefei at 14:18 that day, aged 94."
)

FACTS_LU_EN = [
    "Born in 1933 in Lujiang, Anhui; rose from a grassroots carpenter",
    "Former secretary of the Anhui Provincial Committee of the CPC and chairman of the Anhui CPPCC",
    "Member of the 13th, 14th and 15th Central Committees of the CPC",
    "Delegate to the 14th, 15th and 16th Party Congresses; deputy to the 7th National People's Congress; member of the Standing Committee of the 9th and 10th CPPCC National Committees",
    "Died of illness in Hefei at 14:18 on 4 December 2026, aged 94",
]

SUMMARY_NAWEI_EN = (
    "Born in 1968 in Changchun, Jilin, and a graduate of Harbin Institute of Technology, he hosted "
    "programmes including Shuoba, Na Xiaozui and Yangguang Dadao and was a pioneer of Chinese renju "
    "and an honorary ninth dan in five-in-a-row. Media reported his death from cardiovascular disease "
    "on 3 December 2026, aged 58; the exact date of death was not disclosed."
)

BIO_SANGI_CN = (
    "弗拉基米尔·桑吉（Vladimir Sangi），尼夫赫族作家、政论家，以尼夫赫语和俄语写作，于 2026 年 12 月 1 日逝世，享年 91 岁。"
    "他 1935 年生于纳比尔游牧聚落（今为萨哈林州的一个村庄）。桑吉 1959 年毕业于赫尔岑大学，1962 年加入苏联作家协会，"
    "1965 年完成高等文学课程，1967 年加入苏联共产党。1960 年代中期定居莫斯科后，他于 1975 年出任俄罗斯作家协会主席。"
    "改革时期之后，他回到萨哈林岛，1993 年当选萨哈林东部及特米河流域各部落的首领。他还曾任联合国经济及社会理事会下属国际人权联盟成员。"
    "他先后获荣誉勋章、友谊勋章、文化艺术功勋勋章，以及纪念列宁诞辰 100 周年纪念奖章。"
)

BIO_GANGOPADHYAY_CN = (
    "阿布吉特·甘戈帕迪亚伊（Abhijit Gangopadhyay），印度政治家、法学家，2024 年起任国会议员，于 2026 年 12 月 1 日逝世，享年 64 岁。"
    "他还曾任加尔各答高等法院法官。他 1962 年 8 月 20 日生于加尔各答，就读于 Mitra Institution（Main），1979 年完成中学学业，"
    "后在 Hazra Law College 学习法律。他的职业生涯横跨司法与议会政治。他原名 Abhijit Ganguly，父母为 Gobindo Ganguly 与 Shovana Ganguly。"
    "其生平还记录了大学时代参与孟加拉戏剧的经历：他曾在 Amitra Chanda 剧团演出，最后一次登台是在 1986 年。"
)


def read(path):
    with open(os.path.join(ROOT, path), "r", encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
        f.write(text)


def dump_pretty(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)


def dump_compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def patch_archive():
    path = "archive-data/2026.js"
    s = read(path)
    m = re.search(r"window\.ARCHIVE_2026\s*=\s*(\[[\s\S]*\])\s*;?\s*$", s)
    if not m:
        raise RuntimeError("无法定位 ARCHIVE_2026")
    arr = json.loads(m.group(1))
    by_id = {x["id"]: x for x in arr}

    lu = by_id["20261204-lu-rong-jing"]
    lu["summary"] = SUMMARY_LU_EN
    lu["bioEn"] = BIO_LU_EN
    lu["factsEn"] = FACTS_LU_EN

    by_id["20261203-na-wei"]["summary"] = SUMMARY_NAWEI_EN
    by_id["20261201-vladimir-sangi"]["bio"] = BIO_SANGI_CN
    by_id["20261201-abhijit-gangopadhyay"]["bio"] = BIO_GANGOPADHYAY_CN

    out = s[:m.start(1)] + dump_pretty(arr) + s[m.end(1):]
    write(path, out)
    return arr, by_id


def patch_deaths_full(lookup):
    path = "data/deaths.js"
    s = read(path)
    m = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*$", s)
    if not m:
        raise RuntimeError("无法定位 DEATHS_DATA")
    data = json.loads(m.group(1))
    cols = data["cols"]
    ci = {name: i for i, name in enumerate(cols)}

    for row in data["rows"]:
        rid = row[0]
        if rid == "20261204-lu-rong-jing":
            row[ci["summary"]] = SUMMARY_LU_EN
            row[ci["bioEn"]] = BIO_LU_EN
            row[ci["factsEn"]] = FACTS_LU_EN
        elif rid == "20261203-na-wei":
            row[ci["summary"]] = SUMMARY_NAWEI_EN
        elif rid == "20261201-vladimir-sangi":
            row[ci["bio"]] = BIO_SANGI_CN
        elif rid == "20261201-abhijit-gangopadhyay":
            row[ci["bio"]] = BIO_GANGOPADHYAY_CN

    out = s[:m.start(1)] + dump_compact(data) + s[m.end(1):]
    write(path, out)
    return data, ci


def patch_preview_and_rest(deaths_data, ci):
    preview_path = "data/deaths-preview.js"
    rest_path = "data/deaths-rest.js"
    ps = read(preview_path)
    rs = read(rest_path)

    pm = re.search(r"window\.DEATHS_DATA = (\{[\s\S]*\});\s*\nwindow\.DEATHS_META", ps)
    pmm = re.search(r"window\.DEATHS_META = (\{[\s\S]*\});\s*$", ps)
    rm = re.search(r"window\.DEATHS_REST = (\{[\s\S]*\});\s*$", rs)
    if not (pm and pmm and rm):
        raise RuntimeError("无法定位首页分片结构")

    preview = json.loads(pm.group(1))
    meta = json.loads(pmm.group(1))
    rest = json.loads(rm.group(1))

    for row in preview["rows"]:
        rid = row[0]
        if rid == "20261203-na-wei":
            row[ci["summary"]] = SUMMARY_NAWEI_EN
        elif rid == "20261201-vladimir-sangi":
            row[ci["bio"]] = BIO_SANGI_CN
        elif rid == "20261201-abhijit-gangopadhyay":
            row[ci["bio"]] = BIO_GANGOPADHYAY_CN

    existing = {r[0] for r in preview["rows"]}
    lu_row = next(r for r in deaths_data["rows"] if r[0] == "20261204-lu-rong-jing")
    moved = None
    if "20261204-lu-rong-jing" not in existing:
        moved = preview["rows"].pop()  # 保持首屏仍为 50 条
        preview["rows"].insert(0, lu_row)

    if moved and moved[0] not in {r[0] for r in rest["rows"]}:
        rest["rows"].insert(0, moved)

    counts = {}
    for row in deaths_data["rows"]:
        for field in row[ci["fields"]] or []:
            counts[field] = counts.get(field, 0) + 1
    for key in meta.get("fieldCounts", {}):
        meta["fieldCounts"][key] = counts.get(key, 0)
    meta["total"] = len(deaths_data["rows"])
    meta["dateMax"] = max(r[1] for r in deaths_data["rows"])

    # 从后往前替换，避免偏移失效
    ps_out = ps[:pmm.start(1)] + dump_compact(meta) + ps[pmm.end(1):]
    ps_out = ps_out[:pm.start(1)] + dump_compact(preview) + ps_out[pm.end(1):]
    write(preview_path, ps_out)

    rs_out = rs[:rm.start(1)] + dump_compact(rest) + rs[rm.end(1):]
    write(rest_path, rs_out)

    return preview, rest, meta


def main():
    patch_archive()
    deaths_data, ci = patch_deaths_full(None)
    preview, rest, meta = patch_preview_and_rest(deaths_data, ci)
    print("双语字段修复完成")
    print(f"  deaths.js rows={len(deaths_data['rows'])}")
    print(f"  preview rows={len(preview['rows'])} rest rows={len(rest['rows'])}")
    print(f"  meta total={meta['total']} dateMax={meta['dateMax']}")


if __name__ == "__main__":
    main()
