# -*- coding: utf-8 -*-
"""把中文简介翻译为英文（规则组合 + 词典），生成 summary 翻译候选。

输出 archive-data/summary-translations.json: {中文原文: 英文译文}
用法: python3.11 scripts/translate_summaries.py [--apply]
  --apply  把译文写回年度文件：原 summary <- 英文，新增 summaryCN <- 中文原文
"""
import os, sys, json, re, collections

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE, 'archive-data')
sys.path.insert(0, AD)
import summary_dict as D
import i18n_map as IM

APPLY = '--apply' in sys.argv

def load_year(y):
    p = os.path.join(AD, f'{y}.js')
    t = open(p, encoding='utf-8').read()
    return json.loads(t[t.find('['):t.rfind(']')+1]), t

# 收集所有唯一中文简介
vals = collections.Counter()
rows_by_year = {}
for y in range(2000, 2027):
    rows, _ = load_year(y)
    rows_by_year[y] = rows
    for r in rows:
        s = str(r.get('summary') or '').strip()
        if s:
            vals[s] += 1

# 国家形容词：按长度降序，优先最长匹配
nations = sorted(D.NATION_ADJ.items(), key=lambda kv: -len(kv[0]))
roles = sorted(D.ROLE.items(), key=lambda kv: -len(kv[0]))
deaths = sorted(D.DEATH_PHRASE.items(), key=lambda kv: -len(kv[0]))

def cap(s):
    return s[:1].upper() + s[1:] if s else s

def translate(s):
    """翻译单条中文简介。返回 (英文, 是否完全覆盖)。"""
    s = s.strip().rstrip('。').strip()
    # 死因短语优先
    rest = s
    death_tail = ''
    for cn, en in deaths:
        if cn in rest:
            idx = rest.find(cn)
            if idx > 0:
                death_tail = ', ' + en
                rest = rest[:idx]
            elif idx == 0:
                return cap(en) + '.', True
            break
    # 按顿号/逗号切分并列成分
    parts = [p.strip() for p in re.split(r'[、，]', rest) if p.strip()]
    outs = []
    ok_all = True
    for part in parts:
        # 去掉修饰
        prefix = ''
        for cn, en in [('著名', 'renowned '), ('前', 'former '), ('已故', 'late ')]:
            if part.startswith(cn):
                prefix += en; part = part[len(cn):]
        # 国家形容词
        nation = ''
        for cn, en in nations:
            if part.startswith(cn):
                nation = en + ' '
                part = part[len(cn):]
                break
        # 剩余职业词根，最长匹配
        role = None
        for cn, en in roles:
            if part == cn:
                role = en; break
        if not role:
            # 尝试部分匹配（如「美国橄榄球运动员」已去国家，剩「橄榄球运动员」）
            for cn, en in roles:
                if cn in part:
                    role = en; break
        if role:
            outs.append(prefix + nation + role)
        else:
            ok_all = False
            outs.append(part)  # 保留中文原文，标记未覆盖
    en = ', '.join(outs) if len(outs) == 1 else ', '.join(outs)
    en = cap(en) + death_tail + '.'
    return en, ok_all

# 生成翻译候选
trans = {}
uncovered = []
for cn, n in vals.most_common():
    en, ok = translate(cn)
    trans[cn] = en
    if not ok:
        uncovered.append((cn, en, n))

# 合并人工译文（叙事型简介，规则无法覆盖）
manual_path = os.path.join(AD, 'summary-manual-all.json')
if os.path.exists(manual_path):
    manual = json.load(open(manual_path, encoding='utf-8'))
    before = sum(1 for cn in vals if re.search(r'[\u4e00-\u9fff]', trans.get(cn, '')))
    trans.update(manual)
    print(f'[信息] 已合并人工译文 {len(manual)} 条，修正残留中文 {before} 条')

out = os.path.join(AD, 'summary-translations.json')
json.dump(trans, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'已生成 {os.path.basename(out)}: {len(trans)} 条')
print(f'完全覆盖: {len(trans)-len(uncovered)} / 未完全覆盖: {len(uncovered)}')
if uncovered:
    print('\n=== 未覆盖样本（前60）===')
    for cn, en, n in uncovered[:60]:
        print(f'  [{n}] {cn} -> {en}')

# 抽检：高频40条
print('\n=== 高频翻译抽检 ===')
for cn, n in vals.most_common(40):
    print(f'  [{n}] {cn} -> {trans[cn]}')

if APPLY:
    import shutil, time
    stamp = time.strftime('%Y%m%d-%H%M%S')
    bdir = f'/tmp/ad-backup-summary-apply-{stamp}'
    os.makedirs(bdir, exist_ok=True)
    stats = collections.Counter()
    for y in range(2000, 2027):
        rows = rows_by_year[y]
        shutil.copy(os.path.join(AD, f'{y}.js'), os.path.join(bdir, f'{y}.js'))
        changed = False
        for r in rows:
            s = str(r.get('summary') or '').strip()
            if not s:
                continue
            r['summaryCN'] = s
            r['summary'] = trans.get(s, s)
            stats['summaryCN'] += 1
            changed = True
        if changed:
            js = '// %d 年逝世人物（summary 英文化 + summaryCN 中文简介）\nwindow.ARCHIVE_%d = %s;\n' % (
                y, y, json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
            open(os.path.join(AD, f'{y}.js'), 'w', encoding='utf-8').write(js)
    print(f'\n已写回: {dict(stats)}')
    print(f'备份: {bdir}')
