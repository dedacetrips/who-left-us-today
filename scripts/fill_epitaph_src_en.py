#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-03：为全部 100 条墓志铭补齐英文来源简述（SRC_EN）。"""
import json
import re
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "epitaphs.html"

SRC = {
"qigong": "Qi Gong, self-composed epitaph, written in 1978 and carved at his tomb at Babaoshan. Via CCTV.com, 'In Memory of Mr. Qi Gong', and People's Daily Online.",
"shencongwen": "Front of Shen Congwen's tombstone, by the Tuo River in Phoenix Ancient Town; the words were spoken by him in his lifetime. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"laoshe": "Lao She's 'Oath of Enlistment' (1938), a self-composed inscription. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"zhangdai": "Excerpt from Zhang Dai's self-written epitaph. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"taoyuanming": "Tao Yuanming's self-composed funeral oration, written in 427 CE, from Collected Works of Tao Yuanming; excerpt. Translation referenced from Gushiwen.",
"lixingzhi": "History of the Northern Dynasties, vol. 88. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"luoyihe": "Line from Luo Yihe's poem 'Born a Weakling', carved on his tombstone. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"stendhal": "Stendhal's self-written epitaph, Montmartre Cemetery, Paris; the original is in Italian, and the stone reads 'wrote, loved, lived'. Via The Paper and Guangming Daily.",
"franklin": "Benjamin Franklin, epitaph composed in 1728. Via USHistory.org, 'Biography of Benjamin Franklin: Appendix VIII', and the University of Hong Kong.",
"gay": "John Gay's self-written epitaph, Westminster Abbey. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"keats": "John Keats's self-written epitaph, composed on his deathbed in 1821. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"eliot": "From Four Quartets, inscribed on a church memorial plaque as requested in his will. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"bukowski": "Charles Bukowski's tombstone, from a letter to a friend. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"marx": "Karl Marx, Theses on Feuerbach, thesis XI, inscribed on his tombstone at Highgate Cemetery, London. Via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"wangji": "Wang Ji's self-composed epitaph, written on his deathbed in 644 (Zhenguan 18, Tang dynasty), from Quan Tang Wen; inscription section.",
"xuwei": "Closing inscription of Xu Wei's self-written epitaph, Ming dynasty; from Collected Works of Xu Wenchang and Wikisource.",
"hushi": "Epitaph for Hu Shi by Mao Zishui, 1962; Hu Shi's tomb is in Hu Shi Park beside Academia Sinica, Taipei. Via China News Service and The Paper.",
"luxun": "From Lu Xun's Wild Grass, 'The Tombstone Inscription', a fictional self-inscription; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"weissuin": "Epitaph for Wei Suyuan written by Lu Xun, Wan'an Cemetery, Beijing; via Guangming Daily, 'Ink at Wan'an', and Tencent News, 'Stories from the Capital'.",
"nieer": "Inscription for Nie Er quoting French poet Corrato; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound', and Phoenix Reading.",
"wangguowei": "Memorial inscription for Wang Guowei by Chen Yinke, erected at Tsinghua University in 1928; excerpt. Via Shanxi Normal University History Youth, 'Ten Most Personal Epitaphs in Chinese History'.",
"taoxingzhi": "Tao Xingzhi's last teaching, inscribed on the pillars of the memorial arch at his tomb in Xiaozhuang, Nanjing, in the calligraphy of Guo Moruo; via Sogou Baike, 'Tao Xingzhi's Tomb'.",
"hanxin": "Couplet at Han Xin's tomb shrine; via Shanxi Normal University History Youth, 'Ten Most Personal Epitaphs in Chinese History'.",
"chenbaichen": "Self-inscribed tombstone of Chen Baichen, Wan'an Cemetery, Beijing; via Tencent News, 'Stories from the Capital'.",
"newton": "Epitaph for Newton composed by Alexander Pope; the tombstone actually bears the Latin inscription for the mortal remains of Newton. Via Toutiao and NetEase compilations.",
"shelley": "Shelley's epitaph quoting Shakespeare's The Tempest; the stone also bears the Latin Cor Cordium (heart of hearts). Via Wenhui Daily and Toutiao.",
"kant": "Closing lines of Kant's Critique of Practical Reason, inscribed on his tombstone; Yu Kuang-chung translation. Via Toutiao and Wenhui Daily.",
"shakespeare": "Inscription on Shakespeare's tombstone at Holy Trinity Church, Stratford-upon-Avon, traditionally said to be self-composed; via Wenhui Daily and NetEase.",
"rousseau": "Rousseau's epitaph; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound', and NetEase.",
"hemingway": "Hemingway's epitaph; via Wenhui Daily and NetEase.",
"pullman": "Pushkin's self-composed epitaph; via Wenhui Daily and NetEase.",
"yeats": "Final lines of a poem written shortly before Yeats's death, from Under Ben Bulben, inscribed on his tombstone; via Wenhui Daily and NetEase.",
"boltzmann": "Boltzmann's tombstone bears only his thermodynamic formula; via Wenhui Daily and NetEase.",
"rudolf": "Rudolf van Ceulen spent his life calculating pi to 35 decimal places; the value is carved on his tombstone; via Wenhui Daily and NetEase.",
"dumas": "Self-composed by Alexandre Dumas fils during his lifetime, Montmartre Cemetery, Paris; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"shaw": "George Bernard Shaw's self-composed epitaph; via Wenhui Daily and NetEase.",
"jefferson": "Jefferson's self-written epitaph; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"voltaire": "Inscription at Voltaire's tomb in the Panthéon, Paris; via Wenhui Daily and NetEase.",
"aristophanes": "Epitaph for Aristophanes by Plato; via Wenhui Daily and NetEase. The original Greek inscription appears in classical collections.",
"mlk": "Closing words of his final speech, later inscribed on his tombstone; via Wenhui Daily and Toutiao compilations.",
"dickens": "Dickens's dying wish, Westminster Abbey burial ground; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"degaulle": "De Gaulle's tombstone bears only his name; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"rabelais": "Rabelais's epitaph; via NetEase, '30 Strange Epitaphs'.",
"frost": "Frost's epitaph, quoting his poem 'The Lesson for Today'; via NetEase, '30 Strange Epitaphs'.",
"noguchi": "Hideyo Noguchi's epitaph; via NetEase, '30 Strange Epitaphs'.",
"borchert": "Jorge Luis Borges's epitaph; via NetEase, '30 Strange Epitaphs'.",
"raphael": "Inscription on Raphael's tombstone; via Wenhui Daily and NetEase.",
"caoyu": "Ba Jin, aged 92, inscribed the tombstone for Cao Yu, Wan'an Cemetery, Beijing; via Ministry of Civil Affairs, 'Ink of a Thousand Fragrances', and Tencent News, 'Stories from the Capital'.",
"daiwangshu": "Inscribed by Mao Dun, Wan'an Cemetery, Beijing; via Guangming Daily, 'Ink at Wan'an', and Tencent News, 'Stories from the Capital'.",
"zhuziqing": "Inscribed by Feng Youlan, Wan'an Cemetery, Beijing; via Guangming Daily, 'Ink at Wan'an', and Baidu Baike, 'Zhu Ziqing's Tomb'.",
"fengyoulan": "Feng Youlan's tombstone, Wan'an Cemetery, Beijing; via Guangming Daily, 'Ink at Wan'an'.",
"qianxuantong": "Inscription by Qian Xuantong for his son Qian Sanqiang on Double Tenth Day 1933, later carved on Qian Sanqiang's tombstone, Futian Cemetery, Beijing; via Tencent News, 'Stories from the Capital'.",
"qiansanqiang": "Inscribed by his father Qian Xuantong on Double Tenth Day 1933, later carved on his tombstone, Futian Cemetery, Beijing; via Tencent News, 'Stories from the Capital'.",
"churchill": "Churchill's self-composed epitaph; via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph', and VOGUE.",
"hitchcock": "Written by Hitchcock at a magazine's invitation to 'write your own epitaph'; via Phoenix Reading and VOGUE.",
"milligan": "Tombstone in East Sussex, England, inscribed in Irish; via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph', and VOGUE.",
"hirschfeld": "Self-composed epitaph of American cartoonist Harry Hirschfeld; via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"laurel": "Stan Laurel's dying quip, reportedly never actually carved on the tombstone, per Phoenix Reading; via Phoenix Reading and VOGUE.",
"clarke": "Epitaph of British science-fiction writer Arthur C. Clarke; via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"poe": "Refrain from Poe's poem 'The Raven', often cited as his epitaph; via Phoenix Reading and NetEase.",
"twain": "Mark Twain's epitaph; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound', Phoenix Reading and VOGUE.",
"jenner": "Inscription on the tombstone of Edward Jenner, pioneer of smallpox vaccination, composed by a friend; via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"kepler2": "Kepler's epitaph, original in Latin, Chinese based on Huang Lanlan's translation; via Phoenix Reading and Huatu Education.",
"dickinson": "From a poem by Emily Dickinson, often used as her epitaph; via Phoenix Reading, 'They Condensed a Lifetime into an Epitaph'.",
"patton": "General Patton's tombstone bears only his name, rank, place and date of death, the same as a soldier's; via China News Service, 'Life's Final Cadence', and Qilu Evening News.",
"washington": "Inscription on Washington's tombstone at Mount Vernon; the tomb door also reads 'Here rests General Washington'. Via China News Service, 'Life's Final Cadence'.",
"schubert": "Epitaph for Schubert by his friend, the poet Grillparzer; buried at Währing Cemetery, Vienna, beside Beethoven; via China News Service, 'Life's Final Cadence'.",
"feynman": "Inscription on Feynman's tombstone; colleague Schwinger wrote another, 'He was an honest man...'. Via China News Service, 'Life's Final Cadence', and VOGUE.",
"monroe": "Marilyn Monroe's epitaph: the three numbers are bust, waist and hip measurements in inches; R.I.P. means 'Rest in Peace'; via Wenhui Daily, NetEase and VOGUE.",
"archimedes": "Ancient Greek mathematician Archimedes' tombstone bore a diagram inscription; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound', and Xianning Daily.",
"gauss": "German mathematician Gauss's tombstone bears a regular heptadecagon; via Xianning Daily, 'Epitaphs of World Famous Figures'.",
"pasteur": "French biologist Pasteur's tombstone bears a group of animals; via Wenhui Daily and Xianning Daily, 'Epitaphs of World Famous Figures'.",
"musset": "French Romantic poet Alfred de Musset's self-composed six-line verse epitaph; via Wenhui Daily, Xianning Daily and VOGUE.",
"hugo": "Victor Hugo's epitaph; Wenhui Daily also records another version, 'I hope my grave is like hers...'. Via NetEase and Wenhui Daily.",
"beethoven": "German composer Beethoven's epitaph; via Wenhui Daily, NetEase and VOGUE.",
"melvin": "Epitaph of Melvin, a US Vietnam veteran dismissed for his homosexuality; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"jonson": "Epitaph of Ben Jonson, English Renaissance dramatist and poet; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"euripides": "Funerary verse for the tragic poet Euripides by the Athenians, inscribed on his tombstone; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"shikhovich": "Tombstone of Soviet entomologist Shikhovich bears a butterfly wing; via Wenhui Daily, '36 Epitaphs, Simple Yet Profound'.",
"maclaurin": "Epitaph of Scottish mathematician Colin Maclaurin; via NetEase, 'Qingming Ancestor Worship: 30 Strange Epitaphs in 3 Minutes'.",
"descartes": "Epitaph of French philosopher and mathematician René Descartes; via VOGUE, 'Epitaphs of the Masters in Fashion, Art and Science'.",
"galileo": "Epitaph of Italian scientist Galileo Galilei; via Huatu Education, 'Scientists and Epitaphs in Civil Service Exam General Knowledge'.",
"einstein": "Einstein's epitaph, Chinese text via Huatu Education, 'Scientists and Epitaphs in Civil Service Exam General Knowledge'.",
"leigh": "Vivien Leigh's tombstone quotes Shakespeare's verse addressed to Cleopatra; via VOGUE.",
"kelly": "Grace Kelly, Princess of Monaco and actress, said in an ABC interview that she wished this as her epitaph; via VOGUE.",
"bergman": "Swedish actress Ingrid Bergman's epitaph; via VOGUE, 'Epitaphs of the Masters in Fashion, Art and Science'.",
"taylor": "Epitaph of British actress Elizabeth Taylor, bearing only her full name and birth and death years; via VOGUE.",
"davis": "English inscription on Bette Davis's tombstone, a summary of her life; via VOGUE.",
"garbo": "Swedish actress Greta Garbo's epitaph; via VOGUE, 'Epitaphs of the Masters in Fashion, Art and Science'.",
"hepburn": "Audrey Hepburn's tombstone is a marble cross bearing only her name and birth and death years; via VOGUE.",
"rickjames": "American funk musician Rick James's epitaph; via VOGUE.",
"voltaire_heart": "Voltaire's heart was kept by the Comte de Villette, with a separate marble tomb and inscription; via China News Service, 'Life's Final Cadence', and Qilu Evening News.",
"baijuyi": "Self-composed epitaph of Bai Juyi, 'Epitaph of Mr. Drunken Chant', from Quan Tang Wen vol. 679 and Wikisource.",
"tangyin": "Excerpt from the inscription of Zhu Yunming's 'Epitaph and Inscription for Tang Ziwu', written for his friend Tang Yin (Tang Bohu), from Huai Xing Tang Ji vol. 17 and Baidu Baike.",
"shizhong": "Inscription from Yuan Mei's 'Epitaph for Mr. Shi', written for his tutor Shi Zhong (courtesy name Yuzan), from Xiao Cang Shan Fang Wen Ji and Wikisource.",
"dongting": "Excerpt from Liu Yuxi's 'Epitaph for Former Jingnan Military Commissioner Dong', from Quan Tang Wen vol. 610 and Wikisource.",
"wanga": "Excerpt from Wang Yangming's 'Epitaph for Mr. Yizhi', written for his uncle Wang Ai (courtesy name Dezhang), from Collected Works of Wang Yangming vol. 25 and Wikisource.",
"dingtaigong": "Inscription from Yuan Mei's 'Epitaph for Madame Ding, Mother of Gao', from Xiao Cang Shan Fang Wen Ji and Wikisource.",
"qianzhongshu": "Qian Zhongshu's dying wish; via Jiangjiangjia, 'Qingming: Remembering the Deceased — Last Words of Cultural Figures'.",
"yangjiang": "Yang Jiang's dying wish, like her husband Qian Zhongshu's: no memorial service and no keepsake ashes; via Jiangjiangjia, 'Qingming: Remembering the Deceased'.",
}

def main():
    html = P.read_text(encoding="utf-8")
    m = re.search(r"(  const SRC_EN = )\{[\s\S]*?\n  \};", html)
    if not m:
        raise SystemExit("找不到 SRC_EN 定义")
    lines = ["  const SRC_EN = {"]
    for k, v in SRC.items():
        lines.append("    %s: %s," % (json.dumps(k), json.dumps(v, ensure_ascii=False)))
    lines.append("  };")
    html = html[:m.start()] + "\n".join(lines) + html[m.end():]
    P.write_text(html, encoding="utf-8")
    print("SRC_EN 已写入", len(SRC), "条")

    # 文本级自检：每个 key 都应出现在写入内容中
    unmatched = [k for k in SRC if ('"%s":' % k) not in html]
    print("未写入:", unmatched)

if __name__ == "__main__":
    main()
