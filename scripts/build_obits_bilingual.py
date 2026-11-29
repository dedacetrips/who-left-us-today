# -*- coding: utf-8 -*-
"""把中文原文固化为 textCN，英文译文写入 textEn，生成双语讣告库。

输入：
  data/obits.js                      当前讣告库（text 为中文原文）
  data/obits_en_translations.json    id -> 英文译文
输出：
  data/obits.js                      写回：textCN=中文原文, text=中文原文(兼容主站), textEn=英文译文
  备份：data/obits.js.before-bilingual-*.js

字段约定：
  text   中文原文（主站 index.html 纯中文，继续读此字段）
  textCN 中文原文（归档页中文模式读取，语义明确）
  textEn 英文译文（归档页英文模式读取）

幂等：若条目已有 textCN 则沿用；text/textCN 始终为中文原文，仅更新 textEn。
"""
import json, os, shutil, datetime
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OBITS = os.path.join(BASE, 'data', 'obits.js')
TRANS = os.path.join(BASE, 'data', 'obits_en_translations.json')


def read_obits():
    src = open(OBITS, encoding='utf-8').read()
    return json.loads(src[src.index('{'):src.rindex('}') + 1])


def write_obits(data):
    header = ('// 讣告原文库：按人物 id 索引，页面在打开详情时懒加载本文件\n'
              '// level: 官方完整讣告 / 官方发布·媒体节选 / 无公开讣告\n'
              '// text: 中文原文（兼容主站）；textCN: 中文原文；textEn: 英文译文\n')
    body = json.dumps(data, ensure_ascii=False, indent=1)
    open(OBITS, 'w', encoding='utf-8').write(header + 'window.OBITS = ' + body + ';\n')


def main():
    data = read_obits()
    trans = json.load(open(TRANS, encoding='utf-8'))
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    shutil.copy(OBITS, OBITS + '.before-bilingual-' + stamp)

    missing = [k for k in data if k not in trans or not trans[k].strip()]
    if missing:
        raise SystemExit('缺少英文译文: ' + str(missing))

    updated = 0
    for k, v in data.items():
        cn = (v.get('textCN') or v.get('text') or '').strip()
        v['textCN'] = cn
        v['text'] = cn
        v['textEn'] = trans[k].strip()
        updated += 1

    write_obits(data)
    print(f'写回 {updated} 条；备份 {os.path.basename(OBITS)}.before-bilingual-{stamp}')
    chk = read_obits()
    assert all(x.get('textCN') and x.get('text') and x.get('textEn') for x in chk.values())
    print('复核通过：全部条目均含 text / textCN / textEn')


if __name__ == '__main__':
    main()
