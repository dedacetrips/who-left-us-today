#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""英文人名中文音译（音节规则 + 常见译名表）。用于 dead-people 缺口人物。"""

# 常见整名/姓氏的通行译名（优先整词匹配）
WHOLE = {
 'Kevin Godley':'凯文·戈德利', 'Norodom Sirivudh':'诺罗敦·西里武',
 'Francis Heaulme':'弗朗西斯·奥尔姆', 'Jeanne Pruett':'珍妮·普鲁特',
 'Alice Cook':'爱丽丝·库克', 'Robert Nouzaret':'罗贝尔·努扎雷',
 'Delia Casanova':'德莉亚·卡萨诺瓦', 'Pat Ahern':'帕特·阿赫恩',
 'Paulinho':'保利尼奥', 'Akula Satyanarayana':'阿库拉·萨蒂亚纳拉亚纳',
 'Frehiwot Gesese':'弗雷希沃特·格塞塞', 'Wang Hsi-ling':'汪希苓',
 'La Monte Young':'拉·蒙特·扬', 'Ralph Siegel':'拉尔夫·西格尔',
 'Laurence Rosenthal':'劳伦斯·罗森塔尔', 'Nidal Hasan':'尼达尔·哈桑',
 'Big Boss':'大老板', 'Ice One':'冰人', 'Win Variation':'胜利 variance',
 'Marlyne Barrett':'玛琳·巴雷特', 'Vavá':'瓦瓦', 'Rachid Cherradi':'拉希德·谢拉迪',
 'Margriet de Moor':'玛格丽特·德·莫尔', 'Hannes Heer':'汉内斯·赫尔',
 'Kirk Morris':'柯克·莫里斯', 'Ron Nagle':'罗恩·纳格尔',
 'Ferenc Glatz':'费伦茨·格拉茨', 'Madan Mitra':'马达恩·米特拉',
 'Michael Sollis':'迈克尔·索利斯', 'George M. C. Fisher':'乔治·费舍尔',
 'Donald Vann':'唐纳德·万恩', 'Joseph Prospero':'约瑟夫·普罗斯佩罗',
 'George Black':'乔治·布莱克', 'Andrew Chew':'安德鲁·乔',
 'Michel Bonnus':'米歇尔·博努斯', 'Denis Ivanov':'丹尼斯·伊万诺夫',
 'Alfons Tomke':'阿尔方斯·汤姆克', 'Stephen C. Reber':'斯蒂芬·里伯',
 'Mary Peacock':'玛丽·皮科克', 'Maggie Goodman':'玛吉·古德曼',
 'Ricky Ross':'瑞奇·罗斯', 'Keith Skues':'基思·斯奎斯',
 'Jörgen Persson':'约尔根·佩尔松', 'Adriano Tancon':'阿德里亚诺·坦孔',
 'Roger Cohn':'罗杰·科恩', 'Carol Cartwright':'卡罗尔·卡特赖特',
 'Audrey Beth Davis':'奥黛丽·贝丝·戴维斯', 'John Tweedie-Smith':'约翰·特威迪-史密斯',
 'Madeleine Berthod':'玛德莱娜·贝尔托', 'Clay Dalrymple':'克莱·达尔林普尔',
 'Denny Fercho':'丹尼·费尔乔', 'Frank Jude Jr.':'小弗兰克·裘德',
 'Randy Minton':'兰迪·明顿', 'Ainslie Sheil':'安斯利·希尔',
 'Mike Cobb':'迈克·科布', 'Andreas Engel':'安德烈亚斯·恩格尔',
 'Anne Thurston':'安妮·瑟斯顿', 'Avril Pyman':'艾弗丽尔·派曼',
 'Martin Maher':'马丁·马赫', 'Rachid Cherradi':'拉希德·谢拉迪',
 # 196 条缺口高频修正
 'Charlie Williams':'查理·威廉姆斯','Beverly Hollingworth':'贝弗莉·霍林沃思',
 'Natalie d’Arbeloff':'娜塔莉·达尔贝洛夫','Suzanne Axell':'苏珊·阿克塞尔',
 'Alan Shiell':'艾伦·希尔','Eeli Aalto':'埃利·阿尔托','David McCall':'大卫·麦考尔',
 'Lucette Finas':'吕塞特·菲纳斯','Bill Pronzini':'比尔·普罗齐尼','Jack Hiatt':'杰克·海亚特',
 'Paul McCandless':'保罗·麦坎德利斯','Henk van der Vliet':'亨克·范德弗利特',
 'Sherry Alberoni':'雪莉·阿尔贝罗尼','Heinz Russ':'海因茨·鲁斯',
 'Colin McDowell':'科林·麦克道尔','Stephen Owen':'斯蒂芬·欧文',
 'Tofail Ahmed':'托法伊尔·艾哈迈德','Sandra Scoppettone':'桑德拉·斯科佩托内',
 'Nino Cocchiarella':'尼诺·科基亚雷拉','Jan Lundvik':'扬·伦德维克',
 'Don Miller':'唐·米勒','Venice Borkhorsor':'韦尼斯·博尔霍索尔',
 'Samir Khalaf':'萨米尔·哈拉夫','Thomas Noguchi':'托马斯·野口',
 'Richard Drummie':'理查德·德拉米','Nami Akimoto':'秋本纳米',
 'Gaston Gerald':'加斯东·杰拉尔德','Eunício Oliveira':'欧尼西奥·奥利维拉',
 'Carolyne Roehm':'卡罗琳·勒姆','Georg Wadenius':'格奥尔格·瓦德尼乌斯',
}

# 常见名
FIRST = {
 'James':'詹姆斯','John':'约翰','Robert':'罗伯特','Michael':'迈克尔','William':'威廉',
 'David':'大卫','Richard':'理查德','Joseph':'约瑟夫','Thomas':'托马斯','Charles':'查尔斯',
 'Christopher':'克里斯托弗','Daniel':'丹尼尔','Matthew':'马修','Anthony':'安东尼','Mark':'马克',
 'Donald':'唐纳德','Steven':'史蒂文','Paul':'保罗','Andrew':'安德鲁','Joshua':'约书亚',
 'Kenneth':'肯尼思','Kevin':'凯文','Brian':'布莱恩','George':'乔治','Timothy':'蒂莫西',
 'Ronald':'罗纳德','Edward':'爱德华','Jason':'杰森','Jeffrey':'杰弗里','Ryan':'瑞安',
 'Jacob':'雅各布','Gary':'加里','Nicholas':'尼古拉斯','Eric':'埃里克','Jonathan':'乔纳森',
 'Stephen':'斯蒂芬','Larry':'拉里','Justin':'贾斯汀','Scott':'斯科特','Brandon':'布兰登',
 'Frank':'弗兰克','Benjamin':'本杰明','Gregory':'格雷戈里','Samuel':'塞缪尔','Raymond':'雷蒙德',
 'Patrick':'帕特里克','Alexander':'亚历山大','Jack':'杰克','Dennis':'丹尼斯','Jerry':'杰里',
 'Tyler':'泰勒','Aaron':'亚伦','Jose':'何塞','Adam':'亚当','Nathan':'内森','Henry':'亨利',
 'Douglas':'道格拉斯','Peter':'彼得','Kyle':'凯尔','Noah':'诺亚','Zachary':'扎卡里',
 'Walter':'沃尔特','Harold':'哈罗德','Jeremy':'杰里米','Ethan':'伊桑','Carl':'卡尔',
 'Keith':'基思','Roger':'罗杰','Gerald':'杰拉尔德','Christian':'克里斯蒂安','Terry':'特里',
 'Sean':'肖恩','Arthur':'亚瑟','Austin':'奥斯汀','Noel':'诺埃尔','Roy':'罗伊',
 'Mary':'玛丽','Patricia':'帕特里夏','Jennifer':'詹妮弗','Linda':'琳达','Elizabeth':'伊丽莎白',
 'Barbara':'芭芭拉','Susan':'苏珊','Jessica':'杰西卡','Sarah':'萨拉','Karen':'卡伦',
 'Nancy':'南希','Lisa':'丽莎','Margaret':'玛格丽特','Betty':'贝蒂','Sandra':'桑德拉',
 'Ashley':'阿什莉','Dorothy':'多萝西','Kimberly':'金伯利','Emily':'艾米丽','Donna':'唐娜',
 'Michelle':'米歇尔','Carol':'卡罗尔','Amanda':'阿曼达','Melissa':'梅利莎','Deborah':'德博拉',
 'Stephanie':'斯蒂芬妮','Rebecca':'丽贝卡','Laura':'劳拉','Sharon':'莎伦','Cynthia':'辛西娅',
 'Kathleen':'凯瑟琳','Amy':'艾米','Shirley':'雪莉','Angela':'安吉拉','Helen':'海伦',
 'Anna':'安娜','Brenda':'布伦达','Pamela':'帕梅拉','Nicole':'妮可','Ruth':'露丝',
 'Katherine':'凯瑟琳','Samantha':'萨曼莎','Christine':'克里斯汀','Emma':'艾玛','Catherine':'凯瑟琳',
 'Debra':'德布拉','Virginia':'弗吉尼亚','Rachel':'雷切尔','Carolyn':'卡罗琳','Janet':'珍妮特',
 'Cathy':'凯西','Maria':'玛丽亚','Heather':'希瑟','Diane':'黛安','Julie':'朱莉',
 'Joyce':'乔伊斯','Victoria':'维多利亚','Kelly':'凯莉','Christina':'克里斯蒂娜','Joan':'琼',
 'Evelyn':'伊夫琳','Lauren':'劳伦','Judith':'朱迪思','Olivia':'奥利维亚','Frances':'弗朗西丝',
 'Martha':'玛莎','Cheryl':'谢里尔','Megan':'梅根','Andrea':'安德烈亚','Hannah':'汉娜',
 'Jacqueline':'杰奎琳','Ann':'安','Jean':'让','Alice':'爱丽丝','Kathryn':'凯瑟琳',
}

# 姓氏/音节音译
LAST = {
 'Smith':'史密斯','Johnson':'约翰逊','Williams':'威廉姆斯','Brown':'布朗','Jones':'琼斯',
 'Davis':'戴维斯','Miller':'米勒','Wilson':'威尔逊','Moore':'摩尔','Taylor':'泰勒',
 'Anderson':'安德森','Thomas':'托马斯','Jackson':'杰克逊','White':'怀特','Harris':'哈里斯',
 'Martin':'马丁','Thompson':'汤普森','Garcia':'加西亚','Martinez':'马丁内斯','Robinson':'鲁宾逊',
 'Clark':'克拉克','Rodriguez':'罗德里格斯','Lewis':'刘易斯','Lee':'李','Walker':'沃克',
 'Hall':'霍尔','Allen':'艾伦','Young':'杨','Hernandez':'埃尔南德斯','King':'金',
 'Wright':'赖特','Lopez':'洛佩兹','Hill':'希尔','Scott':'斯科特','Green':'格林',
 'Adams':'亚当斯','Baker':'贝克','Gonzalez':'冈萨雷斯','Nelson':'纳尔逊','Carter':'卡特',
 'Mitchell':'米切尔','Perez':'佩雷斯','Roberts':'罗伯茨','Turner':'特纳','Phillips':'菲利普斯',
 'Campbell':'坎贝尔','Parker':'帕克','Evans':'埃文斯','Edwards':'爱德华兹','Collins':'柯林斯',
 'Stewart':'斯图尔特','Sanchez':'桑切斯','Morris':'莫里斯','Rogers':'罗杰斯','Reed':'里德',
 'Cook':'库克','Morgan':'摩根','Bell':'贝尔','Murphy':'墨菲','Bailey':'贝利',
 'Rivera':'里维拉','Cooper':'库珀','Richardson':'理查森','Cox':'考克斯','Howard':'霍华德',
 'Ward':'沃德','Torres':'托雷斯','Peterson':'彼得森','Gray':'格雷','Ramirez':'拉米雷斯',
 'Watson':'沃森','Brooks':'布鲁克斯','Kelly':'凯利','Sanders':'桑德斯','Price':'普赖斯',
 'Bennett':'贝内特','Wood':'伍德','Barnes':'巴恩斯','Ross':'罗斯','Henderson':'亨德森',
 'Coleman':'科尔曼','Jenkins':'詹金斯','Perry':'佩里','Powell':'鲍威尔','Long':'朗',
 'Patterson':'帕特森','Lake':'莱克','Lynch':'林奇','Murray':'默里','Ford':'福特',
 'Rossi':'罗西','Grey':'格雷','Fisher':'费舍尔','Engel':'恩格尔','Thurston':'瑟斯顿',
 'Godley':'戈德利','Nouzaret':'努扎雷','Casanova':'卡萨诺瓦','Ahern':'阿赫恩',
 'Pruett':'普鲁特','Heaulme':'奥尔姆','Sirivudh':'西里武','Gesese':'格塞塞',
 'Satyanarayana':'萨蒂亚纳拉亚纳','Bullock':'布洛克','Rosenthal':'罗森塔尔',
 'Siegel':'西格尔','Young':'扬','Heer':'赫尔','Moor':'莫尔','Cherradi':'谢拉迪',
 'Barthod':'贝尔托','Dalrymple':'达尔林普尔','Fercho':'费尔乔','Minton':'明顿',
 'Sheil':'希尔','Cobb':'科布','Vann':'万恩','Prospero':'普罗斯佩罗','Black':'布莱克',
 'Peacock':'皮科克','Goodman':'古德曼','Skues':'斯奎斯','Persson':'佩尔松',
 'Tancon':'坦孔','Cohn':'科恩','Cartwright':'卡特赖特','Davis':'戴维斯',
 'Tweedie':'特威迪','Smith':'史密斯','Bonnus':'博努斯','Ivanov':'伊万诺夫',
 'Tomke':'汤姆克','Reber':'里伯','Ross':'罗斯','Magnuson':'马格努森',
}

# 常见后缀/头衔
TITLE = {
 'Jr.':'小','Sr.':'老','II':'二世','III':'三世','Dr.':'博士','Prof.':'教授',
}

# 音节音译兜底（按出现的子串，长音节优先）
SYL = [
 ('stein','斯坦'),('berg','伯格'),('mann','曼'),('hoff','霍夫'),('bach','巴赫'),
 ('ington','灵顿'),('erson','尔逊'),('owitz','奥维茨'),('baum','鲍姆'),('blatt','布拉特'),
 ('dahl','达尔'),('quist','奎斯特'),('ström','斯特伦'),('sson','松'),('sen','森'),
 ('ez','兹'),('es','斯'),('de ','德·'),('van ','范·'),('von ','冯·'),
 ('an','安'),('en','恩'),('er','尔'),('in','因'),('on','翁'),('or','奥尔'),
 ('ba','巴'),('be','贝'),('bi','比'),('bo','博'),('bu','布'),
 ('ca','卡'),('ce','塞'),('ci','西'),('co','科'),('cu','库'),
 ('da','达'),('de','德'),('di','迪'),('do','多'),('du','杜'),
 ('fa','法'),('fe','费'),('fi','菲'),('fo','福'),('fu','富'),
 ('ga','加'),('ge','格'),('gi','吉'),('go','戈'),('gu','古'),
 ('ha','哈'),('he','赫'),('hi','希'),('ho','霍'),('hu','胡'),
 ('ja','贾'),('je','杰'),('ji','吉'),('jo','乔'),('ju','朱'),
 ('ka','卡'),('ke','克'),('ki','基'),('ko','科'),('ku','库'),
 ('la','拉'),('le','莱'),('li','利'),('lo','洛'),('lu','卢'),
 ('ma','马'),('me','梅'),('mi','米'),('mo','莫'),('mu','穆'),
 ('na','纳'),('ne','内'),('ni','尼'),('no','诺'),('nu','努'),
 ('pa','帕'),('pe','佩'),('pi','皮'),('po','波'),('pu','普'),
 ('ra','拉'),('re','雷'),('ri','里'),('ro','罗'),('ru','鲁'),
 ('sa','萨'),('se','塞'),('si','西'),('so','索'),('su','苏'),
 ('ta','塔'),('te','特'),('ti','蒂'),('to','托'),('tu','图'),
 ('va','瓦'),('ve','韦'),('vi','维'),('vo','沃'),('vu','武'),
 ('wa','瓦'),('we','韦'),('wi','威'),('wo','沃'),('wu','武'),
 ('ya','亚'),('ye','耶'),('yi','伊'),('yo','约'),('yu','尤'),
 ('za','扎'),('ze','泽'),('zi','齐'),('zo','佐'),('zu','祖'),
]


def transliterate(name):
    name = name.strip().rstrip(',')
    if name in WHOLE:
        return WHOLE[name]
    parts = name.split()
    out = []
    for i, part in enumerate(parts):
        p = part.strip('.,')
        if not p:
            continue
        if p in FIRST and i == 0:
            out.append(FIRST[p]); continue
        if p in LAST:
            out.append(LAST[p]); continue
        if p in TITLE:
            out.append(TITLE[p]); continue
        # 首字母大写但不在词典：尝试首名
        if i == 0 and p in FIRST:
            out.append(FIRST[p]); continue
        # 音节切分兜底
        s = p.lower()
        res = ''
        while s:
            matched = False
            for sy, cn in SYL:
                if s.startswith(sy):
                    res += cn; s = s[len(sy):]; matched = True; break
            if not matched:
                res += {'a':'阿','b':'布','c':'克','d':'德','e':'厄','f':'夫','g':'格',
                        'h':'赫','i':'伊','j':'吉','k':'克','l':'尔','m':'姆','n':'恩',
                        'o':'奥','p':'普','q':'奎','r':'尔','s':'斯','t':'特','u':'乌',
                        'v':'夫','w':'夫','x':'克斯','y':'伊','z':'兹'}.get(s[0], '')
                s = s[1:]
        out.append(res or p)
    return '·'.join(out)


if __name__ == '__main__':
    import json
    d = json.load(open('/workspace/memento-web/archive-data/dp_missing_parsed_20261207.json', encoding='utf-8'))
    for r in d[:40]:
        print(f"{r['name_en']:35} -> {transliterate(r['name_en'])}")
