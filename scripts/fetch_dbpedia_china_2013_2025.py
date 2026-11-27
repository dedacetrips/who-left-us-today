# -*- coding: utf-8 -*-
"""
从 DBpedia 批量拉取 2013-2025 逝世人物的中文 label（用于中国籍中文名补全）
每年一次 SPARQL 查询，失败重试，逐年落盘，断点续传。

输出: archive-data/dbpedia-china-2013-2025/{year}.json
每条: {"res": "<dbpedia resource localname>", "name": "<foaf:name>", "zh": "<中文label>"}

用法:
    python3.11 scripts/fetch_dbpedia_china_2013_2025.py
"""
import os
import re
import json
import time
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, 'archive-data', 'dbpedia-china-2013-2025')
ENDPOINT = 'https://dbpedia.org/sparql'
UA = 'MementoMoriResearch/1.0 (archive enrichment; contact: local)'

TEMPLATE = '''SELECT DISTINCT ?p ?name ?zh WHERE {
 ?p a <http://dbpedia.org/ontology/Person> ; <http://dbpedia.org/ontology/deathDate> ?d .
 FILTER(YEAR(?d)=__YEAR__)
 OPTIONAL { ?p <http://xmlns.com/foaf/0.1/name> ?name }
 ?p <http://www.w3.org/2000/01/rdf-schema#label> ?zh FILTER(lang(?zh)='zh')
} LIMIT 6000'''


def fetch_year(year, retries=4):
    q = TEMPLATE.replace('__YEAR__', str(year))
    delay = 10
    for attempt in range(1, retries + 1):
        try:
            t0 = time.time()
            r = requests.get(ENDPOINT, params={'query': q, 'format': 'json'},
                             timeout=180, headers={'User-Agent': UA})
            if r.status_code == 200:
                rows = []
                for x in r.json()['results']['bindings']:
                    res = x['p']['value'].rsplit('/', 1)[-1]
                    rows.append({
                        'res': res,
                        'name': x.get('name', {}).get('value', ''),
                        'zh': x.get('zh', {}).get('value', ''),
                    })
                print(f'  [{year}] 成功 {len(rows)} 条, {time.time()-t0:.1f}s', flush=True)
                return rows
            print(f'  [{year}] HTTP {r.status_code} 重试 {attempt}/{retries}', flush=True)
        except Exception as e:
            print(f'  [{year}] 失败 {attempt}/{retries}: {str(e)[:90]}', flush=True)
        if attempt < retries:
            time.sleep(delay)
            delay *= 2
    return None


def fetch_one(year):
    out = os.path.join(OUT_DIR, f'{year}.json')
    if os.path.exists(out):
        try:
            n = len(json.load(open(out, encoding='utf-8')))
            if n > 0:
                return year, n, 'skip'
        except Exception:
            pass
    data = fetch_year(year)
    if data is None:
        return year, 0, 'failed'
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False)
    return year, len(data), 'ok'


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    years = list(range(2013, 2026))
    ok = failed = 0
    with ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(fetch_one, y): y for y in years}
        for fut in as_completed(futs):
            y, n, status = fut.result()
            if status == 'failed':
                failed += 1
            else:
                ok += 1
            print(f'[{y}] {status} {n}', flush=True)
    done = sum(1 for y in years if os.path.exists(os.path.join(OUT_DIR, f'{y}.json')))
    print(f'\n完成 {done}/{len(years)} 年（成功 {ok} 失败 {failed}）', flush=True)


if __name__ == '__main__':
    main()
