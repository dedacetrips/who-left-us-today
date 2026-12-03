#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-03：把 26 条中文 summary 英文化，同时为缺失 summaryCN 的记录补中文兜底。
页面英文模式读取 summary（映射到 summaryEn），中文模式读取 summaryCN。
"""
import json
import re
import shutil
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "archive-data" / "2026.js"

EN = {
"20261202-indrajit-sharma": "Composed scores for films including My Name Is Khan, Bhaag Milkha Bhaag, Raazi and Zindagi Na Milegi Dobara over a career spanning more than three decades.",
"20261202-dong-abay": "Known for lyrics that blend social observation, humour and critique; best known for Banal Na Aso, Santong Kabayo, Esem and Tsinelas.",
"20261202-zhu-wei-jiu": "Specialised in constitutional and administrative law, administrative litigation and 'one country, two systems' legal issues; established the Zhu Weijiu Chinese Law Award Fund.",
"20261201-liu-shi-de": "Devoted his life to the study of classical Chinese fiction and drama; formerly president of the Chinese Association for Studies of Romance of the Three Kingdoms and vice-president of the Chinese Association for Studies of Dream of the Red Chamber.",
"20261201-vladimir-sangi": "Member of the USSR Union of Writers and chairman of the Russian Union of Writers; long advocated for the rights and culture of Sakhalin's indigenous peoples.",
"20261201-abhijit-gangopadhyay": "Began in Bengali theatre before moving through the judiciary and parliamentary politics; elected to parliament in 2024.",
"20261201-warren-buffett": "A defining figure in value investing, he turned Berkshire Hathaway from a textile mill into a diversified holding company worth over a trillion dollars.",
"20261201-michael-caine": "From Alfie and The Italian Job to Batman and Interstellar, he appeared in more than a hundred films over eight decades and became an icon of British cinema.",
"20261201-wang-chao-wen": "Of Miao ethnicity, born in October 1930; served as governor of Guizhou Province from 1983 to 1993, leading the province for a decade.",
"20261201-zhou-pei-shun": "Born in 1962, he took silver by a 0.1 kg margin at the 1984 Olympics and won the snatch gold at the same year's world championships; after retirement he coached for over thirty years at his hometown sports school.",
"20261201-ye-xiao-xin": "Born in 1927 in Jian'ou, Fujian; graduated from Peking University's law department in 1951 and taught and researched jurisprudence and legal history for over forty years.",
"20261201-jose-chameleone": "Sang in Swahili, English and Luganda; best known for Jamila, Kipepeo and Mama Mia, blending rumba, reggae and Afrobeat.",
"20261201-liu-zhen-yuan": "Born in 1934; graduated from the Central-South Institute of Mining and Metallurgy in 1955, studied as a postgraduate at the USSR Academy of Sciences from 1956, and served as deputy mayor of Shanghai from 1983 to 1993.",
"20261130-n-prabhakaran": "Wrote novels, poetry, drama and literary criticism; named a fellow of the Kerala Sahitya Akademi in 2022.",
"20261130-jamar-cain": "Transitioned from professional player to defensive line coach; coached the NFL's Denver Broncos from 2023 until his death.",
"20261130-paul-mcguinness": "Founded Principle Management and worked with U2 for 35 years, also a music publisher and record and film producer.",
"20261130-ondrej-weissmann": "Played 14 seasons in the Czech Extraliga, later serving as assistant coach of the Czech men's national ice hockey team.",
"20261130-kim-byong-joon": "Former South Korean deputy prime minister and minister of education and human resources development; briefly nominated for prime minister in 2016 before the nomination was withdrawn.",
"20261130-vijaya-rajadhyaksha": "Spent a lifetime researching and teaching Marathi literature; headed the Marathi department at SNDT Women's University and received the Sahitya Akademi Award.",
"20261130-chris-haiveta": "Served as deputy prime minister, opposition leader, finance minister and governor of Gulf Province; resigned amid the Sandline affair in 1997.",
"20261130-haloti-ngata": "Drafted in the first round by the Baltimore Ravens in 2006; a five-time Pro Bowler over 13 seasons, of Tongan descent.",
"20261128-lin-gang": "Moved from New Year prints and revolutionary history painting to abstraction, a pioneer and defining figure in the education of New China's oil painters.",
"20261128-xuan-ying": "From revolutionary arts propaganda to pioneering theatre in Shaanxi, took part in staging several classics that entered the annals of Shaanxi theatre.",
"20261125-li-chongguang": "Author of Fundamentals of Music Theory, New China's first systematic basic music-theory textbook, often called musicians' 'Xinhua Dictionary'.",
"20261125-sun-liqiang": "Took charge of the century-old Changyu brand in 1989, led its A- and B-share listings and brought the Chinese wine label to the world.",
"20261117-wang-wenxue": "A pioneer in diagnosing radiation sickness and nuclear emergency medicine, designer of the prototype of Peking University Third Hospital's five-petalled plum emblem, and a donor of his corneas after death.",
}

CJK = re.compile(r"[\u4e00-\u9fff]")

def main():
    raw = P.read_text(encoding="utf-8")
    m = re.match(r"(//[^\n]*\nwindow\.ARCHIVE_2026 = )(\[[\s\S]*?\])(\s*;\s*)$", raw)
    if not m:
        raise SystemExit("无法解析 2026.js 结构")
    head, body, tail = m.groups()
    data = json.loads(body)
    by_id = {x["id"]: x for x in data}
    missing = [k for k in EN if k not in by_id]
    if missing:
        raise SystemExit("找不到 id: " + repr(missing))

    changed = 0
    cn_filled = 0
    for rid, en in EN.items():
        x = by_id[rid]
        cn = x.get("summary") or ""
        if not cn or not CJK.search(cn):
            print("警告：%s 的 summary 非中文，跳过：%r" % (rid, cn))
            continue
        if not x.get("summaryCN"):
            x["summaryCN"] = cn
            cn_filled += 1
        x["summary"] = en
        changed += 1

    shutil.copy2(P, str(P) + ".before-summary-en-20261203")
    out = head + json.dumps(data, ensure_ascii=False, indent=2) + tail
    P.write_text(out, encoding="utf-8")
    print("已英文化 summary:", changed, "| 补 summaryCN:", cn_filled)

    left = [x["id"] for x in data if x.get("summary") and CJK.search(x["summary"])]
    print("2026 库剩余中文 summary:", len(left), left[:10])

if __name__ == "__main__":
    main()
