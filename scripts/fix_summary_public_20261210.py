import json, re, shutil
from datetime import datetime
from pathlib import Path

BASE = Path('/workspace/memento-web')
ARCHIVE = BASE / 'archive-data/2026.js'
DEATHS = BASE / 'data/deaths.js'
PREVIEW = BASE / 'data/deaths-preview.js'
REST = BASE / 'data/deaths-rest.js'


def load(path, var):
    s = path.read_text(encoding='utf-8')
    return json.loads(re.search(rf'window\.{var}\s*=\s*(\[.*\]|\{{.*\}})\s*;?\s*$', s, re.S).group(1))


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':'))


def backup():
    stamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    for path in (ARCHIVE, DEATHS, PREVIEW, REST):
        target = Path(str(path) + '.before-summary-public-fix-' + stamp)
        shutil.copy2(path, target)
        print('备份:', target)


def main():
    arr = load(ARCHIVE, 'ARCHIVE_2026')
    deaths = load(DEATHS, 'DEATHS_DATA')
    cols = deaths['cols']
    idx_id = cols.index('id')
    idx_summary = cols.index('summary')

    summary_fix = {}
    for r in arr:
        old_summary = r.get('summaryCN') or ''
        identity = r.get('identityCN') or ''
        bio = r.get('bio') or ''
        if '公众人物' not in old_summary or '公众人物' in identity:
            continue
        first_para = bio.split('\n\n', 1)[0].strip()
        if not first_para or identity not in first_para:
            continue
        if first_para == old_summary:
            continue
        summary_fix[r['id']] = first_para
        r['summaryCN'] = first_para

    print('待修摘要:', len(summary_fix))
    assert len(summary_fix) == 15, len(summary_fix)

    updated = 0
    for row in deaths['rows']:
        new_summary = summary_fix.get(row[idx_id])
        if new_summary is not None:
            row[idx_summary] = new_summary
            updated += 1
    print('deaths 已更新:', updated)
    assert updated == len(summary_fix)

    backup()

    ARCHIVE.write_text('// 2026 年逝世人物（按日期降序；公众人物身份与领域字段清理）\n' + 'window.ARCHIVE_2026 = ' + dump(arr) + ';\n', encoding='utf-8')
    DEATHS.write_text('window.DEATHS_DATA = ' + dump(deaths) + ';\n', encoding='utf-8')
    PREVIEW.write_text('window.DEATHS_PREVIEW = ' + dump({
        'cols': cols,
        'rows': deaths['rows'][:50],
        'meta': {'total': len(deaths['rows']), 'count': 50},
    }) + ';\n', encoding='utf-8')
    REST.write_text('window.DEATHS_REST = ' + dump({
        'cols': cols,
        'rows': deaths['rows'][50:],
    }) + ';\n', encoding='utf-8')

    print('摘要补修完成')


if __name__ == '__main__':
    main()
