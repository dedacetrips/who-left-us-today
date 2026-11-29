# -*- coding: utf-8 -*-
"""批量为 2026.js 生成 identityCN 字段。
- 只处理英文 identity
- 短中文简介复用为身份
- 去重：identityCN 与 summaryCN 重复时，清空 summaryCN（渲染端隐藏简介）
用法：python3.11 scripts/build_identity_cn.py [--dry-run]
"""
import json, os, sys, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE,'archive-data')
sys.path.insert(0, os.path.join(BASE,'scripts'))
import identity_cn as ic

dry = '--dry-run' in sys.argv
path = os.path.join(AD,'2026.js')
t = open(path,encoding='utf-8').read()
data = json.loads(t[t.find('['):t.rfind(']')+1])

zh = lambda s: bool(re.search(r'[\u4e00-\u9fff]', s or ''))
stats = {'total':len(data),'en_id':0,'filled':0,'already':0,'dup_cleared':0,'failed':0}
samples=[]
for r in data:
    ident = r.get('identity') or ''
    if not ident or zh(ident):
        if ident and zh(ident):
            stats['already'] += 1
        continue
    stats['en_id'] += 1
    cn = ic.translate(ident, r.get('summaryCN') or '', r.get('fields') or [])
    if not cn:
        stats['failed'] += 1
        continue
    r['identityCN'] = cn
    stats['filled'] += 1
    # 去重：身份与简介相同/高度重叠 -> 清空简介（渲染端隐藏）
    sc = (r.get('summaryCN') or '').strip()
    if sc and (sc == cn or (len(sc)<=14 and (sc in cn or cn in sc))):
        if 'summaryCN' in r or 'summary' in r:
            r['summary'] = None
            r['summaryCN'] = None
            stats['dup_cleared'] += 1
    if len(samples)<20:
        samples.append((ident[:55], cn, r.get('summaryCN')))

print('统计:',json.dumps(stats,ensure_ascii=False))
print('\n样例:')
for a,b,c in samples[:15]:
    print(f'  {a:57s} => {b}   [简介:{c}]')

if not dry:
    # 保留原格式：indent=2, ensure_ascii=False
    out = 'window.ARCHIVE_2026 = ' + json.dumps(data, ensure_ascii=False, indent=2) + ';\n'
    bak = path + '.before-identitycn-' + __import__('datetime').datetime.now().strftime('%Y%m%d-%H%M%S') + '.js'
    open(bak,'w',encoding='utf-8').write(t)
    open(path,'w',encoding='utf-8').write(out)
    print('\n已写回:',path,'备份:',bak)
