# -*- coding: utf-8 -*-
"""
从 DBpedia 批量拉取 2000-2012 年逝世人物（骨架数据）

字段：姓名、出生日期、逝世日期、中文 label、维基链接
- 每年一次 SPARQL 查询，失败自动重试（指数退避）
- 断点续传：已完成的年份跳过
- 限速：每年之间 sleep，避免压垮公共端点

用法:
    python3.11 scripts/fetch_dbpedia_2000_2012.py [--dry-run]
"""
import os
import sys
import json
import time
import argparse
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, 'archive-data', 'dbpedia-raw')
ENDPOINT = 'https://dbpedia.org/sparql'
UA = 'MementoMoriResearch/1.0 (archive enrichment; contact: local)'

TEMPLATE = '''SELECT DISTINCT ?p ?name ?birth ?death ?zh WHERE {{
 ?p a <http://dbpedia.org/ontology/Person> ; <http://dbpedia.org/ontology/deathDate> ?d .
 FILTER(YEAR(?d)={year})
 OPTIONAL {{ ?p <http://xmlns.com/foaf/0.1/name> ?name }}
 OPTIONAL {{ ?p <http://dbpedia.org/ontology/birthDate> ?birth }}
 OPTIONAL {{ ?p <http://dbpedia.org/ontology/deathDate> ?death }}
 OPTIONAL {{ ?p <http://www.w3.org/2000/01/rdf-schema#label> ?zh FILTER(langMatches(lang(?zh), 'zh')) }}
}} LIMIT 8000'''


def fetch_year(year, retries=4):
    q = TEMPLATE.format(year=year)
    delay = 8
    for attempt in range(1, retries + 1):
        try:
            t0 = time.time()
            r = requests.get(
                ENDPOINT,
                params={'query': q, 'format': 'json'},
                timeout=300,
                headers={'User-Agent': UA},
            )
            if r.status_code == 200:
                data = r.json()['results']['bindings']
                print(f'  [{year}] 第{attempt}次成功: {len(data)} 条, {time.time()-t0:.1f}s', flush=True)
                return data
            print(f'  [{year}] HTTP {r.status_code}, 重试 {attempt}/{retries}', flush=True)
        except Exception as e:
            print(f'  [{year}] 失败 {attempt}/{retries}: {str(e)[:100]}', flush=True)
        if attempt < retries:
            time.sleep(delay)
            delay *= 2
    return None


def fetch_one(year):
    """供并发调用：已完成则跳过，否则拉取并落盘。"""
    out = os.path.join(OUT_DIR, f'{year}.json')
    if os.path.exists(out):
        try:
            n = len(json.load(open(out, encoding='utf-8')))
            if n > 0:
                return year, n, 'skip'
        except Exception:
            pass
    print(f'[{year}] 开始拉取...', flush=True)
    data = fetch_year(year)
    if data is None:
        open(out + '.failed', 'w').write('failed')
        return year, 0, 'failed'
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False)
    return year, len(data), 'ok'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--workers', type=int, default=3)
    args = ap.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)
    years = list(range(2000, 2013))
    if args.dry_run:
        years = [2000]

    ok = failed = 0
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(fetch_one, y): y for y in years}
        for fut in as_completed(futs):
            y, n, status = fut.result()
            if status == 'failed':
                failed += 1
                print(f'[{y}] 失败', flush=True)
            else:
                ok += 1
                print(f'[{y}] {status} {n} 条', flush=True)

    done = sum(1 for y in years if os.path.exists(os.path.join(OUT_DIR, f'{y}.json')))
    print(f'\n完成 {done}/{len(years)} 年（成功 {ok}，失败 {failed}）', flush=True)


if __name__ == '__main__':
    main()
