# -*- coding: utf-8 -*-
"""
生成轻量预览页：只内联索引 + 代表年份（2000/2012/2026）
用于快速查看跨年份效果，完整版仍用 build_archive_preview.py
"""
import os
import json

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, 'archive.html')
IDX = os.path.join(BASE, 'archive-data', 'archive-index.js')
OUT = os.path.join(BASE, 'archive-preview-lite.html')

# 抽取索引对象，改写为只保留代表年份（total/统计同步调整）
idx_text = open(IDX, encoding='utf-8').read()
idx = json.loads(idx_text[idx_text.find('{') : idx_text.rfind('}') + 1])
keep = ['2026', '2012', '2000']
years = [y for y in idx['years'] if y['year'] in keep]
idx_lite = {
    'total': sum(y['count'] for y in years),
    'years': years,
    'fieldOrder': idx.get('fieldOrder', []),
}

s = open(SRC, encoding='utf-8').read()
needle = '<script src="archive-data/archive-index.js"></script>'
assert needle in s
s = s.replace(needle, '<!-- 内联索引（精简） -->\n<script>\nwindow.ARCHIVE_INDEX = '
              + json.dumps(idx_lite, ensure_ascii=False, separators=(',', ':')) + ';\n</script>')

marker = '<script src="data/sri-manifest.js"></script>'
assert marker in s
blocks = []
for y in keep:
    p = os.path.join(BASE, 'archive-data', f'{y}.js')
    blocks.append(f'<!-- 内联 {y} -->\n<script>\n' + open(p, encoding='utf-8').read() + '\n</script>')
s = s.replace(marker, '\n'.join(blocks) + '\n\n' + marker)

with open(OUT, 'w', encoding='utf-8') as f:
    f.write(s)
print(f'已生成 {os.path.basename(OUT)} ({os.path.getsize(OUT)/1024/1024:.2f} MB)')
print(f'内联年份: {keep}')
