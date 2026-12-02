#!/usr/bin/env python3
"""补录沃伦·巴菲特逝世与双语讣告（2026-12-01）。

来源：伯克希尔-哈撒韦公司官方公告（2026-12-01，奥马哈）；新华社纽约 12-01 电、
央视新闻、中新社/南方+ 转载公告全文。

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
    dict(id="20261201-warren-buffett", date="2026-12-01", name="沃伦·巴菲特", nameOrig="Warren E. Buffett",
         country="美国", age=96, fields=["商业"],
         identity="伯克希尔-哈撒韦公司名誉董事长、美国知名投资人、慈善家。",
         summary="价值投资的代表人物，将伯克希尔从纺织厂打造成市值超万亿美元的多元化控股帝国。",
         summaryCN="从奥马哈走出的「股神」，以价值投资理念积累巨额财富，承诺捐出逾 99% 个人财富。",
         bio="沃伦·E·巴菲特（Warren E. Buffett），1930 年生于美国内布拉斯加州奥马哈市，以价值投资理念积累巨额财富并广为人知，是全球最富有、最受尊敬的投资者之一，也是知名慈善家。上世纪 60 年代，他取得伯克希尔-哈撒韦公司控制权，将其从一家纺织企业转变为涵盖保险、能源、铁路交通、零售和股票投资的多元化控股公司；公司市值在 2024 年超过 1 万亿美元，成为美国首个市值突破 1 万亿美元的非科技类企业。他自 1970 年起长期担任公司首席执行官和董事长，通过年度股东大会与投资者广泛交流，并分别在 2025 年 12 月底和 2026 年 9 月卸任首席执行官与董事长职务，转任名誉董事长。据《福布斯》报道，截至 2026 年 11 月，其个人财富净值为 1580 亿美元。他承诺将超过 99% 的个人财富捐赠给慈善机构，近年已累计捐赠超过 660 亿美元。他长期与投资人查理·芒格搭档管理公司业务，芒格于 2023 年 11 月辞世，享年 99 岁。2026 年 12 月 1 日，伯克希尔-哈撒韦公司发布公告，宣布其名誉董事长巴菲特当日安详离世，享年 96 岁。",
         facts=["1930 年生于美国内布拉斯加州奥马哈市",
                "上世纪 60 年代取得伯克希尔-哈撒韦公司控制权，将其从纺织企业转型为多元化控股公司",
                "2024 年公司市值超 1 万亿美元，为美国首个市值破万亿美元的非科技类企业",
                "1970 年起长期任公司 CEO 兼董事长，2025 年 12 月底卸任 CEO、2026 年 9 月卸任董事长",
                "截至 2026 年 11 月个人财富净值 1580 亿美元（福布斯）",
                "承诺捐出逾 99% 个人财富，近年累计捐赠超 660 亿美元",
                "长期搭档查理·芒格于 2023 年 11 月辞世，享年 99 岁",
                "2026 年 12 月 1 日安详离世，享年 96 岁"],
         obit=None, portrait=None,
         source="伯克希尔-哈撒韦公司官方公告（2026-12-01）/ 新华社、央视新闻、中新社",
         region=None, verified="manual",
         causeOfDeath=None, causeCategory=None, wikipedia=None,
         identityCN="美国投资家、慈善家，伯克希尔-哈撒韦公司名誉董事长",
         identityEn="American investor and philanthropist, honorary chairman of Berkshire Hathaway"),
]

NEW_OBITS = {
"20261201-warren-buffett": dict(
  level="官方发布·媒体节选",
  textCN="伯克希尔-哈撒韦公司宣布名誉董事长沃伦·E·巴菲特逝世\n\n2026 年 12 月 1 日，内布拉斯加州奥马哈（纽交所代码：BRK.A；BRK.B）——伯克希尔-哈撒韦公司宣布，公司名誉董事长沃伦·E·巴菲特于今日安详离世，享年 96 岁。我们谨代表伯克希尔董事会及领导团队，向巴菲特全体家人、沃伦遍布全球的众多挚友与同仁，以及受他启发和感召的数百万民众致以最深切的哀悼。\n\n伯克希尔董事会主席霍华德·巴菲特表示：「今天，我们家族失去了一位父亲、祖父和曾祖父，他的教诲、幽默和沉稳的陪伴塑造了我们的人生，其意义远超他在公共领域的成就。伯克希尔和整个世界也失去了一位对无数人而言意义非凡的伟人。除了家人和朋友，我父亲最热爱的莫过于伯克希尔，他深切关心着公司在他离开后能否继续蓬勃发展。正如我父亲在 2026 年 9 月卸任董事长时所说，公司已经托付给了最可靠的人。」\n\n巴菲特是全球最富有、最受尊敬的投资者之一，也是一位知名慈善家。他积累了约 1600 亿美元的个人财富。他与已故搭档查理·芒格的投资遍及航空、银行、保险、铁路、房地产和科技等领域，投资对象包括美国运通和可口可乐。\n\n据新华社报道，巴菲特 1930 年出生于内布拉斯加州奥马哈市，以价值投资理念积累巨额财富并广为人知。他在上世纪 60 年代取得伯克希尔-哈撒韦公司控制权，将其从一家纺织企业转变为涵盖保险、能源、铁路交通、零售和股票投资的多元化控股公司；公司市值在 2024 年超过 1 万亿美元，成为美国首个市值超过 1 万亿美元的非科技类企业。据《福布斯》杂志报道，截至今年 11 月，巴菲特个人财富净值为 1580 亿美元。\n\n巴菲特从 1970 年开始长期担任伯克希尔-哈撒韦公司首席执行官和董事长，通过公司年度股东大会与投资者广泛交流，并分别在 2025 年 12 月底和 2026 年 9 月卸任首席执行官和董事长职务。他承诺将其超过 99% 个人财富捐赠给慈善机构，近年已累计捐赠超过 660 亿美元。他长期与美国知名投资人查理·芒格搭档，共同管理伯克希尔-哈撒韦公司业务；芒格于 2023 年 11 月辞世，享年 99 岁。\n\n来源：伯克希尔-哈撒韦公司官方公告（2026 年 12 月 1 日）；新华社纽约 12 月 1 日电、央视新闻、中新社报道。",
  textEn="Berkshire Hathaway Announces the Passing of Warren E. Buffett, Honorary Chairman\n\nDecember 1, 2026 — Omaha, Nebraska (NYSE: BRK.A; BRK.B) — Berkshire Hathaway announced that its honorary chairman, Warren E. Buffett, passed away peacefully today at the age of 96. On behalf of Berkshire's board of directors and leadership team, we extend our deepest condolences to Buffett's entire family, to the many friends and colleagues he had around the world, and to the millions of people he inspired and touched.\n\nHoward Buffett, chairman of Berkshire's board, said: \"Today our family lost a father, grandfather and great-grandfather, whose teaching, humour and steady companionship shaped our lives in ways far beyond his public achievements. Berkshire and the world have lost a man who meant so much to countless people. Besides family and friends, there was nothing my father loved more than Berkshire, and he cared deeply about whether the company would continue to thrive after he was gone. As my father said when he stepped down as chairman in September 2026, the company has been placed in the most reliable of hands.\"\n\nBuffett was one of the world's wealthiest and most respected investors, as well as a renowned philanthropist. He amassed a personal fortune of about 160 billion US dollars. The investments he made with his late partner Charlie Munger spanned aviation, banking, insurance, railroads, real estate and technology, including American Express and Coca-Cola.\n\nAccording to Xinhua, Buffett was born in 1930 in Omaha, Nebraska, and became widely known for building enormous wealth through the philosophy of value investing. In the 1960s he gained control of Berkshire Hathaway and transformed it from a textile company into a diversified holding company spanning insurance, energy, rail transport, retail and stock investment. In 2024 Berkshire's market value exceeded one trillion US dollars, making it the first non-technology company in the United States to reach that mark. Forbes reported that as of November this year Buffett's net worth stood at 158 billion US dollars.\n\nBuffett served for decades as Berkshire's chief executive officer and chairman from 1970, communicating extensively with investors through the company's annual shareholders' meetings. He stepped down as CEO at the end of December 2025 and as chairman in September 2026. He pledged to donate more than 99 percent of his personal wealth to charity and had given away more than 66 billion US dollars in recent years. He worked for many years alongside the renowned American investor Charlie Munger in managing Berkshire's business; Munger died in November 2023 at the age of 99.\n\nSource: Berkshire Hathaway official announcement, December 1, 2026; Xinhua News Agency (New York, December 1), CCTV News and China News Service reports.",
  source="伯克希尔-哈撒韦公司官方公告（2026-12-01）/ 新华社、央视新闻、中新社"),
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
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-buffett-{stamp}.js")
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
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-buffett-{stamp}")
        save_obits(obits)
        TRANS.write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding="utf-8")

    assert all(v.get("textCN") and v.get("textEn") and v.get("text")
               for v in load_obits().values()), "讣告字段不完整"
    print(f"完成：人物 +{len(added)}，讣告 +{len(added_obits)}；备份戳 {stamp}")


if __name__ == "__main__":
    main()
