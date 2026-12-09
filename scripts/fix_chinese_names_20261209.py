#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""修正 74 条中国籍人物姓名未翻译/英文残留问题。

问题：这批记录的 name 字段为英文/拼音，正确中文名被错放在 identity 字段里
（如 name='Lily Wong Fillmore'，identity='莉莉·王·菲尔莫尔·美国语言学家'）。
部分 nameOrig 还带职业描述尾巴（如 'Henry Lee Taiwanese-American forensic scientist'）。

修复：为 74 条逐一校订中文名，写入 name；清理 nameOrig 为纯英文名；
同步 identity 中的中文名前缀；同步首页表与分片。
"""
import json, re, shutil, datetime

BASE = '/workspace/memento-web'

# id -> (正确中文名, 清理后的纯英文名)
FIX = {
 '20261026-lily-wong-fillmore': ('莉莉·王·菲尔莫尔', 'Lily Wong Fillmore'),
 '20261020-gordon-cheng': ('戈登·郑', 'Gordon Cheng'),
 '20261017-michael-cheng-politician': ('迈克尔·郑', 'Michael Cheng'),
 '20261012-liu-changcheng-volleyball': ('刘长城', 'Liu Changcheng'),
 '20260929-shi-wenbo': ('施文博', 'Shi Wenbo'),
 '20260929-amos-rapoport': ('阿莫斯·拉波波特', 'Amos Rapoport'),
 '20260928-jimmy-lim': ('林吉米', 'Jimmy Lim'),
 '20260924-moses-tay': ('郑新才', 'Moses Tay'),
 '20260913-liang-shaoji': ('梁绍基', 'Liang Shaoji'),
 '20260905-jean-pierre-clar': ('让-皮埃尔·克拉尔', 'Jean-Pierre Clar'),
 '20260902-lau-siu-ming-p1657955': ('刘兆铭', 'Lau Siu-ming'),
 '20260901-he-yong-rock-musician': ('何勇', 'He Yong'),
 '20260824-chen-wu-politician': ('陈武', 'Chen Wu'),
 '20260822-alejandro-larrea': ('亚历杭德罗·拉雷亚', 'Alejandro Larrea'),
 '20260821-yao-eng-chi': ('姚英吉', 'Yao Eng-chi'),
 '20260817-liu-jiyuan-engineer': ('刘继原', 'Liu Jiyuan'),
 '20260810-russell-jack': ('罗素·杰克', 'Russell Jack'),
 '20260807-wimal-dissanayake': ('维马尔·迪萨纳亚克', 'Wimal Dissanayake'),
 '20260805-peter-lai-lyricist': ('黎彼得', 'Peter Lai'),
 '20260726-wang-kai-actor': ('王凯', 'Wang Kai'),
 '20260726-teddy-wang-actor': ('王泰迪', 'Teddy Wang'),
 '20260722-wang-quanying': ('王全英', 'Wang Quanying'),
 '20260718-chen-gang-composer': ('陈钢', 'Chen Gang'),
 '20260715-ackbar-abbas': ('阿巴斯', 'Ackbar Abbas'),
 '20260710-chua-mia-tee': ('蔡明智', 'Chua Mia Tee'),
 '20260701-william-poon': ('潘威廉', 'William Poon'),
 '20260626-alain-roux-historian': ('阿兰·鲁', 'Alain Roux'),
 '20260616-bill-poon': ('潘比尔', 'Bill Poon'),
 '20260611-william-c-w-mow': ('毛昭宪', 'William C. W. Mow'),
 '20260611-lhasang-tsering': ('拉桑·次仁', 'Lhasang Tsering'),
 '20260611-chope-paljor-tsering': ('却佩·帕尔卓·次仁', 'Chope Paljor Tsering'),
 '20260610-ren-yanshen': ('任延申', 'Ren Yanshen'),
 '20260604-zhang-jiawei': ('张嘉伟', 'Zhang Jiawei'),
 '20260604-jin-ze-p1655777': ('金泽', 'Jin Ze'),
 '20260521-mary-ellen-edmunds': ('玛丽·埃伦·埃德蒙兹', 'Mary Ellen Edmunds'),
 '20260519-jacqui-chan': ('杰奎·陈', 'Jacqui Chan'),
 '20260507-zhang-anjian': ('张安建', 'Zhang Anjian'),
 '20260507-wang-yongguo': ('王国国', 'Wang Yongguo'),
 '20260502-peter-r-moody-jr': ('彼得·穆迪', 'Peter R. Moody Jr.'),
 '20260425-george-c-tiao': ('刁锦寰', 'George C. Tiao'),
 '20260415-mark-mobius': ('马克·莫比乌斯', 'Mark Mobius'),
 '20260414-franklin-f-kuo': ('郭富荣', 'Franklin F. Kuo'),
 '20260404-gian-carlo-michelini': ('詹卡洛·米凯利尼', 'Gian Carlo Michelini'),
 '20260327-henry-lee-forensic-scientist': ('李昌钰', 'Henry Lee'),
 '20260320-agosto-machado': ('阿戈斯托·马查多', 'Agosto Machado'),
 '20260311-keith-ingham': ('基思·英厄姆', 'Keith Ingham'),
 '20260302-alice-chien-chang': ('张简爱丽丝', 'Alice Chien Chang'),
 '20260301-gao-mingxuan': ('高铭暄', 'Gao Mingxuan'),
 '20260222-fan-tsung-pei': ('范宗沛', 'Fan Tsung-pei'),
 '20260217-ngari-rinpoche': ('阿沛·丹增曲杰活佛', 'Ngari Rinpoche Tulku'),
 '20260211-wai-kee-shun': ('韦基舜', 'Wai Kee-shun'),
 '20260207-shao-yu-ming': ('邵玉铭', 'Shao Yu-ming'),
 '20260204-marie-woo': ('吴玛丽', 'Marie Woo'),
 '20260203-wei-wenbin': ('魏文彬', 'Wei Wenbin'),
 '20260203-peng-qingyi': ('彭青仪', 'Peng Qingyi'),
 '20260202-john-macdonald-racing-driver': ('麦克唐纳', 'John MacDonald'),
 '20260125-li-wei-computer-scientist': ('李维', 'Li Wei'),
 '20260116-lu-hsin-min': ('吕秀敏', 'Lu Hsin-min'),
 '20260113-hun-yuan': ('混元', 'Hun Yuan'),
 '20260113-david-webb': ('大卫·韦布', 'David Webb'),
 '20260112-yao-chiang-lin': ('姚江林', 'Yao Chiang-lin'),
 '20260110-zhou-liwei': ('周立伟', 'Zhou Liwei'),
 '20260110-zhang-shaokang': ('张绍康', 'Zhang Shaokang'),
 '20260110-zhang-kerang': ('张克让', 'Zhang Kerang'),
 '20260110-yao-jianglin': ('姚江林', 'Yao Jianglin'),
 '20260110-wu-lintao': ('吴林涛', 'Wu Lintao'),
 '20260110-lin-chaoqiang': ('林超强', 'Lin Chaoqiang'),
 '20260110-jian-shuisheng': ('简水生', 'Jian Shuisheng'),
 '20260110-huang-dongbi': ('黄东璧', 'Huang Dongbi'),
 '20260110-dong-xiaoping': ('董晓萍', 'Dong Xiaoping'),
 '20260110-ang-ziming': ('昂自明', 'Ang Ziming'),
 '20260105-xiao-zhuang': ('肖庄', 'Xiao Zhuang'),
 '20260105-wang-zheng': ('王征', 'Wang Zheng'),
 '20260103-wang-zheng-vice-admiral': ('王征', 'Wang Zheng'),
}


def clean_identity(identity, name_cn):
    """identity 里若以中文名开头，保留全字段；否则补上中文名前缀。"""
    s = str(identity or '').strip()
    if s.startswith(name_cn):
        return s
    return f'{name_cn}·{s}' if s else name_cn


def main():
    ts = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for f in ['archive-data/2026.js', 'data/deaths.js', 'data/deaths-preview.js',
              'data/deaths-rest.js']:
        shutil.copy(f'{BASE}/{f}', f'{BASE}/{f}.before-names-{ts}')

    n = 0
    # ---- archive ----
    p = f'{BASE}/archive-data/2026.js'
    t = open(p, encoding='utf-8').read()
    arr, _ = json.JSONDecoder().raw_decode(t[t.index('['):])
    for r in arr:
        if r['id'] in FIX:
            cn, en = FIX[r['id']]
            r['name'] = cn
            r['nameOrig'] = en
            r['identity'] = clean_identity(r.get('identity'), cn)
            n += 1
    open(p, 'w', encoding='utf-8').write(
        '// 2026 年逝世人物（12-06/07/08 增量更新；按日期降序）\n'
        'window.ARCHIVE_2026 = ' + json.dumps(arr, ensure_ascii=False, separators=(',',':')) + ';\n')

    # ---- deaths.js / 分片 ----
    p = f'{BASE}/data/deaths.js'
    t = open(p, encoding='utf-8').read()
    d, _ = json.JSONDecoder().raw_decode(t[t.index('{'):])
    ci = {c: i for i, c in enumerate(d['cols'])}
    for row in d['rows']:
        if row[0] in FIX:
            cn, en = FIX[row[0]]
            row[ci['name']] = cn
            row[ci['nameOrig']] = en
            row[ci['identity']] = clean_identity(row[ci['identity']], cn)
    open(p, 'w', encoding='utf-8').write(
        'window.DEATHS_DATA = ' + json.dumps(d, ensure_ascii=False, separators=(',',':')) + ';\n')
    cols = d['cols']
    pv, rest = d['rows'][:50], d['rows'][50:]
    open(f'{BASE}/data/deaths-preview.js', 'w', encoding='utf-8').write(
        'window.DEATHS_PREVIEW = ' + json.dumps(
            {'cols': cols, 'rows': pv, 'meta': {'total': len(d['rows']), 'count': len(pv)}},
            ensure_ascii=False, separators=(',',':')) + ';\n')
    open(f'{BASE}/data/deaths-rest.js', 'w', encoding='utf-8').write(
        'window.DEATHS_REST = ' + json.dumps({'cols': cols, 'rows': rest},
            ensure_ascii=False, separators=(',',':')) + ';\n')
    print(f'已修正 {n} 条中国籍姓名（含 name / nameOrig / identity）')


if __name__ == '__main__':
    main()
