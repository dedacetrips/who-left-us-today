#!/usr/bin/env python3
"""把近几日经核验的国内官方/权威媒体讣告人物并入 archive-data/2026.js。

本轮候选：
1. 刘辉（文军） 2026-11-23  京味儿文学作家·评论家，《老北京那些事儿》作者
   来源：中国西部文学/东方之子悼念专辑（含详细简介）、搜狐《京韵留痕》悼文
   说明：10-23 23:23 因病在北京逝世，享年 73 岁（1954.5.9 生）；11-28 举行遗体告别仪式

写入规则：双重去重（id + 姓名/日期），字段结构与归档记录一致，含 summary(英)/summaryCN(中)，写前备份。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR_FILE = ROOT / "archive-data" / "2026.js"

NEW = [
    {"id": "20261123-liu-hui", "date": "2026-11-23", "name": "刘辉",
     "nameOrig": "Liu Hui", "country": "中国", "age": 73,
     "fields": ["文艺"],
     "identity": "中国作家·文学评论家 · 京味儿文学作家",
     "summary": "Beijing-based writer who chronicled old Beijing in the bestselling 'Those Things About Old Beijing' series.",
     "summaryCN": "以《老北京那些事儿》系列留住了胡同烟火的城市记忆，京味儿文学的代表写作者。",
     "bio": "刘辉（1954 年 5 月 9 日—2026 年 11 月 23 日），笔名文军，生于北京，祖籍四川南充，中国作家协会会员、中国散文学会会员、中华诗词学会会员、北京作家协会会员、北京市民间艺术家协会会员、北京东城作家协会理事、北京残疾人写作学会名誉会长。曾任中国萧军研究会常务理事、《新国风》诗刊副主编、华语红色诗歌促进会副会长、《法制晚报》「京味儿」专栏作家。数十年深耕京味儿题材，代表作《老北京那些事儿》系列丛书由当代中国出版社出版，曾跻身西单图书大厦畅销书榜，中央人民广播电台、北京人民广播电台连续三年在黄金时段播诵，新浪网将《老北京那些事儿 2》列为 2011 年最佳销售书籍。他擅长以地道京韵铺陈老北京饮食玩物、百业行当、巷陌民生，并为柯岩、鲁煤、峭岩等数十位作家诗人作序评文，2015 年获萧军研究会等七家机构联合颁发的诗歌评论金奖。2026 年 11 月 23 日 23 时 23 分因病医治无效在北京逝世，享年 73 岁；11 月 28 日在北京东郊殡仪馆举行遗体告别仪式。",
     "facts": ["1954 年 5 月生于北京，祖籍四川南充，笔名文军","中国作家协会会员，《新国风》诗刊原副主编、《法制晚报》京味儿专栏作家","代表作《老北京那些事儿》系列丛书，曾连续三年在中央/北京人民广播电台播诵","为柯岩、鲁煤、峭岩等数十位作家诗人作序评文，2015 年获诗歌评论金奖","2026 年 11 月 23 日因病在北京逝世，享年 73 岁"],
     "source": "中国西部文学·东方之子悼念专辑 / 搜狐网《京韵留痕，文星永忆》",
     "verified": "manual",
     "causeOfDeath": "因病医治无效", "causeCategory": "疾病"},
]


def load():
    t = YEAR_FILE.read_text(encoding="utf-8")
    return json.loads(t[t.find("["):t.rfind("]") + 1])


def save(rows):
    header = "// 2026 年逝世人物（已合并线上精选表完整字段，2026-11-29 增量更新；summary 英文化 + summaryCN 中文简介）\n"
    YEAR_FILE.write_text(
        header + "window.ARCHIVE_2026 = " +
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n ;\n", encoding="utf-8")


def main():
    rows = load()
    existing_ids = {r.get("id") for r in rows}
    existing_pair = {(str(r.get("name", "")).lower(), r.get("date")) for r in rows}
    added = []
    for x in NEW:
        if x["id"] in existing_ids or (x["name"].lower(), x["date"]) in existing_pair:
            print(f"已存在，跳过: {x['name']}")
            continue
        rows.append(x); added.append(x)
        print(f"新增: {x['name']} {x['date']} {x['age']}岁")
    if not added:
        print("没有需要新增的记录")
        return
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    shutil.copy2(YEAR_FILE, YEAR_FILE.parent / f"2026.before-china-{stamp}.js")
    rows.sort(key=lambda r: r.get("date", ""), reverse=True)
    save(rows)
    print(f"已并入 {len(added)} 条，备份: 2026.before-china-{stamp}.js")


if __name__ == "__main__":
    main()
