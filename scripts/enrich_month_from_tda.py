# -*- coding: utf-8 -*-
"""
按月把 TDA 详情页数据补入年度分片（可复用流水线）

数据文件：archive-data/tda-2000/jan-details.json
  people: {nameOrig: {identityEn, causeEn, wiki, bioEn}}
补入规则（定稿版）：
  - 只补空缺，不覆盖已有值
  - 死因：字典 aliases 匹配 → 规范词 + 大类；未收录保留原意译 + 疾病类
  - 身份：英文身份译中文标签（人工/规则），写入 identity
  - summary：identity 中文 + 死因（若有）
  - bio：写入中文生平
  - fields：按身份关键词映射到 11 类
  - wikipedia / source：TDA 详情页 URL + 来源页 URL
用法: python3.11 scripts/enrich_month_from_tda.py 2000 jan
"""
import os, sys, json, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEAR = sys.argv[1] if len(sys.argv) > 1 else '2000'
MONTH = sys.argv[2] if len(sys.argv) > 2 else 'jan'
MONTH_NUM = {'jan': '01', 'feb': '02', 'mar': '03', 'apr': '04', 'may': '05', 'jun': '06',
             'jul': '07', 'aug': '08', 'sep': '09', 'oct': '10', 'nov': '11', 'dec': '12'}.get(MONTH, '01')
DETAILS = os.path.join(BASE, 'archive-data', f'tda-{YEAR}', f'{MONTH}-details.json')
TARGET = os.path.join(BASE, 'archive-data', f'{YEAR}.js')
DICT = os.path.join(BASE, 'archive-data', '死因规范字典.json')

# 死因英文 → 中文译名（含字典未收录的补充英文原意译）
CAUSE_EN_CN = {
    'heart attack': '心脏病发作', 'ruptured aorta': '主动脉破裂',
    'leukemia': '白血病', 'cancer': '癌症', 'lung cancer': '肺癌',
    'kidney failure': '肾衰竭', 'heart failure': '心力衰竭',
    'stroke': '中风', 'pneumonia': '肺炎', 'drowning': '溺水',
    'car accident': '交通事故', 'suicide': '自杀',
    'assassinated': '遇刺', 'assassination': '遇刺',
    'execution by lethal injection': '注射死刑处决', 'lethal injection': '注射死刑',
    'amyotrophic lateral sclerosis': '肌萎缩侧索硬化症', "parkinson's disease": '帕金森病',
    'parkinson disease': '帕金森病', 'abdominal cancer': '腹部癌症',
}

# 身份关键词 → 领域（11 类）
FIELD_RULES = [
    ('影视', ['actor', 'actress', 'film', 'director', 'television', 'cinema', 'tv ']),
    ('文艺', ['writer', 'author', 'cartoonist', 'artist', 'poet', 'journalist', 'novelist', 'musician', 'composer', 'singer', 'painter', 'critic']),
    ('传媒', ['journalist', 'critic', 'editor', 'broadcast', 'media']),
    ('军政', ['government', 'official', 'politician', 'military', 'general', 'intelligence', 'president', 'prime minister', 'diplomat', 'senator']),
    ('科技', ['scientist', 'physicist', 'chemist', 'engineer', 'mathematician', 'inventor', 'astronomer', 'biologist']),
    ('医药', ['doctor', 'physician', 'surgeon', 'medical', 'nurse', 'pharmacologist']),
    ('体育', ['athlete', 'football', 'baseball', 'basketball', 'boxer', 'wrestler', 'golf', 'soccer', 'player', 'trumpeter']),
    ('商业', ['businessman', 'entrepreneur', 'executive', 'banker', 'ceo']),
    ('宗教', ['priest', 'bishop', 'rabbi', 'theologian', 'cardinal', 'monk']),
    ('社科', ['professor', 'academic', 'educator', 'historian', 'economist', 'sociologist', 'philosopher', 'educator']),
]

# 身份英文 → 中文（逐条人工核对，未收录则回退保留英文）
IDENTITY_CN = {
    'Colin Vaughan': '澳大利亚裔加拿大电视记者、建筑师、城市活动家',
    'Bernhard Wicki': '奥地利演员、电影导演',
    'Xie Bingying': '中国军人、作家',
    'Henry Pleasants': '美国音乐评论家、情报官',
    'Louis Mucci': '美国爵士小号手',
    'Adam Yarmolinsky': '美国学者、作家、政府官员',
    'Vic Schoen': '美国乐队指挥、编曲家、作曲家',
    'Don Martin': '美国漫画家（《MAD》杂志）',
    'Klaus Wennemann': '德国影视演员',
}

# 死因大类（与 normalize_cause.py 一致）
DISEASE_KW = ['癌', '白血病', '心脏', '主动', '中风', '肺', '肾', '衰', '炎', '病', '衰竭', '主动脉', '帕金森', '萎缩', '硬化']


def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())


def cause_map(en):
    """死因英文 → (规范中文, 大类)"""
    if not en:
        return None, None
    key = en.lower().strip()
    cn = CAUSE_EN_CN.get(key)
    if not cn:
        # 查字典 aliases
        d = json.load(open(DICT, encoding='utf-8'))
        for x in d:
            if key in [a.lower() for a in x['aliases']] or key == x['en'].lower():
                return x['name'], x['category']
        cn = en  # 未收录保留原文
    cat = None
    if any(k in cn for k in DISEASE_KW):
        cat = '疾病'
    elif any(k in cn for k in ['遇刺','处决','枪','刺','杀','谋杀','爆炸','空袭','战争','阵亡']):
        cat = '暴力冲突'
    elif any(k in cn for k in ['交通','事故','溺','跌','坠','火灾','中毒']):
        cat = '意外事故'
    elif '自杀' in cn:
        cat = '自杀'
    return cn, cat


def fields_map(identity_en):
    s = (identity_en or '').lower()
    got = []
    for field, kws in FIELD_RULES:
        if any(k in s for k in kws):
            got.append(field)
    # 去重保序，最多 3 个
    out = []
    for f in got:
        if f not in out:
            out.append(f)
    return out[:3]


def main():
    det = json.load(open(DETAILS, encoding='utf-8'))
    # 中文身份映射：优先读详情文件的 _identityCn，回退到脚本内置表
    identity_cn = dict(IDENTITY_CN)
    identity_cn.update(det.get('_identityCn', {}))
    s = open(TARGET, encoding='utf-8').read()
    arr = json.loads(s[s.index('['):s.rindex(']') + 1])
    idx = {norm(x.get('nameOrig')): x for x in arr}

    changed = []
    for name, d in det['people'].items():
        row = idx.get(norm(name))
        is_new = False
        if not row:
            # TDA 独有且详情完整（有身份+来源）→ 新增记录
            if not (d.get('identityEn') and d.get('wiki')):
                continue
            slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
            row = {
                'id': f'{YEAR}-tda-{norm(name)}',
                'date': d.get('date') or f'{YEAR}-{MONTH_NUM}-15',  # 真实死日优先；缺则月中占位
                'name': name, 'nameOrig': name, 'country': '',
                'age': d.get('age'), 'fields': [], 'identity': '', 'summary': '',
                'bio': '', 'facts': [], 'obit': None, 'portrait': None,
                'source': 'thedeathsarchive.com', 'region': '',
                'verified': 'auto', 'causeOfDeath': None,
                'causeCategory': None, 'wikipedia': None,
            }
            arr.append(row)
            idx[norm(name)] = row
            is_new = True
        filled = {}
        if is_new:
            filled['_new_record'] = True
        # 身份（中文）
        idcn = identity_cn.get(name)
        if idcn and not row.get('identity'):
            row['identity'] = idcn
            filled['identity'] = idcn
        # 死因 + 大类
        cn, cat = cause_map(d.get('causeEn'))
        if cn and not row.get('causeOfDeath'):
            row['causeOfDeath'] = cn
            filled['causeOfDeath'] = cn
        if cat and not row.get('causeCategory'):
            row['causeCategory'] = cat
            filled['causeCategory'] = cat
        # 简介 = 身份 + 死因
        if not row.get('summary'):
            parts = [idcn or d.get('identityEn')]
            if cn:
                parts.append('因' + cn + '去世')
            row['summary'] = '，'.join(p for p in parts if p) + '。'
            filled['summary'] = row['summary']
        # 生平
        bio = d.get('bioEn')
        if bio and not row.get('bio'):
            row['bio'] = bio
            filled['bio'] = bio[:60] + '...' if len(bio) > 60 else bio
        # 领域
        fs = fields_map(d.get('identityEn'))
        if fs and not row.get('fields'):
            row['fields'] = fs
            filled['fields'] = fs
        # 维基
        if d.get('wiki') and not row.get('wikipedia'):
            row['wikipedia'] = d['wiki']
            filled['wikipedia'] = d['wiki']
        # 来源：TDA 详情页 URL
        slug = re.sub(r'[^a-z0-9]+', '-', (row.get('nameOrig') or name).lower()).strip('-')
        tda_url = f'https://thedeathsarchive.com/people/{slug}-{YEAR}'
        if not row.get('source') or row.get('source') in ('dbpedia.org', 'thedeathsarchive.com'):
            row['source'] = tda_url
            filled['source'] = tda_url
        if filled:
            changed.append({'name': name, 'id': row['id'], 'filled': filled})

    arr.sort(key=lambda r: (r['date'], r['name']), reverse=True)
    with open(TARGET, 'w', encoding='utf-8') as f:
        f.write(f'window.ARCHIVE_{YEAR} = ' + json.dumps(arr, ensure_ascii=False, separators=(',', ':')) + ';\n')
    report = os.path.join(BASE, 'archive-data', f'enrich-{YEAR}-{MONTH}-report.json')
    json.dump(changed, open(report, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'{YEAR}年{MONTH}: 补入 {len(changed)} 人')
    for c in changed:
        print(f"  {c['name']:22s} {', '.join(c['filled'].keys())}")


if __name__ == '__main__':
    main()
