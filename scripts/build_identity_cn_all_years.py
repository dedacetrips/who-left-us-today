# -*- coding: utf-8 -*-
"""为 2013-2025 年度数据批量生成 identityCN（中文身份）。
- 这些年份的 identity 本身不含人名，只需翻译成中文
- 2000-2012 身份基本为空，跳过
- 已有中文身份的记录不动
用法：python3.11 scripts/build_identity_cn_all_years.py [--dry-run] [年份...]
"""
import json, os, sys, re, datetime
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE,'archive-data')
sys.path.insert(0, os.path.join(BASE,'scripts'))
import identity_cn as ic

dry = '--dry-run' in sys.argv
years = [a for a in sys.argv[1:] if a.isdigit() and len(a)==4] or [str(y) for y in range(2013,2026)]
zh = lambda s: bool(re.search(r'[\u4e00-\u9fff]', s or ''))
grand = {'en':0,'filled':0,'already':0,'failed':0,'dup_cleared':0}

for y in years:
    path = os.path.join(AD, y+'.js')
    t = open(path,encoding='utf-8').read()
    data = json.loads(t[t.find('['):t.rfind(']')+1])
    st = {'en':0,'filled':0,'already':0,'failed':0,'dup_cleared':0}
    changed = False
    for r in data:
        ident = r.get('identity') or ''
        if not ident:
            continue
        if zh(ident):
            st['already'] += 1
            continue
        st['en'] += 1
        cn = ic.translate(ident, r.get('summaryCN') or '', r.get('fields') or [])
        if not cn or re.search(r'[A-Za-z]{3,}', cn):
            st['failed'] += 1
            continue
        r['identityCN'] = cn
        st['filled'] += 1
        changed = True
        # 去重：短中文简介与身份重复 -> 清空简介
        sc = (r.get('summaryCN') or '').strip()
        if sc and (sc==cn or (len(sc)<=14 and (sc in cn or cn in sc))):
            r['summary'] = None; r['summaryCN'] = None
            st['dup_cleared'] += 1
    for k in grand: grand[k]+=st[k]
    print(f'{y}: 英文{st["en"]:6d} 已填{st["filled"]:6d} 原有中文{st["already"]:5d} 失败{st["failed"]:4d} 去重{st["dup_cleared"]:5d}')
    if not dry and changed:
        out = 'window.ARCHIVE_'+y+' = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n'
        bak = path+'.before-identitycn-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'.js'
        open(bak,'w',encoding='utf-8').write(t)
        open(path,'w',encoding='utf-8').write(out)

print('\n合计:',json.dumps(grand,ensure_ascii=False))
