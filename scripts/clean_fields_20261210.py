import json, re, collections, shutil
from datetime import datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')
ARCHIVE = BASE / 'archive-data/2026.js'
DEATHS = BASE / 'data/deaths.js'
PREVIEW = BASE / 'data/deaths-preview.js'
REST = BASE / 'data/deaths-rest.js'
INDEX = BASE / 'archive-data/archive-index.js'

COUNTRY_PREFIXES = [
    ('Bermuda-British', '百慕大-英国'), ('Russian-Armenian', '俄罗斯-亚美尼亚'),
    ('Italian-American', '意大利裔美国'), ('Northern Irish', '北爱尔兰'),
    ('New Zeland', '新西兰'), ('New Zealand', '新西兰'),
    ('Central African', '中非'), ('South African', '南非'),
    ('American', '美国'), ('Argentine', '阿根廷'), ('Australian', '澳大利亚'),
    ('Austrian', '奥地利'), ('Azerbaijani', '阿塞拜疆'), ('Azerbaijiani', '阿塞拜疆'),
    ('Bangladeshi', '孟加拉国'), ('Barbadian', '巴巴多斯'), ('Belgian', '比利时'),
    ('Brazilian', '巴西'), ('British', '英国'), ('Canadian', '加拿大'), ('Cuban', '古巴'),
    ('Czech', '捷克'), ('Danish', '丹麦'), ('Dutch', '荷兰'), ('English', '英国'),
    ('Filipino', '菲律宾'), ('Finnish', '芬兰'), ('French', '法国'), ('Georgian', '格鲁吉亚'),
    ('German', '德国'), ('Ghanaian', '加纳'), ('Hungarian', '匈牙利'), ('Icelandic', '冰岛'),
    ('Indian', '印度'), ('Indonesian', '印度尼西亚'), ('Iranian', '伊朗'), ('Irish', '爱尔兰'),
    ('Israeli', '以色列'), ('Italian', '意大利'), ('Japanese', '日本'), ('Kazakh', '哈萨克斯坦'),
    ('Mongolian', '蒙古'), ('Nigerian', '尼日利亚'), ('Norwegian', '挪威'), ('Polish', '波兰'),
    ('Portuguese', '葡萄牙'), ('Romanian', '罗马尼亚'), ('Russian', '俄罗斯'),
    ('Salvadoran', '萨尔瓦多'), ('Saudi', '沙特'), ('Serbian', '塞尔维亚'),
    ('Slovak', '斯洛伐克'), ('Spanish', '西班牙'), ('Swedish', '瑞典'), ('Swiss', '瑞士'),
    ('Thai', '泰国'), ('Turkish', '土耳其'), ('Ukrainian', '乌克兰'), ('Ugandese', '乌干达'),
    ('Yemeni', '也门'), ('Soviet', '苏联'),
]

SPECIAL = {
    'Irish hurler': ('爱尔兰式曲棍球运动员', '体育'),
    'Australian miner': ('澳大利亚矿工', '其他'),
    'Bermuda-British ornithologist and naturalist': ('百慕大-英国鸟类学家和博物学家', '科技'),
    'Announcer': ('播音员', '传媒'),
    'Farm leader': ('农场领袖', '社科'),
    'Canadian chuckwagon racer and stuntman': ('加拿大马车竞赛骑手和特技演员', '体育'),
    'German noblewoman': ('德国贵族女性', '社科'),
    'American wrongfully convicted prisoner': ('美国被错误定罪者', '社科'),
    'American union leader': ('美国工会领袖', '社科'),
    'American labor leader': ('美国劳工领袖', '社科'),
    'Bookseller': ('书商', '商业'),
    'Herder': ('牧民', '其他'),
    'Office clerk': ('办公室职员', '其他'),
    'English secretary': ('英国秘书', '其他'),
    'Publican': ('酒馆老板', '商业'),
    'Drug lord': ('毒枭', '其他'),
    'Arms dealer': ('军火商', '商业'),
    'Automobile salesman': ('汽车销售员', '商业'),
    'Ugandese traditional ruler, Omukama of Tooro': ('乌干达托罗王国奥穆卡马', '社科'),
    'Japanese Japanese-bred Thoroughbred racehorse': ('日本纯种赛马', '体育'),
    'Georgian Orthodox hierarch, Metropolitan of Western Europe': ('格鲁吉亚东正教都主教', '宗教'),
    'being one of the first and only Kazakh Anthropologists': ('哈萨克斯坦人类学家', '学术'),
    'Danish lama known for providing Mahamudra teachings in the Karma Kagyu school of Tibetan Buddhism': ('藏传佛教噶举派喇嘛', '宗教'),
    'American Texas Ranger and three-term sheriff of Wise County, Texas': ('美国得州骑警和三届怀斯县警长', '军政'),
    'American sound mixer who won three Academy Awards for Best Sound': ('美国音响师', '影视'),
    'American trumpeter best known for his work with the Phenix Horns and his long association with Phil Collins': ('美国小号手', '文艺'),
    'American leader in the trans-racial adoption movement in the United States': ('美国跨种族收养运动领袖', '社科'),
    'American financial analyst and co-founder of Federal Financial Analytics': ('美国金融分析师', '商业'),
    'American naval officer, master chief petty officer of the Navy': ('美国海军军官、海军总军士长', '军政'),
    'American surfer, complications from a heart attack': ('美国冲浪运动员', '体育'),
    'American vintner and wine company': ('美国酿酒师和葡萄酒公司经营者', '商业'),
    'American wheelchair racer': ('美国轮椅竞速运动员', '体育'),
    'Baroness Ramsay of Cartvale, Scottish Labour Party member of the House of Lords': ('英国工党上议院议员', '军政'),
    'George Marciniw, news aircraft pilot KNBC': ('新闻飞机飞行员', '传媒'),
    'German radio personality (Radio Salzburg': ('德国电台主持人', '传媒'),
    'Iranian protester, was shot and': ('伊朗抗议者', '军政'),
    'Italian gangster better known as Nitto': ('意大利黑帮成员', '其他'),
    'Italian multinational manufacturer of branded chocolate and confectionery products': ('意大利巧克力与糖果制造商', '商业'),
    'Mexican drug lord known as El Mencho and head of the Jalisco New Generation Cartel': ('墨西哥毒枭、哈利斯科新一代集团头目', '军政'),
    'Mexican cartel member associated with the Jalisco New Generation Cartel': ('墨西哥贩毒集团成员', '军政'),
    'Nigerian Islamic cleric known as Rigi-Rigi': ('尼日利亚伊斯兰教神职人员', '宗教'),
    'Nigerian traditional ruler, emir of Gumel': ('尼日利亚传统统治者、古梅尔埃米尔', '社科'),
    'South African test pilot and one of the pilots of SpaceShipOne': ('南非试飞员', '科技'),
    'South African traditional ruler and the traditional leader of the Valoyi area in Limpopo': ('南非传统统治者', '社科'),
    'Spanish bullfighter, traffic collision': ('西班牙斗牛士', '体育'),
    'Norwegian hurdler, traffic collision': ('挪威跨栏运动员', '体育'),
    'American Navy captain, heart failure': ('美国海军上校', '军政'),
    'Spanish drag queen and performer known professionally as David Parra': ('西班牙变装皇后和表演者', '文艺'),
    'Ukrainian rescuer and was named a Hero of Ukraine in 2025': ('乌克兰救援人员、乌克兰英雄', '社科'),
    'Yemeni Islamic militant, spokesman of the Islamic State': ('也门伊斯兰武装分子、伊斯兰国发言人', '军政'),
    'founding head of the Goto-gumi': ('后藤组创始头目', '其他'),
}

PATTERNS = [
    (r'orthodox hierarch|metropolitan of western europe', '东正教都主教', '宗教'),
    (r'twelver shia marja|ayatollah', '什叶派大阿亚图拉', '宗教'),
    (r'islamic (?:preacher|cleric|militant|religious)', '伊斯兰教神职人员', '宗教'),
    (r'lutheran preacher', '路德宗牧师', '宗教'),
    (r'jain nun', '耆那教修女', '宗教'),
    (r'orthodox cleric', '东正教神职人员', '宗教'),
    (r'hegumenia', '修道院院长', '宗教'),
    (r'muezzin', '宣礼员', '宗教'),
    (r'papal assistant', '教宗助理', '宗教'),
    (r'religious storyteller|sadhvi', '宗教故事讲述者和女修行者', '宗教'),
    (r'\bfriar\b', '修士', '宗教'),
    (r'\bbishop\b', '主教', '宗教'),
    (r'\barchdeacon\b', '副主教', '宗教'),
    (r'\blama\b', '喇嘛', '宗教'),
    (r'\btelevangelist\b', '电视布道者', '宗教'),
    (r'\bshaker\b', '震颤派信徒', '宗教'),
    (r'thoroughbred racehorse|racehorse trainer|horse trainer', '赛马驯马师', '体育'),
    (r'\bhurler\b', '爱尔兰式曲棍球运动员', '体育'),
    (r'\bcurler\b', '冰壶运动员', '体育'),
    (r'chuckwagon racer', '马车竞赛骑手', '体育'),
    (r'ten-pin bowler', '十瓶保龄球运动员', '体育'),
    (r'\bbowler\b', '保龄球运动员', '体育'),
    (r'motorcycle road racer', '摩托车公路赛车手', '体育'),
    (r'motorcycle speedway rider', '摩托车赛道赛车手', '体育'),
    (r'\bmotorcycle racer\b', '摩托车赛车手', '体育'),
    (r'road bicycle racer', '公路自行车运动员', '体育'),
    (r'\bspeedway rider\b', '摩托车赛道赛车手', '体育'),
    (r'\bkart racer\b', '卡丁车赛车手', '体育'),
    (r'mountain biker', '山地自行车运动员', '体育'),
    (r'triple jumper', '三级跳远运动员', '体育'),
    (r'long jumper', '跳远运动员', '体育'),
    (r'high jumper', '跳高运动员', '体育'),
    (r'ski jumper', '跳台滑雪运动员', '体育'),
    (r'\bhurdler\b', '跨栏运动员', '体育'),
    (r'\bgymnast\b', '体操运动员', '体育'),
    (r'javelin thrower', '标枪运动员', '体育'),
    (r'clay shooter', '飞碟射击运动员', '体育'),
    (r'\bbiathlete\b', '冬季两项运动员', '体育'),
    (r'\bhandballer\b', '手球运动员', '体育'),
    (r'\bsnowboarder\b', '单板滑雪运动员', '体育'),
    (r'\bsurfer\b', '冲浪运动员', '体育'),
    (r'\bfreediver\b', '自由潜水员', '体育'),
    (r'\bwindsurfer\b', '帆板运动员', '体育'),
    (r'\bultrarunner\b', '超长跑运动员', '体育'),
    (r'wheelchair racer', '轮椅竞速运动员', '体育'),
    (r'rodeo (?:bullfighter|cowboy)', '牛仔竞技选手', '体育'),
    (r'\btorero\b|\bbullfighter\b', '斗牛士', '体育'),
    (r'\bstrongman\b', '大力士', '体育'),
    (r'\bbodybuilder\b', '健美运动员', '体育'),
    (r'\bchess (?:master|grandmaster)\b', '国际象棋大师', '体育'),
    (r'\bcricket umpire\b', '板球裁判', '体育'),
    (r'\bfootball manager\b', '足球教练', '体育'),
    (r'\bballerina\b', '芭蕾舞演员', '文艺'),
    (r'\bharpsicordist\b|\bharpsichordist\b', '羽管键琴演奏家', '文艺'),
    (r'\bharpsichord maker\b', '羽管键琴制作师', '文艺'),
    (r'\borgan builder\b', '管风琴制作师', '文艺'),
    (r'\bluthier\b', '弦乐器制作师', '文艺'),
    (r'jazz (?:drummer|trombonist|multi-instrumentalist)', '爵士乐手', '文艺'),
    (r'\btrumpeter\b', '小号手', '文艺'),
    (r'\btrombonist\b', '长号手', '文艺'),
    (r'\bsaxophonist\b', '萨克斯演奏家', '文艺'),
    (r'\bpercussionist\b', '打击乐手', '文艺'),
    (r'storyteller', '故事讲述者', '文艺'),
    (r'fashion designer', '时装设计师', '文艺'),
    (r'\bstylist\b|hair colorist', '造型师', '文艺'),
    (r'\bmilliner\b', '女帽设计师', '文艺'),
    (r'\bcrossword compiler\b', '填字游戏设计者', '文艺'),
    (r'crown jeweller', '王室珠宝匠', '文艺'),
    (r'\bmask maker\b', '面具制作师', '文艺'),
    (r'origami|paperfolder', '折纸艺术家和理论家', '文艺'),
    (r'\btheater\b|\btheatre\b', '戏剧人士', '文艺'),
    (r'drag queen|performer', '表演者', '文艺'),
    (r'\bphotographer\b|\bphototgrapher\b', '摄影师', '文艺'),
    (r'\bsocial media\b|\binfluencer\b|\byoutuber\b|\bstreamer\b', '社交媒体名人', '传媒'),
    (r'\bblogger\b', '博主', '传媒'),
    (r'\bannouncer\b', '播音员', '传媒'),
    (r'radio personality|talk radio', '电台主持人', '传媒'),
    (r'magazine editor', '杂志编辑', '传媒'),
    (r'environmental journalism', '环境记者', '传媒'),
    (r'documentarian', '纪录片制作人', '影视'),
    (r'first assistant director', '第一副导演', '影视'),
    (r'property master|set dresser', '影视道具师和布景师', '影视'),
    (r'sound mixer', '音响师', '影视'),
    (r'television executive|television personality|sportscaster', '电视媒体人', '传媒'),
    (r'news aircraft pilot', '新闻飞机飞行员', '传媒'),
    (r'anthropologist', '人类学家', '学术'),
    (r'ethnomusicologist', '民族音乐学家', '学术'),
    (r'biophysicist|aerodynamicist|information theorist|control theorist|bioinformatician', '科学家', '科技'),
    (r'\bbacteriologist\b|\bentomologist\b|\bvolcanologist\b', '科学家', '科技'),
    (r'ornithologist|naturalist', '鸟类学家和博物学家', '科技'),
    (r'microcomputer manufacturer', '微型计算机制造商', '科技'),
    (r'video game programmer', '电子游戏程序员', '科技'),
    (r'educational|educationist|pedagogue', '教育家', '学术'),
    (r'academic administrator', '大学行政管理者', '学术'),
    (r'\bsinologist\b', '汉学家', '学术'),
    (r'organizational theorist', '组织理论学家', '学术'),
    (r'\bdemographer\b', '人口学家', '社科'),
    (r'\bfolklorist\b', '民俗学家', '学术'),
    (r'\bpsychoanalyst\b|herbalist', '医学专家', '医药'),
    (r'\bhematologist\b|\brheumatologist\b|\banaesthetist\b', '医学专家', '医药'),
    (r'air force colonel', '空军上校', '军政'),
    (r'navy captain', '海军上校', '军政'),
    (r'naval officer|navy officer|marine officer|\bmarine\b', '海军军官', '军政'),
    (r'army colonel|\bcolonel\b', '陆军上校', '军政'),
    (r'chief of air force staff', '空军参谋长', '军政'),
    (r'army officer|\bsoldier\b|\bgeneral\b', '军人', '军政'),
    (r'intelligence officer', '情报官员', '军政'),
    (r'police officer|\bsheriff\b', '警察', '军政'),
    (r'texas ranger', '得州骑警', '军政'),
    (r'\bdiplomat\b', '外交官', '军政'),
    (r'congressional staff', '国会工作人员', '军政'),
    (r'foreign policy advisor', '外交政策顾问', '军政'),
    (r'world war ii|wwii|world war 2|\bveteran\b', '二战老兵', '军政'),
    (r'\bflying ace\b|test pilot|aviation navigator|pilot', '飞行员', '军政'),
    (r'\bmilitant\b|\bwarlord\b|\brepublican\b|\bresistance\b', '武装或政治运动人士', '军政'),
    (r'\bdrug lord\b|\bmobster\b|\bgangster\b|\bcriminal\b|\bwar criminal\b|cartel member', '犯罪集团相关人物', '其他'),
    (r'restauranteur|restaurateur|publican|nightclub owner|\bchef\b|\bcook\b', '餐饮业者', '商业'),
    (r'chocolate and confectionery|manufacturer|shipbuilder|salesman|carriage maker|brewers?|vintner', '企业经营者', '商业'),
    (r'bank teller|financial analyst|convenience store operator', '金融或商业从业者', '商业'),
    (r'racing team owner|arms dealer', '企业经营者', '商业'),
    (r'\bminer\b', '矿工', '其他'),
    (r'bookseller|herder|deckhand|foreman|office clerk|secretary|milliner|hair colorist', '从业者', '其他'),
    (r'wrongfully convicted|protester|adoption movement|non-profit founder|labor (?:union )?leader|union leader|traditional ruler|aristocrat|noblewoman|hereditary peer|mountain rescuer|rescuer|humanitarian|aboriginal elder', '社会人物', '社科'),
    (r'\bcentenarian\b|\bsupercentenarian\b|oldest .* person|age unknown', '长寿老人', '其他'),
]

GENERIC = {'public figure', 'american public figure', 'british public figure',
           'italian public figure', 'french public figure', 'german public figure',
           'swedish public figure', 'australian public figure', 'indian public figure',
           'irish public figure'}


def load_archive():
    s = ARCHIVE.read_text(encoding='utf-8')
    return json.loads(re.search(r'window\.ARCHIVE_2026\s*=\s*(\[.*\])\s*;?\s*$', s, re.S).group(1))


def bio_identity(r):
    bio = (r.get('bio') or '')
    m = re.match(r'^[^（]*（[^）]+），\s*([^，]+)，\s*于\s*20\d\d', bio)
    if not m:
        return None
    ident = m.group(1).strip()
    if '公众人物' in ident or not (1 < len(ident) <= 30):
        return None
    ident = ident.replace(' 逝世', '逝世')
    field = infer_field(ident)
    return ident, field


def infer_field(ident):
    rules = [
        (r'宗教|主教|神父|修女|修士|牧师|喇嘛|阿亚图拉|宣礼|布道', '宗教'),
        (r'运动员|赛车|赛马|教练|斗牛|拳|棋|游泳|滑雪|体操|足球|篮球|棒球|保龄|冰壶', '体育'),
        (r'记者|编辑|主持|主播|网红|博主|传媒|电视|电台', '传媒'),
        (r'影视|电影', '影视'),
        (r'导演|演员|歌手|音乐|作曲|演奏|鼓手|爵士|作家|艺术家|设计|摄影|戏剧|表演', '文艺'),
        (r'政治|军|警|外交|情报|总统|议员|法官|律师|军阀', '军政'),
        (r'科学|物理|化学|生物|数学|工程|技术|天文|地理|气象|计算机', '科技'),
        (r'医生|医学|医院|药物|心理', '医药'),
        (r'大学|教育|教授|学者|学家|研究', '学术'),
        (r'商人|企业|老板|经营者|金融|银行', '商业'),
        (r'社会|慈善|运动人士|传统统治|贵族', '社科'),
    ]
    for pat, field in rules:
        if re.search(pat, ident):
            return field
    return None


def strip_country(text):
    low = text.lower()
    for en, cn in COUNTRY_PREFIXES:
        if low.startswith(en.lower() + ' '):
            return cn, text[len(en):].strip()
    return '', text


def resolve_identity(r):
    icn = (r.get('identityCN') or '').strip()
    if '公众人物' not in icn:
        return None
    bi = bio_identity(r)
    if bi:
        return bi[0], bi[1], 'bio'

    ien = (r.get('identityEn') or '').strip()
    if not ien or ien.lower() in GENERIC:
        return None
    if ien in SPECIAL:
        return SPECIAL[ien][0], SPECIAL[ien][1], 'special'

    prefix_country, rest = strip_country(ien)
    country = prefix_country or (re.sub(r'公众人物$', '', icn).strip() if icn != '公众人物' else '')
    if not rest:
        return None
    variants = [rest]
    if ',' in rest:
        variants.append(rest.split(',', 1)[0].strip())
    if ';' in rest:
        variants.append(rest.split(';', 1)[0].strip())
    for v in variants:
        for pat, zh, field in PATTERNS:
            if re.search(pat, v, re.I):
                ident = (country + zh) if country else zh
                return ident, field, 'identityEn'
    return None


def load_deaths():
    s = DEATHS.read_text(encoding='utf-8')
    return json.loads(re.search(r'window\.DEATHS_DATA\s*=\s*(\{.*\})\s*;?\s*$', s, re.S).group(1))


def compact_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':'))


def clean_date_spaces(value):
    if not isinstance(value, str):
        return value
    return re.sub(r'(日)\s+逝世', r'\1逝世', value)


def merge_fields(old_fields, new_field):
    old = list(old_fields or [])
    if not new_field:
        return old
    if not old or old == ['其他']:
        return [new_field]
    if len(old) == 1 and old[0] != '其他' and old[0] != new_field:
        return [new_field]
    out = []
    for f in old:
        if f == '其他':
            if new_field not in out:
                out.append(new_field)
        elif f not in out:
            out.append(f)
    return out


def backup_files(paths):
    stamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    for path in paths:
        target = Path(str(path) + '.before-field-clean-' + stamp)
        shutil.copy2(path, target)
        print('备份:', target)


def main():
    arr = load_archive()
    pub = [r for r in arr if '公众人物' in (r.get('identity') or '') or '公众人物' in (r.get('identityCN') or '')]
    resolved = []
    unresolved = []
    for r in pub:
        res = resolve_identity(r)
        if res:
            resolved.append((r, res))
        else:
            unresolved.append(r)
    fix_by_id = {r['id']: (ident, field, src) for r, (ident, field, src) in resolved}
    print('公众人物记录:', len(pub), '高置信校订:', len(resolved), '保留待核:', len(unresolved))
    print('校订来源:', dict(collections.Counter(x[1][2] for x in resolved)))
    print('建议领域:', dict(collections.Counter(x[1][1] for x in resolved)))

    backup_files([ARCHIVE, DEATHS, PREVIEW, REST, INDEX])

    field_before = collections.Counter()
    for r in arr:
        for f in r.get('fields') or []:
            field_before[f] += 1

    identity_changed = 0
    field_changed = 0
    archive_space_count = 0
    for r in arr:
        fix = fix_by_id.get(r['id'])
        if fix:
            ident, new_field, _src = fix
            old_fields = list(r.get('fields') or [])
            if r.get('identityCN') != ident or r.get('identity') != ident:
                identity_changed += 1
            new_fields = merge_fields(old_fields, new_field)
            if new_fields != old_fields:
                field_changed += 1
            r['identityCN'] = ident
            r['identity'] = ident
            r['fields'] = new_fields
        for key in ('summaryCN', 'bio'):
            old = r.get(key)
            new = clean_date_spaces(old)
            if new != old:
                archive_space_count += 1
            r[key] = new

    deaths = load_deaths()
    cols = deaths['cols']
    idx_id = cols.index('id')
    idx_identity = cols.index('identity')
    idx_fields = cols.index('fields')
    idx_summary = cols.index('summary')
    idx_bio = cols.index('bio')
    identity_row_changed = 0
    field_row_changed = 0
    deaths_space_count = 0
    for row in deaths['rows']:
        fix = fix_by_id.get(row[idx_id])
        if fix:
            _ident, new_field, _src = fix
            if row[idx_identity] != _ident:
                identity_row_changed += 1
            old_fields = list(row[idx_fields] or [])
            new_fields = merge_fields(old_fields, new_field)
            if new_fields != old_fields:
                field_row_changed += 1
            row[idx_identity] = _ident
            row[idx_fields] = new_fields
        for idx in (idx_summary, idx_bio):
            old = row[idx]
            new = clean_date_spaces(old)
            if new != old:
                deaths_space_count += 1
            row[idx] = new

    assert len(arr) == 10009, len(arr)
    assert len(deaths['rows']) == 10009, len(deaths['rows'])
    assert all(len(row) == len(cols) for row in deaths['rows'])
    assert identity_changed == identity_row_changed == len(resolved)
    assert field_changed == field_row_changed

    index_text = INDEX.read_text(encoding='utf-8')
    index_obj = json.loads(re.search(r'window\.ARCHIVE_INDEX\s*=\s*(\{.*\})\s*;?\s*$', index_text, re.S).group(1))
    field_after = collections.Counter()
    for r in arr:
        for f in r.get('fields') or []:
            field_after[f] += 1
    for year in index_obj['years']:
        if year.get('year') == '2026':
            year['fields'] = dict(field_after)
            year['count'] = len(arr)
    index_obj['total'] = sum(year.get('count', 0) for year in index_obj['years'])

    ARCHIVE.write_text('// 2026 年逝世人物（按日期降序；公众人物身份与领域字段清理）\n' + 'window.ARCHIVE_2026 = ' + compact_json(arr) + ';\n', encoding='utf-8')
    DEATHS.write_text('window.DEATHS_DATA = ' + compact_json(deaths) + ';\n', encoding='utf-8')
    PREVIEW.write_text('window.DEATHS_PREVIEW = ' + compact_json({
        'cols': cols,
        'rows': deaths['rows'][:50],
        'meta': {'total': len(deaths['rows']), 'count': 50},
    }) + ';\n', encoding='utf-8')
    REST.write_text('window.DEATHS_REST = ' + compact_json({
        'cols': cols,
        'rows': deaths['rows'][50:],
    }) + ';\n', encoding='utf-8')
    INDEX.write_text('window.ARCHIVE_INDEX = ' + compact_json(index_obj) + ';\n', encoding='utf-8')

    print('身份字段校订:', identity_changed, '领域字段调整:', field_changed)
    print('日期空格清理 archive/deaths:', archive_space_count, deaths_space_count)
    print('2026 fields 前:', dict(field_before))
    print('2026 fields 后:', dict(field_after))
    print('index total:', index_obj['total'])


if __name__ == '__main__':
    main()
