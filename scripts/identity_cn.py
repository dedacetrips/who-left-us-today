# -*- coding: utf-8 -*-
"""
生成 identityCN（中文身份描述）的词典与翻译器。
策略：
1. 国别形容词 -> 中文国名（Ugandan -> 乌干达）
2. 职业/身份短语 -> 中文（复用 translate_identity.PHRASES + 补充）
3. 清洗长句：去掉 "died on ..."、age 句、括号作品名、尾部句点
4. 若中文简介本身就是短身份（<=14字），直接复用为 identityCN
5. 无法翻译干净时，降级用「国别 + 领域标签」拼装，保证无英文残留
"""
import sys, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE, 'scripts'))
import translate_identity as ti

# ── 国别形容词 -> 中文（小写键） ──
NATION = {
 'ugandan':'乌干达','chilean':'智利','brazilian':'巴西','nigerian':'尼日利亚',
 'american':'美国','british':'英国','english':'英国','scottish':'英国','welsh':'英国','irish':'爱尔兰',
 'russian':'俄罗斯','soviet':'苏联','indian':'印度','japanese':'日本','german':'德国',
 'french':'法国','canadian':'加拿大','australian':'澳大利亚','new zealand':'新西兰','zealand':'新西兰',
 'puerto rican':'波多黎各','puerto rico':'波多黎各','ghanaian':'加纳','kenyan':'肯尼亚',
 'chinese':'中国','taiwanese':'中国台湾','hong kong':'中国香港','macanese':'中国澳门',
 'korean':'韩国','south korean':'韩国','north korean':'朝鲜','singaporean':'新加坡',
 'indonesian':'印度尼西亚','malaysian':'马来西亚','filipino':'菲律宾','thai':'泰国',
 'vietnamese':'越南','pakistani':'巴基斯坦','bangladeshi':'孟加拉国','sri lankan':'斯里兰卡',
 'afghan':'阿富汗','iranian':'伊朗','iraqi':'伊拉克','israeli':'以色列','palestinian':'巴勒斯坦',
 'turkish':'土耳其','syrian':'叙利亚','lebanese':'黎巴嫩','jordanian':'约旦','egyptian':'埃及',
 'moroccan':'摩洛哥','algerian':'阿尔及利亚','tunisian':'突尼斯','libyan':'利比亚',
 'south african':'南非','zimbabwean':'津巴布韦','zambian':'赞比亚','tanzanian':'坦桑尼亚',
 'ethiopian':'埃塞俄比亚','somali':'索马里','sudanese':'苏丹','cameroonian':'喀麦隆',
 'italian':'意大利','spanish':'西班牙','portuguese':'葡萄牙','greek':'希腊','dutch':'荷兰',
 'belgian':'比利时','swiss':'瑞士','austrian':'奥地利','swedish':'瑞典','norwegian':'挪威',
 'danish':'丹麦','finnish':'芬兰','icelandic':'冰岛','polish':'波兰','czech':'捷克',
 'slovak':'斯洛伐克','hungarian':'匈牙利','romanian':'罗马尼亚','bulgarian':'保加利亚',
 'serbian':'塞尔维亚','croatian':'克罗地亚','slovenian':'斯洛文尼亚','bosnian':'波黑',
 'macedonian':'北马其顿','albanian':'阿尔巴尼亚','montenegrin':'黑山','ukrainian':'乌克兰',
 'belarusian':'白俄罗斯','lithuanian':'立陶宛','latvian':'拉脱维亚','estonian':'爱沙尼亚',
 'georgian':'格鲁吉亚','armenian':'亚美尼亚','azerbaijani':'阿塞拜疆','kazakh':'哈萨克斯坦',
 'uzbek':'乌兹别克斯坦','tajik':'塔吉克斯坦','kyrgyz':'吉尔吉斯斯坦','turkmen':'土库曼斯坦',
 'mexican':'墨西哥','cuban':'古巴','haitian':'海地','dominican':'多米尼加','jamaican':'牙买加',
 'guatemalan':'危地马拉','honduran':'洪都拉斯','salvadoran':'萨尔瓦多','nicaraguan':'尼加拉瓜',
 'costa rican':'哥斯达黎加','panamanian':'巴拿马','colombian':'哥伦比亚','venezuelan':'委内瑞拉',
 'ecuadorian':'厄瓜多尔','peruvian':'秘鲁','bolivian':'玻利维亚','paraguayan':'巴拉圭',
 'uruguayan':'乌拉圭','argentine':'阿根廷','argentinian':'阿根廷','brazilian':'巴西',
 'new caledonian':'新喀里多尼亚','fijian':'斐济','samoan':'萨摩亚','tongan':'汤加',
 'papua new guinean':'巴布亚新几内亚','east timorese':'东帝汶','timorese':'东帝汶',
 'nepalese':'尼泊尔','bhutanese':'不丹','myanmar':'缅甸','burmese':'缅甸','laotian':'老挝',
 'cambodian':'柬埔寨','mongolian':'蒙古','kazakhstani':'哈萨克斯坦','emirati':'阿联酋',
 'qatari':'卡塔尔','kuwaiti':'科威特','saudi':'沙特阿拉伯','saudi arabian':'沙特阿拉伯',
 'omani':'阿曼','yemeni':'也门','bahraini':'巴林','cypriot':'塞浦路斯','maltese':'马耳他',
 'luxembourgish':'卢森堡','monacan':'摩纳哥','andorran':'安道尔','liechtenstein':'列支敦士登',
 'barbadian':'巴巴多斯','trinidadian':'特立尼达和多巴哥','guyanese':'圭亚那','surinamese':'苏里南',
 'belizean':'伯利兹','antiguan':'安提瓜和巴布达','grenadian':'格林纳达','saint lucian':'圣卢西亚',
 'vanuatuan':'瓦努阿图','solomon islander':'所罗门群岛','kiribati':'基里巴斯','tuvaluan':'图瓦卢',
 'nauran':'瑙鲁','palauan':'帕劳','marshallese':'马绍尔群岛','micronesian':'密克罗尼西亚',
 'mauritian':'毛里求斯','seychellois':'塞舌尔','maldivian':'马尔代夫','comorian':'科摩罗',
 'capeverdean':'佛得角','cape verdean':'佛得角','sao tome':'圣多美和普林西比','guinean':'几内亚',
 'senegalese':'塞内加尔','gambian':'冈比亚','sierra leonean':'塞拉利昂','liberian':'利比里亚',
 'ivorian':'科特迪瓦','burkinabe':'布基纳法索','malian':'马里','nigerien':'尼日尔',
 'chadian':'乍得','central african':'中非','gabonese':'加蓬','congolese':'刚果',
 'rwandan':'卢旺达','burundian':'布隆迪','djiboutian':'吉布提','eritrean':'厄立特里亚',
 'malagasy':'马达加斯加','mozambican':'莫桑比克','angolan':'安哥拉','namibian':'纳米比亚',
 'botswanan':'博茨瓦纳','lesotho':'莱索托','eswatini':'斯威士兰','swazi':'斯威士兰',
 'mauritanian':'毛里塔尼亚','western saharan':'西撒哈拉','sahrawi':'西撒哈拉','kosovan':'科索沃',
 ' bermudan':'百慕大','gibraltarian':'直布罗陀','faroese':'法罗群岛','greenlandic':'格陵兰',
 'algerian':'阿尔及利亚','curacao':'库拉索','aruban':'阿鲁巴','puerto rican':'波多黎各',
 'american virgin islander':'美属维尔京群岛','british virgin islander':'英属维尔京群岛',
 'caymanian':'开曼群岛','bahamian':'巴哈马','barbadian':'巴巴多斯','haitian':'海地',
}

# ── 补充职业/身份短语（英文小写 -> 中文），长词优先由匹配逻辑保证 ──
EXTRA = {
 'politician and academic administrator':'政治人物、学者和教育管理者',
 'academic administrator':'教育管理者','academic':'学者','scholar':'学者',
 'politician':'政治人物','statesman':'政治家','diplomat':'外交官',
 'deputy prime minister':'副总理','prime minister':'总理','minister':'部长',
 'chancellor':'大学校长','university chancellor':'大学校长','president':'总统',
 'senator':'参议员','governor':'州长','mayor':'市长','member of parliament':'国会议员',
 'former mp':'前国会议员','mp':'国会议员','mla':'省议员',
 'actor':'演员','actress':'女演员','film director':'电影导演','director':'导演',
 'screenwriter':'编剧','writer':'作家','novelist':'小说家','poet':'诗人',
 'journalist':'记者','editor':'编辑','publisher':'出版人','editors':'编辑',
 'musician':'音乐人','composer':'作曲家','singer':'歌手','songwriter':'词曲作者',
 'guitarist':'吉他手','pianist':'钢琴家','violinist':'小提琴家','flautist':'长笛手',
 'drummer':'鼓手','bassist':'贝斯手','conductor':'指挥家','opera singer':'歌剧演员',
 'visual artist':'视觉艺术家','engraver':'版画家','painter':'画家','sculptor':'雕塑家',
 'photographer':'摄影师','cartoonist':'漫画家','political cartoonist':'政治漫画家',
 'architect':'建筑师','engineer':'工程师','mechanical engineer':'机械工程师',
 'industrialist':'实业家','businessman':'商人','businesswoman':'女商人','entrepreneur':'企业家',
 'business executive':'企业高管','executive':'高管','economist':'经济学家','banker':'银行家',
 'lawyer':'律师','jurist':'法学家','judge':'法官','jurist and writer':'法学家、作家',
 'physician':'医生','doctor':'医生','surgeon':'外科医生','dentist':'牙医',
 'psychiatrist':'精神科医生','psychologist':'心理学家','nurse':'护士','pharmacist':'药剂师',
 'professor':'教授','teacher':'教师','educator':'教育家','researcher':'研究员',
 'scientist':'科学家','physicist':'物理学家','chemist':'化学家','biologist':'生物学家',
 'mathematician':'数学家','geologist':'地质学家','astronomer':'天文学家',
 'footballer':'足球运动员','soccer player':'足球运动员','basketball player':'篮球运动员',
 'baseball player':'棒球运动员','tennis player':'网球运动员','ice hockey player':'冰球运动员',
 'field hockey player':'曲棍球运动员','cricketer':'板球运动员','rugby player':'橄榄球运动员',
 'swimmer':'游泳运动员','athlete':'运动员','runner':'田径运动员','cyclist':'自行车运动员',
 'boxer':'拳击手','wrestler':'摔跤手','judo instructor':'柔道教练','judoka':'柔道运动员',
 'golfer':'高尔夫球手','skiier':'滑雪运动员','skier':'滑雪运动员','sailor':'帆船运动员',
 'goalkeeper':'守门员','coach':'教练','referee':'裁判','sportsman':'运动员',
 'activist':'社会活动家','linguist':'语言学家','theologian':'神学家','philosopher':'哲学家',
 'historian':'历史学家','archaeologist':'考古学家','sociologist':'社会学家',
 'anthropologist':'人类学家','geographer':'地理学家','clergyman':'神职人员',
 'prelate':'主教','bishop':'主教','archbishop':'大主教','cardinal':'枢机主教',
 'monk':'僧人','priest':'神父','pastor':'牧师','rabbi':'拉比','imam':'伊玛目',
 'farmer':'农民','jockey':'骑师','baron':'男爵','knight':'爵士',
 'public figure':'公众人物','civil servant':'公务员','trade unionist':'工会活动家',
 'lawyer and jurist':'律师、法学家','physician and politician':'医生、政治人物',
 'economist and politician':'经济学家、政治人物','teacher':'教师','accountant':'会计师',
 'veterinarian':'兽医','archivist':'档案学家','librarian':'图书馆员',
 'film producer':'电影制片人','producer':'制片人','screen actor':'电影演员',
 'voice actor':'配音演员','model':'模特','dancer':'舞蹈家','choreographer':'编舞',
 'art historian':'艺术史学家','art critic':'艺术评论家','critic':'评论家',
 'columnist':'专栏作家','broadcaster':'广播主持人','radio host':'广播主持人',
 'talk show host':'脱口秀主持人','news anchor':'新闻主播',
 ' eye surgeon':'眼科医生','ophthalmologist':'眼科医生','neurosurgeon':'神经外科医生',
 'cardiologist':'心脏病学家','oncologist':'肿瘤学家','pediatrician':'儿科医生',
 'gynecologist':'妇科医生','anesthesiologist':'麻醉师','pathologist':'病理学家',
 'epidemiologist':'流行病学家','nutritionist':'营养学家','dietitian':'营养师',
 'veterinary surgeon':'兽医外科医生','biochemist':'生物化学家','microbiologist':'微生物学家',
 'virologist':'病毒学家','geneticist':'遗传学家','botanist':'植物学家','zoologist':'动物学家',
 'ecologist':'生态学家','meteorologist':'气象学家','oceanographer':'海洋学家',
 'seismologist':'地震学家','geophysicist':'地球物理学家','geochemist':'地球化学家',
 'mathematician and statistician':'数学家、统计学家','statistician':'统计学家',
 'computer scientist':'计算机科学家','engineer and inventor':'工程师、发明家',
 'inventor':'发明家','technician':'技师','architect and designer':'建筑师、设计师',
 'designer':'设计师','fashion designer':'时装设计师','graphic designer':'平面设计师',
 'ice hockey':'冰球','football':'足球','politics':'政治','poetry':'诗歌','ceramics':'陶瓷',
 'marquetry':'镶嵌工艺','gaming distributor':'游戏发行商','gaming publisher':'游戏发行商',
 'gaming distributor and publisher':'游戏发行商','aviator':'飞行家','expedition leader':'探险领队',
 'taxi blues':'《出租车布鲁斯》','eagles':'《老鹰》','founding the loners':'Loners 乐队创始人',
 'minister of economy and employment':'经济与就业部长',
 'minister of higher education, science and culture':'高等教育、科学与文化部长',
 'member of the kansas senate and house of representatives':'堪萨斯州参众两院议员',
 'senator and deputy':'参议员、众议员','member of parliament and former minister':'国会议员、前部长',
 'roman catholic prelate':'天主教主教','catholic bishop':'天主教主教','auxiliary bishop':'辅理主教',
 'bishop of':'主教','archbishop of':'大主教','prelate':'主教',
 'industrialist and businessman':'实业家、商人','mechanical engineer and industrialist':'机械工程师、实业家',
 'adapter':'改编者','theologian and educator':'神学家、教育家',
 # 复合词：运动 + 运动员/教练/裁判（避免只翻出「足球」）
 'american football player':'美式橄榄球运动员','football player':'足球运动员',
 'basketball player':'篮球运动员','baseball player':'棒球运动员','soccer player':'足球运动员',
 'ice hockey player':'冰球运动员','field hockey player':'曲棍球运动员','volleyball player':'排球运动员',
 'tennis player':'网球运动员','table tennis player':'乒乓球运动员','badminton player':'羽毛球运动员',
 'golf player':'高尔夫球手','rugby player':'橄榄球运动员','cricket player':'板球运动员',
 'football manager':'足球经理','football coach':'足球教练','basketball coach':'篮球教练',
 'basketball referee':'篮球裁判','football referee':'足球裁判','referee':'裁判',
 'olympic champion':'奥运冠军','olympic sprinter':'奥运短跑运动员','sprinter':'短跑运动员',
 'middle-distance runner':'中长跑运动员','racing driver':'赛车手','race driver':'赛车手',
 'professional wrestler':'职业摔跤手','wrestler':'摔跤手','jockey':'骑师',
 'solo dancer':'独舞演员','ballet master':'芭蕾舞大师','ballet dancer':'芭蕾舞演员',
 'senator and deputy governor':'参议员、副州长','deputy governor':'副州长','lieutenant governor':'副州长','governor':'州长',
 'chairman':'董事长','chairman of':'董事长','ceo':'首席执行官',
 'murder suspect':'谋杀案嫌疑人','suspect':'嫌疑人',
 'national prize':'国家奖','national prize for performing and audiovisual arts':'国家表演与视听艺术奖',
 'poet and novelist':'诗人、小说家','essayist':'散文家','author':'作家',
 'baritone':'男中音歌唱家','conductor':'指挥家','choral conductor':'合唱指挥家',
 'naval historian':'海军史学家','historian':'历史学家',
 'labor union activist':'工会活动家','union activist':'工会活动家',
 'game designer':'游戏设计师','designer':'设计师',
 'academic and teacher':'学者、教师','academic teacher':'学者、教师',
 'journalist and writer':'记者、作家','film editor':'电影剪辑师','editor':'编辑',
 'neurologist':'神经学家','gymnast':'体操运动员','sportscaster':'体育解说员',
 'radio personality':'广播名人','filmmaker':'电影人','burlesque dancer':'滑稽舞演员',
 'cardiac surgeon':'心脏外科医生','tv presenter':'电视主持人','television presenter':'电视主持人',
 'figure skating coach':'花样滑冰教练','handballer':'手球运动员','equestrian':'马术运动员',
 'naval officer':'海军军官','production designer':'美术设计师','curator':'策展人',
 'investigative journalist':'调查记者','magazine executive editor':'杂志执行主编',
 'settler and chief rabbi':'定居者、首席拉比','chief rabbi':'首席拉比','settler':'定居者',
 'skeptic':'怀疑论者','soldier':'军人','artist':'艺术家','singer and songwriter':'歌手、词曲作者',
 'football coach and footballer':'足球教练、足球运动员','football manager and player':'足球经理、球员',
 'rugby union':'橄榄球联盟','academic and mathematician':'学者、数学家',
 'austrian-american':'奥地利裔美国','swiss':'瑞士','indigenous australians activist':'澳大利亚原住民活动家',
 'politician and trade unionist':'政治人物、工会活动家','trade unionist':'工会活动家',
 'footballer and manager':'足球运动员、教练','hockey player':'冰球运动员',
 'beach volleyball player':'沙滩排球运动员','handball player':'手球运动员',
}

# ── 组合词典：复用现有职业词典（去掉中国限定前缀），再加补充 ──
def build_phrase():
    p = {}
    # 复用现有词典中的通用职业词（跳过明显中国政治语境的长词，保留职业）
    for en,zh in ti.PHRASES.items():
        if any(x in en for x in ('pla','people','chinese','hong kong','taiwan','macan','patriotic','clandestine','dissident')):
            continue
        if en in ('senator and deputy',):  # 会误吞 deputy governor
            continue
        p[en]=zh
    p.update(EXTRA)
    return p

PHRASE = build_phrase()

# ── 精确覆盖：高频/重要人物的规范中文身份 ──
OVERRIDE_CN = {
 'Eric Adriko, Ugandan politician and academic administrator, deputy prime minister and chancellor of Muni University.':
   '乌干达政治家、学者和教育管理者，曾任副总理、穆尼大学校长',
 'Gustavo Meza': '智利演员，国家表演与视听艺术奖得主',
 'Indian patron-in-chief of the supreme Shia ullama board and president of Tehrik-e-Nafaz-e-Fiqah-e-Jafaria':
   '印度什叶派最高神职委员会首席赞助人、贾法里亚教法实施运动主席',
}

# ── 清洗长句 ──
def clean_raw(identity):
    s = identity.strip().rstrip('.').strip()
    # 去掉 "died on ..." 及之后
    s = re.split(r',?\s*died on\b', s, flags=re.I)[0]
    s = re.split(r',?\s*he was \d+', s, flags=re.I)[0]
    s = re.split(r',?\s*aged \d+', s, flags=re.I)[0]
    # 去掉括号内容（作品/球队名），含未闭合括号
    s = re.sub(r'\([^)]*\)', '', s)
    s = re.split(r'\(', s)[0]
    # 去掉机构 "of Xxx University/College/Academy..."（职位已翻译，机构名无需保留）
    s = re.sub(r'\bof\s+[A-Z][A-Za-z\s]{2,40}?\b(University|College|Academy|Institute|Hospital|Senate|House|Parliament|University)\b', '', s, flags=re.I)
    s = s.rstrip(',. ').strip()
    return s

def split_name(s):
    """去掉开头人名：若第一个逗号前是英文人名（2-4个词），去掉它。返回(人名, 剩余)"""
    parts = s.split(',', 1)
    if len(parts) < 2:
        return '', s
    head = parts[0].strip()
    # 人名通常 2-4 个词，无中文，且不含职业关键词
    words = head.split()
    if (1 <= len(words) <= 5) and not re.search(r'[\u4e00-\u9fff]', head):
        return head, parts[1].strip()
    return head, s

# 预编译短语正则（长词优先），避免每条重编译
_PHRASE_ITEMS = sorted(PHRASE.items(), key=lambda x:-len(x[0]))
_PHRASE_RE = [(re.compile(r'(?<![a-z])'+re.escape(en)+r'(?![a-z])', re.I), zh) for en,zh in _PHRASE_ITEMS]
_NATION_RE = [(re.compile(r'(?<![a-z])'+re.escape(en)+r'(?![a-z])'), zh) for en,zh in sorted(NATION.items(), key=lambda x:-len(x[0]))]

def translate(identity, summary_cn='', fields=None):
    """生成中文身份。优先：短中文简介复用 -> 词典翻译 -> 国别+领域降级"""
    summary_cn = (summary_cn or '').strip()
    if identity in OVERRIDE_CN:
        return OVERRIDE_CN[identity]
    # 1) 短中文简介直接复用（它本身就是身份）
    if summary_cn and len(re.sub(r'\s','',summary_cn)) <= 14:
        return summary_cn
    # 2) 已是中文身份
    if re.search(r'[\u4e00-\u9fff]', identity):
        return clean_raw(identity)
    # 3) 词典翻译
    raw = clean_raw(identity)
    name, rest = split_name(raw)
    s = rest.lower().strip()
    if not s:
        s = raw.lower().strip()
    nation = ''
    # 先处理复合国别（Austrian-American → 奥地利裔美国），避免只匹配后半
    m_combo = re.match(r'^([a-z]+(?:-[a-z]+)?)-([a-z]+)\b', s)
    if m_combo:
        part1, part2 = m_combo.group(1), m_combo.group(2)
        if part1 in NATION and part2 in NATION:
            nation = NATION[part1] + '裔' + NATION[part2]
            s = s[m_combo.end():].strip()
    # 再抽国别形容词
    if not nation:
      for pat, zh in _NATION_RE:
        if pat.search(s):
            nation = zh
            s = pat.sub('', s, count=1)
            break
    # 短语替换：长词优先（预编译）
    for pat, zh in _PHRASE_RE:
        s = pat.sub(zh, s)
    s = re.sub(r'\s+and\s+','、',s,flags=re.I)
    s = re.sub(r'\s*&\s*','、',s)
    s = re.sub(r'\s*,\s*','、',s)
    s = re.sub(r'\s+','',s)
    s = re.sub(r'、+','、',s).strip('、 .')
    # 清理未翻译英文词（保留数字）
    s = re.sub(r'[A-Za-z]{2,}', '', s)
    s = re.sub(r'[-–—]+', '', s)
    s = re.sub(r'、+','、',s).strip('、 .-')
    # 去重相邻重复词（如「大学校长大学」）
    toks = s.split('、')
    ded = []
    for x in toks:
        if not ded or not (x in ded[-1] or ded[-1] in x):
            ded.append(x)
    s = '、'.join(ded)
    if s:
        out = (nation + s) if nation and not s.startswith(nation) else s
        return out
    # 4) 降级：国别 + 领域标签
    fc = {'文艺':'文艺界人士','军政':'军政界人士','体育':'体育界人士','科技':'科技界人士',
          '社科':'社科界人士','影视':'影视界人士','医药':'医药界人士','商业':'商界人士',
          '传媒':'传媒界人士','宗教':'宗教界人士','其他':'公众人物'}
    f = (fields or [None])[0]
    return (nation + fc.get(f,'公众人物')) if nation else fc.get(f,'公众人物')

if __name__ == '__main__':
    tests = [
      ('Eric Adriko, Ugandan politician and academic administrator, deputy prime minister and chancellor of Muni University.',''),
      ('Pete Edochie, Actor.','演员'),
      ('Sergey Lebedev, Uzbek footballer.','乌兹别克斯坦足球运动员'),
      ('Michele Zappella, Italian psychiatrist.',''),
      ('Ingvar Jónsson, Icelandic footballer.',''),
      ('Gilbert Azibert, French jurist.',''),
      ('Swiss flautist',''),
      ('American politician',''),
      ('Japanese actor (Rasikan',''),
    ]
    for t in tests:
        print(f'{t[0][:60]:62s} => {translate(*t)}')


# ── 英文身份清洗：去掉重复人名 ──
def clean_identity_en(identity, name=''):
    """生成去掉人名的英文身份（用于卡片显示，姓名已单独展示）。
    规则：
    1. 保留完整机构名（不像中文版删 of University）
    2. 名字重复两次（Name, Name, xxx）→ 去一个
    3. "Name died on X. He was a Y" → 提取 Y
    4. "Name, xxx, died on ..." → 去掉 died on 后叙述，再剥离名字
    5. 无逗号 / 异常短串 → 原样
    """
    s = (identity or '').strip().rstrip('.').strip()
    if not s:
        return ''
    # 特殊：Name died on ... He/She was a Y  → 提取 Y
    m = re.search(r'\b(?:He|She|They)\s+was\s+(a|an|the)\s+(.+?)(?:[,.]|\s+who\b|\s+known\b|$)', s, flags=re.I)
    if m and re.search(r'\bdied on\b', s[:m.start()], re.I):
        s = m.group(2).strip()
        s = re.sub(r'\s+', ' ', s).strip(',. ')
        s = re.sub(r'^(a|an|the)\s+', '', s, flags=re.I)
        return s
    # 去掉 died on 及其后叙述
    s = re.split(r',?\s*died on\b', s, flags=re.I)[0]
    s = re.split(r',?\s*he was\b', s, flags=re.I)[0]
    s = re.split(r',?\s*aged \d+', s, flags=re.I)[0]
    s = re.sub(r'\([^)]*\)', '', s)  # 去括号（作品/球队名）
    s = s.rstrip(',. ').strip()
    # 名字重复两次：A, A, rest -> rest
    m = re.match(r'^(.+?)\s*,\s*\1\s*,\s*(.+)$', s, flags=re.I)
    if m:
        s = m.group(2)
    else:
        head, rest = split_name(s)
        if rest and len(rest.strip()) >= 2:
            s = rest.strip()
    # 无效身份（纯数字/符号）
    if re.fullmatch(r'[\d\s\-–—.,]+', s or ''):
        return ''
    s = re.sub(r'\s+', ' ', s).strip(',. ')
    s = re.sub(r'^(a|an|the)\s+', '', s, flags=re.I)
    return s
