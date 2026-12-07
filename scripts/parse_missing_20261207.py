#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""解析抓取的详情数据，提取结构化字段：英文名、年龄、国籍、职业、领域、死因、生平段落。

输入：archive-data/dp_missing_details_20261207.json
输出：archive-data/dp_missing_parsed_20261207.json
"""
import json
import re

SRC = '/workspace/memento-web/archive-data/dp_missing_details_20261207.json'
OUT = '/workspace/memento-web/archive-data/dp_missing_parsed_20261207.json'

# 国别映射（英文 -> 中文），长词在前
NAT = [
 ('United States','美国'),('United Kingdom','英国'),('New Zealand','新西兰'),
 ('South Africa','南非'),('South Korea','韩国'),('North Korea','朝鲜'),
 ('Sri Lanka','斯里兰卡'),('Czech Republic','捷克'),('Dominican Republic','多米尼加'),
 ('Republic of Ireland','爱尔兰'),('Kingdom of the Netherlands','荷兰'),
 ('Bosnia and Herzegovina','波黑'),('Trinidad and Tobago','特立尼达和多巴哥'),
 ('United Arab Emirates','阿联酋'),('Papua New Guinea','巴布亚新几内亚'),
 ('Central African Republic','中非'),('Democratic Republic of the Congo','刚果（金）'),
 ('Republic of the Congo','刚果（布）'),('Saudi Arabia','沙特'),('South Sudan','南苏丹'),
 ('Northern Ireland','英国'),('England','英国'),('Scotland','英国'),('Wales','英国'),
 ('America','美国'),('Britain','英国'),('Australia','澳大利亚'),('Austria','奥地利'),
 ('Belgium','比利时'),('Bulgaria','保加利亚'),('Canada','加拿大'),('Chile','智利'),
 ('China','中国'),('Colombia','哥伦比亚'),('Croatia','克罗地亚'),('Cuba','古巴'),
 ('Cyprus','塞浦路斯'),('Denmark','丹麦'),('Egypt','埃及'),('Estonia','爱沙尼亚'),
 ('Ethiopia','埃塞俄比亚'),('Finland','芬兰'),('France','法国'),('Germany','德国'),
 ('Ghana','加纳'),('Greece','希腊'),('Guatemala','危地马拉'),('Hungary','匈牙利'),
 ('Iceland','冰岛'),('India','印度'),('Indonesia','印度尼西亚'),('Iran','伊朗'),
 ('Iraq','伊拉克'),('Ireland','爱尔兰'),('Israel','以色列'),('Italy','意大利'),
 ('Jamaica','牙买加'),('Japan','日本'),('Kazakhstan','哈萨克斯坦'),('Kenya','肯尼亚'),
 ('Latvia','拉脱维亚'),('Lebanon','黎巴嫩'),('Lithuania','立陶宛'),('Luxembourg','卢森堡'),
 ('Malaysia','马来西亚'),('Malta','马耳他'),('Mexico','墨西哥'),('Moldova','摩尔多瓦'),
 ('Morocco','摩洛哥'),('Nepal','尼泊尔'),('Netherlands','荷兰'),('Nigeria','尼日利亚'),
 ('Norway','挪威'),('Pakistan','巴基斯坦'),('Panama','巴拿马'),('Peru','秘鲁'),
 ('Philippines','菲律宾'),('Poland','波兰'),('Portugal','葡萄牙'),('Romania','罗马尼亚'),
 ('Russia','俄罗斯'),('Serbia','塞尔维亚'),('Singapore','新加坡'),('Slovakia','斯洛伐克'),
 ('Slovenia','斯洛文尼亚'),('Somalia','索马里'),('Spain','西班牙'),('Sweden','瑞典'),
 ('Switzerland','瑞士'),('Syria','叙利亚'),('Tanzania','坦桑尼亚'),('Thailand','泰国'),
 ('Tunisia','突尼斯'),('Turkey','土耳其'),('Uganda','乌干达'),('Ukraine','乌克兰'),
 ('Uruguay','乌拉圭'),('Venezuela','委内瑞拉'),('Vietnam','越南'),('Yemen','也门'),
 ('Zimbabwe','津巴布韦'),('Argentina','阿根廷'),('Bangladesh','孟加拉国'),('Brazil','巴西'),
 ('Fiji','斐济'),('Georgia','格鲁吉亚'),('Iceland','冰岛'),('Jordan','约旦'),
 ('Kuwait','科威特'),('Mongolia','蒙古'),('Myanmar','缅甸'),('Qatar','卡塔尔'),
 ('Senegal','塞内加尔'),('Sudan','苏丹'),('Uzbekistan','乌兹别克斯坦'),('Zambia','赞比亚'),
]

# 领域关键词（职业英文 -> 中文领域）
FIELD_WORDS = {
 '文艺':['actor','actress','singer','musician','composer','writer','novelist','poet','painter',
        'artist','sculptor','photographer','filmmaker','director','dancer','designer','illustrator',
        'mangaka','screenwriter','journalist','critic','architect','author','lyricist','guitarist',
        'pianist','violinist','voice actor','cartoonist'],
 '体育':['football','soccer','cricketer','swimmer','boxer','athlete','runner','cyclist','tennis',
        'basketball','baseball','golf','hockey','rugby','wrestler','judoka','skier','skater',
        'sprinter','diver','gymnast','rower','coach','referee'],
 '科技':['scientist','physicist','chemist','biologist','mathematician','engineer','computer',
        'astronomer','geologist','doctor','physician','researcher','professor','biochemist',
        'immunologist','neuroscientist','economist','linguist','archaeologist','philosopher',
        'psychologist','sociologist','historian','botanist','zoologist'],
 '商业':['businessman','businesswoman','entrepreneur','banker','executive','CEO','investor',
        'industrialist','merchant'],
 '政治':['politician','president','minister','ambassador','governor','senator','judge','mayor',
        'diplomat','prime minister','parliament'],
 '其他':[],
}

# 领域中文名映射（用于 identityCN 拼接）
OCC_CN = {
 'politician':'政治人物','association football player':'足球运动员','football player':'足球运动员',
 'footballer':'足球运动员','association football coach':'足球教练','painter':'画家',
 'cricketer':'板球运动员','swimmer':'游泳运动员','boxer':'拳击手','actor':'演员','actress':'演员',
 'television actor':'电视演员','film actor':'电影演员','stage actor':'舞台剧演员','judge':'法官',
 'singer':'歌手','composer':'作曲家','songwriter':'词曲作者','writer':'作家','novelist':'小说家',
 'poet':'诗人','musician':'音乐人','artist':'艺术家','sculptor':'雕塑家','photographer':'摄影师',
 'filmmaker':'电影导演','film director':'电影导演','director':'导演','dancer':'舞蹈家',
 'fashion designer':'时装设计师','designer':'设计师','illustrator':'插画家','mangaka':'漫画家',
 'comics artist':'漫画家','graphic artist':'平面设计师','screenwriter':'编剧','journalist':'记者',
 'critic':'评论家','architect':'建筑师','author':'作家','lyricist':'作词人','guitarist':'吉他手',
 'pianist':'钢琴家','violinist':'小提琴家','voice actor':'配音演员','cartoonist':'漫画家',
 'biologist':'生物学家','physicist':'物理学家','chemist':'化学家','mathematician':'数学家',
 'engineer':'工程师','computer scientist':'计算机科学家','astronomer':'天文学家',
 'geologist':'地质学家','doctor':'医生','physician':'医生','researcher':'研究员',
 'professor':'教授','biochemist':'生物化学家','immunologist':'免疫学家',
 'neuroscientist':'神经科学家','economist':'经济学家','linguist':'语言学家',
 'sinologist':'汉学家','literary scholar':'文学学者','archaeologist':'考古学家',
 'philosopher':'哲学家','psychologist':'心理学家','sociologist':'社会学家',
 'historian':'历史学家','botanist':'植物学家','zoologist':'动物学家',
 'businessman':'商人','businesswoman':'商人','entrepreneur':'企业家','banker':'银行家',
 'executive':'企业高管','investor':'投资人','industrialist':'实业家','merchant':'商人',
 'ambassador':'外交官','governor':'州长','senator':'参议员','mayor':'市长',
 'diplomat':'外交官','prime minister':'首相','minister':'部长','senator':'议员',
 'Catholic priest':'天主教神父','Catholic bishop':'天主教主教','rabbi':'拉比',
 'swimmer':'游泳运动员','runner':'跑步运动员','cyclist':'自行车运动员','tennis player':'网球运动员',
 'basketball player':'篮球运动员','baseball player':'棒球运动员','golfer':'高尔夫球手',
 'hockey player':'冰球运动员','rugby player':'橄榄球运动员','wrestler':'摔跤手',
 'judoka':'柔道运动员','skier':'滑雪运动员','figure skater':'花样滑冰运动员',
 'sprinter':'短跑运动员','diver':'跳水运动员','gymnast':'体操运动员','rower':'赛艇运动员',
 'coach':'教练','referee':'裁判','athlete':'运动员','teacher':'教师','nurse':'护士',
 'lawyer':'律师','jurist':'法学家','forensic pathologist':'法医病理学家',
 'translator':'翻译家','biographer':'传记作家','satirist':'讽刺作家','playwright':'剧作家',
 'rancher':'牧场主','farmer':'农民','socialite':'社会名流','activist':'社会活动家',
 'general':'将军','soldier':'军人','police officer':'警察','firefighter':'消防员',
 'political scientist':'政治学家','conductor':'指挥家','music educator':'音乐教育家',
 'Catholic priest':'天主教神父','Catholic bishop':'天主教主教','priest':'神父',
 'crime boss':'黑帮头目','serial killer':'连环杀手','vagrant':'流浪者','murderer':'杀人犯',
 'rugby union player':'橄榄球运动员','fencer':'击剑运动员','surgeon':'外科医生',
 'oncologist':'肿瘤学家','chef':'厨师','racing automobile driver':'赛车手',
 'equestrian':'马术运动员','businessperson':'商人','president':'总裁',
 'Zen master':'禅师','Catholic theologian':'天主教神学家','environmental journalist':'环境记者',
 'hurler':'爱尔兰式曲棍球运动员','police brutality victim':'警察暴力受害者',
 'entertainment publicist':'娱乐宣传员','sugar factory employee':'糖厂工人',
 'atmospheric chemist':'大气化学家','entertainment':'娱乐业人士',
 'alpine skier':'高山滑雪运动员','baseball player':'棒球运动员','handball player':'手球运动员',
 'american football player':'美式橄榄球运动员','football player':'橄榄球运动员',
 'organ transplant surgeon':'器官移植外科医生','Royal Air Force officer':'皇家空军军官',
 'handball':'手球运动员','biologist':'生物学家','political scientist':'政治学家',
}


# 国籍形容词 -> 中文（正文常用 "a Swiss biologist"）
NAT_ADJ = [
 ('American','美国'),('British','英国'),('English','英国'),('Scottish','英国'),('Welsh','英国'),
 ('Australian','澳大利亚'),('Austrian','奥地利'),('Belgian','比利时'),('Brazilian','巴西'),
 ('Canadian','加拿大'),('Chilean','智利'),('Chinese','中国'),('Colombian','哥伦比亚'),
 ('Croatian','克罗地亚'),('Cuban','古巴'),('Cypriot','塞浦路斯'),('Czech','捷克'),
 ('Danish','丹麦'),('Dutch','荷兰'),('Egyptian','埃及'),('Estonian','爱沙尼亚'),
 ('Ethiopian','埃塞俄比亚'),('Finnish','芬兰'),('French','法国'),('German','德国'),
 ('Ghanaian','加纳'),('Greek','希腊'),('Hungarian','匈牙利'),('Icelandic','冰岛'),
 ('Indian','印度'),('Indonesian','印度尼西亚'),('Irish','爱尔兰'),('Israeli','以色列'),
 ('Italian','意大利'),('Jamaican','牙买加'),('Japanese','日本'),('Kazakh','哈萨克斯坦'),
 ('Kenyan','肯尼亚'),('Latvian','拉脱维亚'),('Lebanese','黎巴嫩'),('Lithuanian','立陶宛'),
 ('Luxembourgish','卢森堡'),('Malaysian','马来西亚'),('Maltese','马耳他'),('Mexican','墨西哥'),
 ('Moldovan','摩尔多瓦'),('Moroccan','摩洛哥'),('Nepalese','尼泊尔'),('New Zealander','新西兰'),
 ('Nigerian','尼日利亚'),('Norwegian','挪威'),('Pakistani','巴基斯坦'),('Peruvian','秘鲁'),
 ('Filipino','菲律宾'),('Polish','波兰'),('Portuguese','葡萄牙'),('Romanian','罗马尼亚'),
 ('Russian','俄罗斯'),('Serbian','塞尔维亚'),('Singaporean','新加坡'),('Slovak','斯洛伐克'),
 ('Slovenian','斯洛文尼亚'),('South African','南非'),('South Korean','韩国'),('Spanish','西班牙'),
 ('Swedish','瑞典'),('Swiss','瑞士'),('Syrian','叙利亚'),('Thai','泰国'),('Tunisian','突尼斯'),
 ('Turkish','土耳其'),('Ugandan','乌干达'),('Ukrainian','乌克兰'),('Uruguayan','乌拉圭'),
 ('Venezuelan','委内瑞拉'),('Vietnamese','越南'),('Zimbabwean','津巴布韦'),('Argentinian','阿根廷'),
 ('Bangladeshi','孟加拉国'),('Bolivian','玻利维亚'),('Bulgarian','保加利亚'),('Fijian','斐济'),
 ('Georgian','格鲁吉亚'),('Iranian','伊朗'),('Iraqi','伊拉克'),('Jordanian','约旦'),
 ('Kuwaiti','科威特'),('Mongolian','蒙古'),('Myanmar','缅甸'),('Native American','美国'),
 ('Cherokee','美国'),('Palestinian','巴勒斯坦'),('Lebanese','黎巴嫩'),('Somali','索马里'),
 ('Sudanese','苏丹'),('Qatari','卡塔尔'),('Emirati','阿联酋'),('Saudi','沙特'),('Yemeni','也门'),
 ('Grenadian','格林纳达'),('Guyanese','圭亚那'),('Honduran','洪都拉斯'),('Ivorian','科特迪瓦'),
 ('Senegalese','塞内加尔'),('Tanzanian','坦桑尼亚'),('Zambian','赞比亚'),('Rwandan','卢旺达'),
 ('Uzbek','乌兹别克斯坦'),('Kyrgyz','吉尔吉斯斯坦'),('Afghan','阿富汗'),('Albanian','阿尔巴尼亚'),
 ('Armenian','亚美尼亚'),('Azerbaijani','阿塞拜疆'),('Belarusian','白俄罗斯'),('Bosnian','波黑'),
 ('Cambodian','柬埔寨'),('Congolese','刚果'),('Ecuadorian','厄瓜多尔'),('Gabonese','加蓬'),
 ('Guatemalan','危地马拉'),('Haitian','海地'),('Jewish','以色列'),('Libyan','利比亚'),
 ('Macedonian','北马其顿'),('Maldivian','马尔代夫'),('Malian','马里'),('Nicaraguan','尼加拉瓜'),
 ('Panamanian','巴拿马'),('Paraguayan','巴拉圭'),('Puerto Rican','美国'),('Salvadoran','萨尔瓦多'),
 ('Sierra Leonean','塞拉利昂'),('Sri Lankan','斯里兰卡'),('Tajik','塔吉克斯坦'),('Togolese','多哥'),
 ('Trinidadian','特立尼达和多巴哥'),('Turkmen','土库曼斯坦'),('Vietnamese','越南'),
]


def detect_country(text):
    t = text or ''
    # 先匹配国名
    for en, cn in NAT:
        if re.search(r'\b' + re.escape(en) + r'\b', t, re.I):
            return cn
    # 再匹配形容词
    for en, cn in NAT_ADJ:
        if re.search(r'\b' + re.escape(en) + r'\b', t, re.I):
            return cn
    return ''


def detect_fields(occ_text, paras_text):
    t = (occ_text + ' ' + paras_text).lower()
    scores = {}
    for field, words in FIELD_WORDS.items():
        if field == '其他':
            continue
        s = sum(1 for w in words if w in t)
        if s:
            scores[field] = s
    if not scores:
        return ['其他']
    best = max(scores, key=scores.get)
    return [best]


def parse_occupations(occ_text):
    """把逗号分隔的职业英文转为中文列表"""
    parts = [p.strip().rstrip('.') for p in re.split(r'[,，]', occ_text or '') if p.strip()]
    out = []
    for p in parts:
        p = p.lower()
        # 精确匹配优先
        if p in OCC_CN:
            out.append(OCC_CN[p]); continue
        # 最长匹配
        hit = ''
        for k in sorted(OCC_CN, key=len, reverse=True):
            if k in p:
                hit = OCC_CN[k]; break
        if hit and hit not in out:
            out.append(hit)
    return out


def parse_age(title, paras):
    for t in [title] + paras[:3]:
        m = re.search(r'age (?:of )?(\d{1,3})', t, re.I)
        if m:
            a = int(m.group(1))
            if 10 <= a <= 120:
                return a
    return None


def clean_paras(paras):
    """过滤掉模板句、搜索提示、来源行"""
    out = []
    skip_prefix = ('Is ', 'Cause of death', 'Source ', 'Searches ', 'Related', 'was a top search',
                   'Top search')
    for p in paras:
        if not p or len(p) < 25:
            continue
        if p.startswith(skip_prefix):
            continue
        if 'was a top search in' in p or 'top search in' in p:
            continue
        out.append(p)
    return out


def main():
    data = json.load(open(SRC, encoding='utf-8'))
    out = []
    for r in data:
        kv = r['kv']
        name_en = r['name_en']
        title = r['title']
        paras = clean_paras(r['paras'])
        occ = kv.get('Occupation') or kv.get('Occupations') or ''
        nat = kv.get('Nationality') or ''
        # 职业回退：从正文 "was a X" / ", a X," 句式提取
        ADJS = ['American','British','English','Scottish','Welsh','Swiss','Australian','Austrian',
                'German','French','Canadian','Indian','Japanese','Italian','Spanish','Irish',
                'Swedish','Norwegian','Dutch','Brazilian','Chinese','Russian','Polish','former',
                'South African','New Zealander','Greek','Danish','Finnish','Belgian','Mexican',
                'Cuban','Chilean','Colombian','Egyptian','Israeli','Lebanese','Turkish','Iranian']
        if not occ:
            for p in paras[:3]:
                # 匹配 "was a/an [adj ...] PROFESSION." 直到句号或逗号
                m = re.search(r'\b(?:was|is)\s+(?:an?\s+)((?:[\w\-]+\s+){0,4}[\w\-]+?)(?=\.|,)', p, re.I)
                if not m:
                    continue
                cand = m.group(1).strip()
                for adj in ADJS:
                    cand = re.sub(r'^' + re.escape(adj) + r'\s+', '', cand, flags=re.I)
                cand = cand.strip()
                if cand and len(cand) < 45:
                    occ = cand
                    break
        # 二次清洗：去掉 "born in/on..." 等误提取
        if occ and re.match(r'^(born|tied|associated|the daughter)', occ, re.I):
            occ = ''
        # 国籍：优先 kv，回退正文首段
        country = detect_country(nat)
        if not country:
            country = detect_country(' '.join(paras[:3]))
        # 死因
        cause = kv.get('Cause of death', '')
        if 'has not been publicly confirmed' in cause or not cause:
            cause_cn = '未公开'
        elif 'surgical' in cause.lower():
            cause_cn = '手术并发症'
        elif 'als' in cause.lower() or 'amyotrophic' in cause.lower():
            cause_cn = '渐冻症（肌萎缩侧索硬化症）'
        elif 'cancer' in cause.lower():
            cause_cn = '癌症'
        elif 'airstrike' in cause.lower():
            cause_cn = '空袭'
        elif 'heart' in cause.lower():
            cause_cn = '心脏疾病'
        else:
            cause_cn = '因病'
        fields = detect_fields(occ, ' '.join(paras[:3]))
        out.append({
            'slug': r['slug'], 'url': r['url'], 'title': title,
            'name_en': name_en, 'date': r['date'],
            'age': parse_age(title, r['paras']),
            'country_cn': country, 'occupations_en': occ,
            'occupations_cn': parse_occupations(occ),
            'fields': fields,
            'cause_cn': cause_cn, 'cause_en': cause,
            'kv': kv, 'paras': paras,
        })
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('解析完成:', len(out))
    from collections import Counter
    print('无国籍:', sum(1 for x in out if not x['country_cn']))
    print('无年龄:', sum(1 for x in out if not x['age']))
    print('领域分布:', Counter(f for x in out for f in x['fields']).most_common())
    print('无职业中文:', sum(1 for x in out if not x['occupations_cn']))


if __name__ == '__main__':
    main()
