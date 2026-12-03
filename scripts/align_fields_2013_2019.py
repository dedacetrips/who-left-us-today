# -*- coding: utf-8 -*-
"""按 2026 的 24 字段标准对齐 2013-2019 年度档案数据（本地，不上线）。
规则与 2020-2025 批次完全一致：
1. 字段顺序、集合对齐 2026 标准（24 字段），缺失字段补空默认值
2. identityEn：
   - 英文 identity -> 去尾句号复用原文；首段为英文人名时用 split_name 去掉
   - 中文 identity -> 反向词典 identity-cn-to-en-map.json 优先，
     其次用正向词典反向拼装（国别+职业，首字母大写），兜底留空
3. identityCN / summaryCN / bioEn / factsEn 保持原值或补空默认值
4. 写回前备份 .before-field-align-<时间戳>（仅首次）
"""
import re, json, os, sys, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
sys.path.insert(0, os.path.join(BASE, 'scripts'))
import identity_cn as ic
import translate_identity as ti

def load(path):
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'^\s*window\.ARCHIVE_\d+\s*=\s*', '', s)
    return json.loads(s.strip().rstrip(';').strip())

def han(s):
    return bool(re.search(r'[\u4e00-\u9fff]', s or ''))

STD = list(load(os.path.join(AD, '2026.js'))[0].keys())
DEFAULTS = {'summaryCN': '', 'identityEn': '', 'bioEn': '', 'factsEn': []}

rev = json.load(open(os.path.join(AD, 'identity-cn-to-en-map.json'), encoding='utf-8'))

# 英文侧噪声片段：模板占位符，反向翻译时必须剔除
EN_NOISE = re.compile(
    r'^(in the field of|member of the|academician of the|fellow of the|'
    r'professor of the|director of the|who|the|of|and|a|an)$', re.I)

zh2en = {}
def _add_zh(en, zh):
    if not zh or not en:
        return
    if EN_NOISE.match(en.strip()):
        return
    cleaned = re.sub(r'\b(in the field of|member of the|academician of the|fellow of the)\b', '', en, flags=re.I)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip(' ,')
    if not cleaned:
        return
    zh2en.setdefault(zh, cleaned)

for en, zh in ic.NATION.items():
    _add_zh(en, zh)
for en, zh in ic.PHRASE.items():
    _add_zh(en, zh)
for en, zh in ti.PHRASES.items():
    _add_zh(en, zh)

# 自定义补充：词典缺失的高频中文身份片段
CUSTOM = {
    '印尼华裔': 'Indonesian-Chinese', '华裔': 'Chinese-descended',
    '社会活动人士': 'social activist', '社会活动家': 'social activist',
    '航拍摄影师': 'aerial photographer', '企业家': 'entrepreneur',
    '企业高管': 'business executive', '英语语法学者': 'English grammar scholar',
    '声乐教育家': 'vocal pedagogue', '古典女高音': 'classical soprano',
    '空军飞行员': 'Air Force pilot', '藏族佛教导师': 'Tibetan Buddhist teacher',
    '话剧导演': 'stage play director', '教育学学者': 'education scholar',
    '奥运运动员': 'Olympic athlete', '围棋棋手': 'Go player',
    '战术家': 'strategist', '武术教练': 'martial arts coach',
}
for zh, en in CUSTOM.items():
    zh2en[zh] = en
# 反向词典最高优先级
zh2en.update(rev)
ZH2EN_ITEMS = sorted(zh2en.items(), key=lambda x: -len(x[0]))

def zh_identity_to_en(s):
    """把中文身份按最长匹配切分为英文片段，用 ' ' 连接，首字母大写。"""
    if not s:
        return ''
    rest = s.strip('· 、,，')
    out = []
    seen = set()
    guard = 0
    while rest and guard < 60:
        guard += 1
        hit = None
        for zh, en in ZH2EN_ITEMS:
            if rest.startswith(zh):
                hit = (zh, en)
                break
        if hit:
            en = hit[1]
            if en.lower() not in seen:
                out.append(en)
                seen.add(en.lower())
            rest = rest[len(hit[0]):].strip('· 、,，')
        else:
            rest = rest[1:].strip('· 、,，')
    text = ' '.join(x for x in out if x).strip()
    if text:
        text = text[0].upper() + text[1:]
    return text

def make_identity_en(row):
    ident = (row.get('identity') or '').strip()
    if not ident:
        return ''
    if han(ident):
        en = rev.get(ident.strip())
        if en:
            return en
        return zh_identity_to_en(ident)
    s = ident.rstrip('.').strip()
    head, rest = ic.split_name(s)
    if rest and len(rest.strip()) >= 2:
        s = rest.strip()
    return s

def main():
    summary = {}
    bak_tag = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    for y in range(2013, 2020):
        path = os.path.join(AD, f'{y}.js')
        raw = open(path, encoding='utf-8').read()
        rows = load(path)
        stat = {'total': len(rows), 'ie_filled': 0, 'ie_zh_fallback': 0, 'ie_empty': 0}
        new_rows = []
        for r in rows:
            row = {k: r.get(k, DEFAULTS.get(k, [] if k in ('factsEn','facts','fields') else '')) for k in STD}
            for lk in ('facts', 'factsEn', 'fields'):
                if not isinstance(row.get(lk), list):
                    row[lk] = []
            # 中文身份：幂等重算；英文身份：仅在缺失时补算
            need = han(row.get('identity', '')) or not (row.get('identityEn') or '').strip()
            if need:
                en = make_identity_en(row)
                row['identityEn'] = en
                if en:
                    stat['ie_filled'] += 1
                    if han(row.get('identity', '')) and row['identity'] not in rev:
                        stat['ie_zh_fallback'] += 1
                else:
                    stat['ie_empty'] += 1
            new_rows.append(row)
        out = f'window.ARCHIVE_{y} = ' + json.dumps(new_rows, ensure_ascii=False, indent=2) + ';\n'
        bak = path + '.before-field-align-' + bak_tag + '.js'
        open(bak, 'w', encoding='utf-8').write(raw)
        open(path, 'w', encoding='utf-8').write(out)
        summary[y] = stat
        print(f'{y}: {stat}')
    print('\n完成。')

if __name__ == '__main__':
    main()
