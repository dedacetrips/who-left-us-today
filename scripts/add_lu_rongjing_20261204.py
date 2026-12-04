#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""补录 12-04 逝者：卢荣景（安徽省委原书记、省政协原主席，94 岁）。
来源：中国新闻网 / 安徽新闻联播（2026-12-04）官方讣告。
同时写入 data/deaths.js（首页列式表）、archive-data/2026.js（档案页）、data/obits.js（讣告库），
并重建 archive-index 统计与 SRI hash。
"""
import re, json, hashlib, base64, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEATHS = ROOT / "data" / "deaths.js"
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
INDEX = ROOT / "archive-data" / "archive-index.js"
SRI_JS = ROOT / "data" / "sri-manifest.js"
SRI_JSON = ROOT / "data" / "sri-manifest.json"

PID = "20261204-lu-rong-jing"

REC = dict(
    id=PID, date="2026-12-04", name="卢荣景", nameOrig="Lu Rongjing", country="中国", age=94,
    fields=["军政"],
    identity="中共安徽省委原书记、省政协原主席，第十三至十五届中央委员。",
    summary="从基层木工成长为省委书记，主政安徽期间推动农村改革与工业化；2026 年 12 月 4 日在合肥逝世，享年 94 岁。",
    summaryCN="从基层木工成长为省委书记，主政安徽期间推动农村改革与工业化；2026 年 12 月 4 日在合肥逝世，享年 94 岁。",
    bio=("卢荣景，1933 年生，安徽庐江人，中国共产党优秀党员、忠诚的共产主义战士，中共安徽省委原书记、"
         "省政协原主席。他早年从基层做起，当过木工，后长期在安徽工作，历任中共安徽省委书记、安徽省政协主席等职。"
         "卢荣景是中国共产党第十三届、十四届、十五届中央委员，党的十四大、十五大、十六大代表，第七届全国人大代表，"
         "第九届、十届全国政协常委。他在主政安徽期间推动农村改革、工业化与基础设施建设，为安徽经济社会发展和党的建设"
         "作出重要贡献。据中国新闻网 2026 年 12 月 4 日报道，卢荣景因病医治无效，于当日 14 时 18 分在合肥逝世，享年 94 岁。"),
    facts=[
        "1933 年生，安徽庐江人，从基层木工成长起来的领导干部",
        "曾任中共安徽省委书记、安徽省政协主席",
        "中国共产党第十三届、十四届、十五届中央委员",
        "党的十四大、十五大、十六大代表，第七届全国人大代表，第九届、十届全国政协常委",
        "2026 年 12 月 4 日 14 时 18 分因病在合肥逝世，享年 94 岁",
    ],
    obit=True, portrait=None, source="中国新闻网 / 安徽新闻联播（2026-12-04）", region=None,
    verified="manual", causeOfDeath="因病医治无效", causeCategory="疾病", wikipedia=None,
    identityCN="中共安徽省委原书记、省政协原主席",
    identityEn="Former secretary of the Anhui Provincial Committee of the CPC and chairman of the Anhui CPPCC",
)

OBIT = dict(
    level="官方发布·媒体节选",
    source="中国新闻网 / 安徽新闻联播（2026-12-04）",
    textCN=("中国共产党优秀党员、忠诚的共产主义战士，中共安徽省委原书记、省政协原主席卢荣景同志，"
            "因病医治无效，于 2026 年 12 月 4 日 14 时 18 分在合肥逝世，享年 94 岁。\n\n"
            "卢荣景同志是中国共产党第十三届、十四届、十五届中央委员；党的十四大、十五大、十六大代表；"
            "第七届全国人大代表；第九届、十届全国政协常委。卢荣景同志一贯忠于党、忠于人民、忠于共产主义事业，"
            "为促进安徽经济社会发展和党的建设作出了重要贡献。"),
    textEn=("Lu Rongjing, an outstanding member of the Communist Party of China and a loyal communist fighter, "
            "former secretary of the Anhui Provincial Committee of the CPC and former chairman of the Anhui "
            "Provincial Committee of the Chinese People's Political Consultative Conference, died of illness in "
            "Hefei at 14:18 on 4 December 2026, aged 94.\n\n"
            "He was a member of the 13th, 14th and 15th Central Committees of the CPC, a delegate to the 14th, "
            "15th and 16th National Congresses, a deputy to the 7th National People's Congress, and a member of "
            "the 9th and 10th National Committees of the CPPCC. He was always loyal to the Party and the people "
            "and made important contributions to Anhui's economic and social development and Party building."),
)


def sri_b64(path):
    return "sha384-" + base64.b64encode(hashlib.sha384(path.read_bytes()).digest()).decode("ascii")


def main():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")

    # 1) deaths.js（列式）
    s = DEATHS.read_text(encoding="utf-8")
    m = re.search(r"(window\.DEATHS_DATA\s*=\s*)(\{.*\})(\s*;?\s*$)", s, re.S)
    dd = json.loads(m.group(2))
    cols = dd["cols"]
    if not any(dict(zip(cols, r))["id"] == PID for r in dd["rows"]):
        shutil.copy2(DEATHS, DEATHS.parent / f"deaths.js.before-lu-{stamp}")
        row = [REC.get(c) for c in cols]
        dd["rows"].insert(0, row)
        DEATHS.write_text(m.group(1) + json.dumps(dd, ensure_ascii=False, separators=(",", ":")) + m.group(3), encoding="utf-8")
        print("deaths.js: 新增", REC["name"])
    else:
        print("deaths.js: 已存在，跳过")

    # 2) 2026.js
    s = YEAR.read_text(encoding="utf-8")
    m = re.search(r"(window\.ARCHIVE_2026\s*=\s*)(\[.*\])(\s*;?\s*$)", s, re.S)
    rows = json.loads(m.group(2))
    if not any(r["id"] == PID for r in rows):
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-lu-{stamp}.js")
        rows.append(dict(REC))
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        comment = s[:s.find("window.ARCHIVE_2026")].strip()
        YEAR.write_text(comment + "\n" + m.group(1) + json.dumps(rows, ensure_ascii=False, indent=2) + "\n;\n", encoding="utf-8")
        print("2026.js: 新增", REC["name"])

    # 3) obits.js
    s = OBITS.read_text(encoding="utf-8")
    m = re.search(r"(window\.OBITS\s*=\s*)(\{.*\})(\s*;?\s*$)", s, re.S)
    ob = json.loads(m.group(2))
    if PID not in ob:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-lu-{stamp}")
        v = dict(OBIT); v["text"] = v["textCN"]
        ob[PID] = v
        OBITS.write_text(m.group(1) + json.dumps(ob, ensure_ascii=False, indent=1) + m.group(3), encoding="utf-8")
        print("obits.js: 新增讣告")

    # 4) archive-index.js
    idx_s = INDEX.read_text(encoding="utf-8")
    idx = json.loads(re.search(r"window\.ARCHIVE_INDEX\s*=\s*(\{.*\})", idx_s, re.S).group(1))
    y26 = next(e for e in idx["years"] if e["year"] == "2026")
    y26["count"] = len(rows)
    dates = [r.get("date", "") for r in rows if r.get("date")]
    y26["dateMax"] = max(dates)
    fc = {}
    for r in rows:
        for f in r.get("fields", []) or []:
            fc[f] = fc.get(f, 0) + 1
    y26["fields"] = fc
    idx["total"] = sum(e["count"] for e in idx["years"])
    INDEX.write_text("window.ARCHIVE_INDEX = " + json.dumps(idx, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"索引: 2026 count={y26['count']}, dateMax={y26['dateMax']}, total={idx['total']}")

    # 5) SRI
    h = sri_b64(YEAR)
    rel = "archive-data/2026.js"
    js = SRI_JS.read_text(encoding="utf-8")
    js2 = re.sub(r'("archive-data/2026\.js":\s*)"[^"]+"', lambda mm: mm.group(1) + json.dumps(h), js)
    SRI_JS.write_text(js2, encoding="utf-8")
    jd = json.loads(SRI_JSON.read_text(encoding="utf-8"))
    jd[rel] = h
    SRI_JSON.write_text(json.dumps(jd, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("SRI:", h)
    print("\n完成；备份戳", stamp)


if __name__ == "__main__":
    main()
