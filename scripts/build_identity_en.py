# -*- coding: utf-8 -*-
"""批量为 2026.js 生成 identityEn 字段（去掉重复人名的英文身份）。
- 只处理英文 identity
- 保留原 identity 字段不动（数据源），新增 identityEn 用于卡片显示
- 中文身份已有 identityCN，不受影响
用法：python3.11 scripts/build_identity_en.py [--dry-run]
"""
import json, os, sys, re, datetime
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AD = os.path.join(BASE,'archive-data')
sys.path.insert(0, os.path.join(BASE,'scripts'))
import identity_cn as ic

dry = '--dry-run' in sys.argv
path = os.path.join(AD,'2026.js')
t = open(path,encoding='utf-8').read()
data = json.loads(t[t.find('['):t.rfind(']')+1])
zh = lambda s: bool(re.search(r'[\u4e00-\u9fff]', s or ''))

stats={'total':len(data),'en_id':0,'filled':0,'skipped':0,'empty':0,'still_name':0}
samples=[]
for r in data:
    ident = r.get('identity') or ''
    if not ident or zh(ident):
        continue
    stats['en_id'] += 1
    en = ic.clean_identity_en(ident, r.get('nameOrig') or '')
    nm = (r.get('nameOrig') or r.get('name') or '').strip()
    # 清洗结果等于名字本身（无有效身份）→ 留空，渲染端回退原 identity
    if not en or (nm and en.lower() == nm.lower()):
        stats['empty'] += 1
        continue
    r['identityEn'] = en
    stats['filled'] += 1
    # 检查是否仍含完整人名
    if nm and en.lower().startswith(nm.lower()):
        stats['still_name'] += 1
    if len(samples)<20:
        samples.append((ident[:58], en[:70]))

print('统计:',json.dumps(stats,ensure_ascii=False))
print('\n样例:')
for a,b in samples[:15]: print(f'  {a:60s} => {b}')

if not dry:
    out='window.ARCHIVE_2026 = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n'
    bak=path+'.before-identityen-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'.js'
    open(bak,'w',encoding='utf-8').write(t)
    open(path,'w',encoding='utf-8').write(out)
    print('\n已写回:',path,'备份:',bak)
