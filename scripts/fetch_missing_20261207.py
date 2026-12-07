#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""并发抓取 dead-people.com 缺口人物的详情页正文，提取结构化中间数据。

输入：/tmp/dp_final_list.json（202 条）
输出：archive-data/dp_missing_details_20261207.json
"""
import json
import re
import subprocess
import time
import concurrent.futures
from bs4 import BeautifulSoup

LIST = '/tmp/dp_final_list.json'
OUT = '/workspace/memento-web/archive-data/dp_missing_details_20261207.json'
UA = ['/usr/bin/curl', '-s', '--max-time', '45']

MON = {'January':1,'February':2,'March':3,'April':4,'May':5,'June':6,
       'July':7,'August':8,'September':9,'October':10,'November':11,'December':12}


def parse_date(s):
    m = re.search(r'(\w+) (\d{1,2}), 2026', s)
    if not m:
        return ''
    return f"2026-{MON.get(m.group(1),0):02d}-{int(m.group(2)):02d}"


def name_from_title(t):
    t = re.sub(r'^(Death of|Obituary:)\s*', '', t, flags=re.I)
    t = re.split(r'\s+(obituary|passed away|dies|dead|death|has died|died|passes away|at age)', t, re.I)[0]
    return t.strip().rstrip(',').strip()


def fetch(item):
    url = item['url']
    slug = item['slug']
    try:
        html = subprocess.run(UA + [url], capture_output=True, text=True, timeout=55).stdout
        soup = BeautifulSoup(html, 'html.parser')
        art = soup.find('article') or soup.find('main')
        paras = []
        kv = {}
        if art:
            for p in art.find_all('p'):
                txt = p.get_text(' ', strip=True)
                if len(txt) < 8:
                    continue
                m = re.match(r'^(Is .* dead\?|Cause of death|Occupation|Occupations|Education|Also known as|Genres|Nationality|Instruments|Years active|Formerly of|Awards|Place of birth|Father|Mother|Born|He was|She was):\s*(.*)$', txt)
                if m:
                    kv[m.group(1).rstrip(':')] = m.group(2).strip()
                else:
                    paras.append(txt)
        return {
            'slug': slug, 'url': url, 'title': item['title'],
            'date': parse_date(item['date']), 'name_en': name_from_title(item['title']),
            'kv': kv, 'paras': paras, 'ok': True,
        }
    except Exception as e:
        return {'slug': slug, 'url': url, 'title': item['title'],
                'date': parse_date(item['date']), 'name_en': name_from_title(item['title']),
                'kv': {}, 'paras': [], 'ok': False, 'error': str(e)}


def main():
    items = json.load(open(LIST, encoding='utf-8'))
    print('待抓取:', len(items))
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for i, r in enumerate(ex.map(fetch, items), 1):
            results.append(r)
            if i % 25 == 0:
                print(f'  已抓取 {i}/{len(items)}')
    ok = sum(1 for r in results if r['ok'] and r['paras'])
    print('成功(有正文):', ok, '/', len(results))
    json.dump(results, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('已保存:', OUT)


if __name__ == '__main__':
    main()
