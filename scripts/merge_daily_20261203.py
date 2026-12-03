#!/usr/bin/env python3
"""补录 12/3 检查发现的两位遗漏人物（均有官方讣告）：

- 朱维究：中国政法大学教授、行政法学科开拓者，12/2 07:40 北京逝世，82 岁（中国政法大学讣告）。
- 刘振元：上海市原副市长，12/1 03:00 上海中山医院逝世，92 岁（解放日报 12/3 讣告）。

按实际逝世日期归档（朱维究 12-02、刘振元 12-01），讣告据官方来源撰写，不编造。
"""
import json, shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YEAR = ROOT / "archive-data" / "2026.js"
OBITS = ROOT / "data" / "obits.js"
TRANS = ROOT / "data" / "obits_en_translations.json"

NEW = [
    dict(
        id="20261202-zhu-wei-jiu", date="2026-12-02", name="朱维究", nameOrig="Zhu Weijiu",
        country="中国", age=82, fields=["社科"],
        identity="中国政法大学教授、博士生导师，原国务院参事，中国行政法学科的重要开拓者。",
        summary="深耕宪法与行政法、行政诉讼法及“一国两制”法律问题，设立“朱维究中国法奖励基金”。",
        summaryCN="中国政法大学行政法学科奠基者之一，曾任比较法研究所所长、《比较法研究》主编，2026 年 12 月 2 日在北京逝世。",
        bio="朱维究，女，1944 年生，著名法学家、社会活动家，中国政法大学教授、博士生导师，原国务院参事，中国国民党革命委员会原中央委员，中国政法大学行政法学科的重要开拓者，全国三八红旗手。她曾担任中国法学会行政法学研究会副会长、中国行政管理学会副会长；中国政法大学比较法研究所所长、《比较法研究》主编、研究生院宪法与行政法导师组组长、政治与公共管理学院院长、台湾法研究中心主任；全国人大常委会法制工作委员会行政立法研究组成员、最高人民检察院特约检察员、中共中央纪律检查委员会监察部特约监察员；中国人民政治协商会议北京市委员会常务委员、民革中央委员、民革北京市委副主任委员、中国和平统一促进会理事等职务。朱维究治学严谨、视野宏阔，深耕宪法与行政法、行政诉讼法、公共管理及“一国两制”法律问题研究，推动行政法与行政管理学科的融合，撰写《中国民主政治的法律化》《行政行为的司法监督》等专著，为中国行政法学科的建设与发展作出开拓性贡献。她言传身教、奖掖后学，设立“朱维究中国法奖励基金”，培养了大批人才。2026 年 12 月 2 日 7 时 40 分，朱维究因病在北京逝世，享年 82 周岁。告别仪式于 12 月 4 日在八宝山殡仪馆举行。",
        facts=[
            "1944 年生，著名法学家、社会活动家，中国政法大学教授、博士生导师",
            "原国务院参事，民革中央原委员，全国三八红旗手",
            "中国政法大学行政法学科重要开拓者，曾任比较法研究所所长、《比较法研究》主编",
            "深耕宪法与行政法、行政诉讼法及“一国两制”法律问题，著有《行政行为的司法监督》",
            "设立“朱维究中国法奖励基金”，培养大批法学人才",
            "2026 年 12 月 2 日 7 时 40 分因病在北京逝世，享年 82 周岁",
        ],
        obit=True, portrait=None, source="中国政法大学法学院讣告 / 凤凰网 / 新浪（2026-12-02～03）",
        region=None, verified="manual", causeOfDeath=None, causeCategory=None,
        wikipedia=None,
        identityCN="中国法学家、中国政法大学教授",
        identityEn="Chinese jurist and professor at China University of Political Science and Law",
    ),
    dict(
        id="20261201-liu-zhen-yuan", date="2026-12-01", name="刘振元", nameOrig="Liu Zhenyuan",
        country="中国", age=92, fields=["军政", "科技"],
        identity="上海市原副市长，冶金材料专家，中国科学院上海冶金研究所原副所长。",
        summary="1934 年生，1955 年毕业于中南矿冶学院，1956 年赴苏联科学院攻读研究生，1983 至 1993 年任上海市副市长。",
        summaryCN="从特种冶金研究走上地方领导岗位，长期在上海科技与政府系统任职，《解放日报》12 月 3 日发布其逝世消息。",
        bio="刘振元，1934 年出生，中国共产党的优秀党员，上海市原副市长，冶金材料专家。1955 年毕业于中南矿冶学院特冶系特种冶金专业；1956 年 9 月赴苏联科学院巴依科夫冶金研究所攻读研究生，1960 年回国后，历任中国科学院冶金研究所副研究员、科技处处长、副所长等职。1983 年至 1993 年任上海市副市长，期间参与推动上海科技与相关产业发展。据《解放日报》2026 年 12 月 3 日消息，刘振元因病医治无效，于 2026 年 12 月 1 日 3 时在上海中山医院逝世，享年 92 岁。为尊重本人生前遗愿及家属意愿，丧事从简，不举行告别仪式。",
        facts=[
            "1934 年出生，中国共产党的优秀党员，冶金材料专家",
            "1955 年毕业于中南矿冶学院特种冶金专业，1956 年赴苏联科学院巴依科夫冶金研究所攻读研究生",
            "1960 年回国后任中国科学院冶金研究所副研究员、科技处处长、副所长",
            "1983 年至 1993 年任上海市副市长",
            "2026 年 12 月 1 日 3 时因病在上海中山医院逝世，享年 92 岁，丧事从简",
        ],
        obit=True, portrait=None, source="解放日报 / 长安街知事 / 极目新闻（2026-12-03）",
        region=None, verified="manual", causeOfDeath=None, causeCategory=None,
        wikipedia=None,
        identityCN="上海市原副市长、冶金材料专家",
        identityEn="Former vice mayor of Shanghai and metallurgical materials expert",
    ),
]

NEW_OBITS = {
    "20261202-zhu-wei-jiu": dict(
        level="官方完整讣告",
        source="中国政法大学法学院讣告（2026-12-02）",
        textCN=(
            "著名法学家、社会活动家，中国政法大学教授、博士生导师，原国务院参事，"
            "中国国民党革命委员会原中央委员，中国政法大学行政法学科的重要开拓者，"
            "全国三八红旗手朱维究同志，因病于 2026 年 12 月 2 日 7 时 40 分在北京逝世，享年 82 周岁。\n\n"
            "朱维究教授曾担任中国法学会行政法学研究会副会长、中国行政管理学会副会长；"
            "中国政法大学比较法研究所所长、《比较法研究》主编、研究生院宪法与行政法导师组组长、"
            "政治与公共管理学院院长、台湾法研究中心主任；全国人大常委会法制工作委员会行政立法研究组成员、"
            "最高人民检察院特约检察员、中共中央纪律检查委员会监察部特约监察员；"
            "中国人民政治协商会议北京市委员会常务委员、民革中央委员、民革北京市委副主任委员、"
            "中国和平统一促进会理事等职务。\n\n"
            "朱维究教授一生治学严谨、视野宏阔，深耕宪法与行政法、行政诉讼法、公共管理及“一国两制”法律问题研究，"
            "推动行政法与行政管理学科的融合，撰写了《中国民主政治的法律化》《行政行为的司法监督》等专著，"
            "为中国行政法学科的建设与发展作出了开拓性贡献。她言传身教、奖掖后学，设立“朱维究中国法奖励基金”，"
            "培养了一大批优秀人才，桃李遍布四方。她以专业学识积极参政议政，为多党合作事业作出了积极贡献。"
            "朱维究教授的逝世，是中国政法大学的重大损失，也是中国法学界的重大损失！\n\n"
            "为沉痛悼念朱维究教授，兹定于 2026 年 12 月 4 日（星期五）上午 9:00 在八宝山殡仪馆菊厅举行告别仪式。"
            "遵照家属意愿，丧事从简，中国政法大学法学院将在学院网站设立朱维究教授专栏悼念。"
        ),
        textEn=(
            "Zhu Weijiu, a renowned jurist and social activist, professor and doctoral supervisor at China University "
            "of Political Science and Law, former counselor of the State Council, former member of the Central "
            "Committee of the China National Democratic Construction Association, a key pioneer of administrative "
            "law studies at the university, and a recipient of the National March 8 Red Flag Bearer honor, died of "
            "illness in Beijing at 7:40 on 2 December 2026, aged 82.\n\n"
            "Professor Zhu served as vice chairman of the China Administrative Law Research Association and of the "
            "China Public Administration Association; director of the university's Institute of Comparative Law, "
            "editor-in-chief of Comparative Law Studies, head of the constitutional and administrative law tutor "
            "group at the graduate school, dean of the School of Political Science and Public Administration, and "
            "director of the Taiwan Law Research Centre. She was also a member of the administrative legislation "
            "research group of the Legislative Affairs Commission of the National People's Congress Standing "
            "Committee, a special procurator of the Supreme People's Procuratorate, and a special supervisor of the "
            "Central Commission for Discipline Inspection and the Ministry of Supervision.\n\n"
            "Rigorous and broad-minded in scholarship, she worked deeply on constitutional and administrative law, "
            "administrative litigation, public management and legal issues concerning \u201cone country, two systems\u201d, "
            "and promoted the integration of administrative law and public administration. She authored works "
            "including The Legalisation of China's Democratic Politics and Judicial Supervision of Administrative "
            "Acts, making pioneering contributions to the discipline. She established the Zhu Weijiu Chinese Law "
            "Award Fund and trained many talented students.\n\n"
            "A farewell ceremony was held at 9:00 on 4 December 2026 at the Ju Hall of the Babaoshan Funeral Home "
            "in Beijing. In accordance with the family's wishes, the funeral was kept simple."
        ),
    ),
    "20261201-liu-zhen-yuan": dict(
        level="官方发布·媒体节选",
        source="解放日报 / 长安街知事 / 极目新闻（2026-12-03）",
        textCN=(
            "据《解放日报》12 月 3 日消息，中国共产党的优秀党员，上海市原副市长刘振元同志因病医治无效，"
            "于 2026 年 12 月 1 日 3 时在上海中山医院逝世，享年 92 岁。为尊重本人生前遗愿及家属意愿，"
            "丧事从简，不举行告别仪式。\n\n"
            "据中共党史出版社 2026 年 4 月介绍，刘振元 1934 年出生。1955 年，毕业于中南矿冶学院特冶系"
            "特种冶金专业。1956 年 9 月，赴苏联科学院巴依科夫冶金研究所攻读研究生。1960 年回国后，"
            "历任中国科学院冶金研究所副研究员、科技处处长、副所长等职。1983 年至 1993 年，刘振元任上海市副市长。"
        ),
        textEn=(
            "According to the Liberation Daily on 3 December, Liu Zhenyuan, an outstanding member of the Communist "
            "Party of China and former vice mayor of Shanghai, died of illness at Shanghai Zhongshan Hospital at "
            "3:00 on 1 December 2026, aged 92. In respect of his wishes and those of his family, the funeral was "
            "kept simple and no farewell ceremony was held.\n\n"
            "Born in 1934, Liu graduated in special metallurgy from the Central-South Institute of Mining and "
            "Metallurgy in 1955. In September 1956 he went to the Baikov Institute of Metallurgy of the Soviet "
            "Academy of Sciences for postgraduate study. After returning to China in 1960, he served successively "
            "as associate researcher, head of the science and technology department and deputy director of the "
            "Shanghai Institute of Metallurgy of the Chinese Academy of Sciences. From 1983 to 1993 he was vice "
            "mayor of Shanghai."
        ),
    ),
}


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
    pairs = {(str(r.get("name", "")).lower(), r.get("date")) for r in rows}
    added = []
    for x in NEW:
        if x["id"] in ids or (x["name"].lower(), x["date"]) in pairs:
            print("已存在，跳过:", x["name"]); continue
        rows.append(dict(x)); added.append(x)
        print("新增:", x["date"], x["name"], x["age"])
    if added:
        shutil.copy2(YEAR, YEAR.parent / f"2026.before-daily-{stamp}.js")
        rows.sort(key=lambda r: r.get("date", ""), reverse=True)
        save_year(rows)

    obits = load_obits()
    trans = json.loads(TRANS.read_text(encoding="utf-8")) if TRANS.exists() else {}
    added_obits = []
    for k, v in NEW_OBITS.items():
        if k in obits:
            continue
        v = dict(v); v["text"] = v["textCN"]
        obits[k] = v; added_obits.append(k)
        trans[k] = v["textEn"]
        print("新增讣告:", k)
    if added_obits:
        shutil.copy2(OBITS, OBITS.parent / f"obits.js.before-daily-{stamp}")
        save_obits(obits)
        TRANS.write_text(json.dumps(trans, ensure_ascii=False, indent=1), encoding="utf-8")

    assert all(v.get("textCN") and v.get("textEn") and v.get("text") for v in load_obits().values())
    print(f"完成：人物 +{len(added)}，讣告 +{len(added_obits)}；备份戳 {stamp}")


if __name__ == "__main__":
    main()
