#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""生成「生命之夜」活动总海报（1600×2133，沿用嘉宾海报模板配色与简笔画）。"""
import base64
import importlib.util
import json
from pathlib import Path
import qrcode
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SITE = ROOT.parent
ARTIFACT = Path('/root/.codebuddy/artifact/2f8a7d30-9c21-4f0b-1d7d-d7f7e664a000')
OUT = ROOT / 'life-night-event-poster.png'
WEB_QR = SITE / 'assets' / 'life-night-web-qr.png'
GROUP_QR = SITE / 'assets' / 'life-night-group-qr.png'
PAN_QR = SITE / 'assets' / 'life-night-pan-qr.png'
INVITE_URL = 'https://www.wholeftus.today/life-night-invite.html'
PAN_URL = 'https://pan.baidu.com/s/1nB6oAqVN_A4eluuqBPfC4Q?pwd=d1w9'


def load_poster_lib():
    spec = importlib.util.spec_from_file_location('bp', ROOT / 'build_poster.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make_web_qr():
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=12, border=2)
    qr.add_data(INVITE_URL)
    qr.make(fit=True)
    qr.make_image(fill_color='#2A2018', back_color='#FFFFFF').save(WEB_QR)
    return WEB_QR


def make_background(bp, cfg):
    bg = bp.make_gradient(cfg)
    bg = bp.add_texture(bg, cfg['texture'], cfg)
    bg = bp.add_grain(bg.convert('RGB'), cfg['grain']).convert('RGBA')
    colors = bp.theme_colors(cfg)
    colors['textureScale'] = 0.65
    bg = bp.add_boardgame_doodles(bg, colors)
    bg = bp.add_hospice_doodles(bg, colors)
    bg = bp.add_improv_doodles(bg, colors)
    bg = bp.add_cafe_doodles(bg, colors)
    return bg


def data_uri(path):
    ext = path.suffix.lower().lstrip('.')
    mime = 'jpeg' if ext in ('jpg', 'jpeg') else ext
    return 'data:image/' + mime + ';base64,' + base64.b64encode(path.read_bytes()).decode()


def build_html(bg_uri, group_uri, web_uri, pan_uri):
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Ma+Shan+Zheng&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1600px;height:2133px;overflow:hidden}}
body{{font-family:"Noto Serif CJK SC","Songti SC",serif;color:#2A2018;
  background:#EDE0C8 url("{bg_uri}") center/cover no-repeat}}
.sheet{{position:relative;width:1600px;height:2133px;padding:64px 78px 52px;display:flex;flex-direction:column}}
.serif{{font-family:"Noto Serif CJK SC","Songti SC",serif}}
.mono{{font-family:"Noto Sans Mono CJK SC",Menlo,Consolas,monospace}}
.sans{{font-family:"Noto Sans CJK SC","PingFang SC",sans-serif}}

.top-mark{{display:flex;justify-content:space-between;align-items:center;font-size:20px;
  letter-spacing:.28em;color:#8B7965;border-bottom:1px solid #C7B294;padding-bottom:16px}}
.top-mark .right{{font-family:"Noto Sans Mono CJK SC",monospace;font-size:18px;letter-spacing:.14em}}
.title{{text-align:center;margin:34px 0 10px}}
.title h1{{font-family:"Ma Shan Zheng","Noto Serif CJK SC",cursive;font-weight:400;
  font-size:168px;line-height:1.05;letter-spacing:18px;color:#2A2018}}
.title .en{{font-family:"Noto Sans Mono CJK SC",monospace;font-size:19px;letter-spacing:.42em;
  color:#8B7965;margin-top:14px}}
.date-line{{text-align:center;font-size:30px;letter-spacing:.14em;color:#8C4630;margin:22px 0 26px;font-weight:600}}
.hash-row{{display:flex;align-items:center;justify-content:center;gap:26px;margin-bottom:26px}}
.hash{{background:#B45A3F;color:#FFF9F0;font-family:"Noto Sans Mono CJK SC",monospace;
  font-size:38px;letter-spacing:.08em;padding:10px 30px}}
.hash-note{{font-family:"Noto Sans CJK SC",sans-serif;font-size:24px;color:#57483A;letter-spacing:.04em}}
.lead{{background:rgba(247,241,229,.74);border-left:3px solid #B45A3F;padding:24px 30px;
  font-size:28px;line-height:1.9;color:#57483A;margin-bottom:34px}}
.lead em{{font-style:normal;color:#2A2018;font-weight:600}}

.sec-head{{display:flex;align-items:baseline;gap:18px;margin-bottom:16px}}
.sec-head .k{{font-family:"Noto Sans Mono CJK SC",monospace;font-size:18px;letter-spacing:.22em;color:#B45A3F}}
.sec-head h2{{font-size:36px;font-weight:600;letter-spacing:.06em;color:#2A2018}}
.sec-head .rule{{flex:1;height:1px;background:#C7B294}}

.steps{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:36px}}
.step{{background:rgba(247,241,229,.78);border:1px solid #C7B294;padding:24px 22px 26px;min-height:204px}}
.step .no{{font-family:"Noto Sans Mono CJK SC",monospace;font-size:17px;letter-spacing:.16em;color:#B45A3F;margin-bottom:10px}}
.step h3{{font-size:26px;font-weight:600;margin-bottom:8px;color:#2A2018}}
.step p{{font-family:"Noto Sans CJK SC",sans-serif;font-size:20px;line-height:1.65;color:#57483A}}
.step strong{{color:#8C4630}}

.cards{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-bottom:34px}}
.card{{background:rgba(247,241,229,.80);border:1px solid #C7B294;padding:26px 26px;display:flex;gap:20px;align-items:center}}
.card .txt{{flex:1;min-width:0}}
.card .txt h3{{font-size:29px;font-weight:600;margin-bottom:10px;color:#2A2018}}
.card .txt p{{font-family:"Noto Sans CJK SC",sans-serif;font-size:20px;line-height:1.7;color:#57483A;margin-bottom:8px}}
.card .txt .small{{font-size:17px;line-height:1.6;color:#8B7965;margin-bottom:0}}
.qr{{width:214px;height:214px;flex:0 0 214px;background:#fff;border:1px solid #C7B294;padding:8px}}
.qr img{{width:100%;height:100%;display:block}}
.qr-cap{{font-family:"Noto Sans Mono CJK SC",monospace;font-size:15px;letter-spacing:.08em;
  color:#8B7965;text-align:center;margin-top:6px}}
.qr-wrap{{flex:0 0 214px}}
.tags{{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}}
.tags span{{border:1px solid #C7B294;background:#FFFDF8;padding:3px 9px;font-family:"Noto Sans CJK SC",sans-serif;
  font-size:16px;color:#57483A}}
.drive{{border-top:1px solid #DCCBB1;padding-top:10px;margin-top:8px}}
.drive code{{display:block;font-family:"Noto Sans Mono CJK SC",monospace;font-size:14px;
  line-height:1.55;color:#2A2018;white-space:nowrap}}
.drive .pwd{{font-family:"Noto Sans CJK SC",sans-serif;font-size:17px;color:#8C4630;margin-top:4px}}

.web-band{{background:rgba(247,241,229,.84);border:1px solid #C7B294;padding:24px 28px;
  display:flex;align-items:center;gap:26px}}
.web-band .qr{{width:210px;height:210px;flex:0 0 210px}}
.web-band .info h3{{font-size:30px;font-weight:600;margin-bottom:10px;color:#2A2018}}
.web-band .info p{{font-family:"Noto Sans CJK SC",sans-serif;font-size:21px;line-height:1.7;color:#57483A}}
.web-band .info .url{{font-family:"Noto Sans Mono CJK SC",monospace;font-size:18px;color:#8C4630;margin-top:8px}}

.foot{{display:flex;justify-content:space-between;align-items:center;margin-top:auto;
  padding-top:14px;border-top:1px solid #C7B294;font-size:18px;color:#8B7965;letter-spacing:.06em}}
.foot .names{{font-size:16px;letter-spacing:.04em}}
</style></head>
<body><div class="sheet">

  <div class="top-mark"><span>冥冥之中 · 生命之夜</span><span class="right">ONE NIGHT / 2026</span></div>

  <div class="title">
    <h1>生命之夜</h1>
    <div class="en">ONE NIGHT · 4 HOURS · 8 GUESTS</div>
  </div>
  <div class="date-line">2026.12.31 · 20:00 全网媒体同步发布</div>

  <div class="hash-row">
    <div class="hash">#生命之夜</div>
    <div class="hash-note">全网搜索关键词 · 4 小时 · 8 位嘉宾</div>
  </div>

  <div class="lead">
    今天又到了一年最后一天了，可是一些伙伴却永远停留在了 2026 年。<br>
    忙忙碌碌的一年，我们是时候想一想：<em>我是谁？我们从哪里来，我们终将到哪里去？</em><br>
    面对生命，到底有哪些问题值得讨论？把这些分享连在一起，就是今晚的「生命之夜」。
  </div>

  <div class="sec-head"><span class="k">01</span><h2>参与方式</h2><div class="rule"></div></div>
  <div class="steps">
    <div class="step"><div class="no">STEP 01</div><h3>20:00 全网发布</h3>
      <p>不用领票、不用预约，打开常用平台即可观看。</p></div>
    <div class="step"><div class="no">STEP 02</div><h3>搜 #生命之夜</h3>
      <p>搜索关键词，看到不同伙伴发布的<strong>议题视频</strong>。</p></div>
    <div class="step"><div class="no">STEP 03</div><h3>把你的思考带进来</h3>
      <p>欢迎把关于生命思考的视频带入社群，或带话题自行发布。</p></div>
  </div>

  <div class="cards">
    <div class="card">
      <div class="txt">
        <h3>02 · 加入交流社群</h3>
        <p>讨论生命议题、交换观看信息，也接收大家剪好的视频片段。</p>
        <p class="small">群聊：生命之夜·生命教育｜死亡议题活动<br>二维码 1 月 7 日前有效，过期可搜 #生命之夜 获取最新入群方式</p>
      </div>
      <div class="qr-wrap"><div class="qr"><img src="{group_uri}" alt="微信群二维码"></div>
        <div class="qr-cap">扫码加入交流社群</div></div>
    </div>
    <div class="card">
      <div class="txt">
        <h3>03 · 共创传播</h3>
        <p>任何人关注生命教育议题，都欢迎用自媒体账号发布活动素材（已获嘉宾授权）。</p>
        <div class="tags"><span>公众号</span><span>小红书</span><span>抖音</span><span>微博</span><span>小宇宙</span><span>B站</span></div>
        <div class="drive">
          <code>pan.baidu.com/s/1nB6oAqVN_A4eluuqBPfC4Q?pwd=d1w9</code>
          <div class="pwd">提取码 d1w9 · 有效期至 2027-01-30 · 微信长按识别获取文件</div>
        </div>
      </div>
      <div class="qr-wrap"><div class="qr"><img src="{pan_uri}" alt="百度网盘素材二维码"></div>
        <div class="qr-cap">微信长按识别获取素材</div></div>
    </div>
  </div>

  <div class="web-band">
    <div class="qr"><img src="{web_uri}" alt="活动网页二维码"></div>
    <div class="info">
      <h3>扫码打开「生命之夜」活动网页</h3>
      <p>查看八位嘉宾海报、完整活动介绍、参与方式、交流社群与素材下载。</p>
      <div class="url">{INVITE_URL}</div>
    </div>
  </div>

  <div class="foot">
    <span>冥冥之中团队 · 记住你终将离去</span>
    <span class="names">宋敏 · 顾洋 · 高娜（语嫣）· 谭梦醒 · 周悦（眀砂）· 卢林 · Bella（小刘）· 一苇</span>
  </div>
</div></body></html>'''


def main():
    bp = load_poster_lib()
    data = json.loads((ROOT / 'guests.json').read_text())
    cfg = dict(bp.DEFAULTS)
    cfg.update({k: v for k, v in data['_template'].items() if k in bp.DEFAULTS})
    bg = make_background(bp, cfg)
    bg_path = ARTIFACT / 'event-poster-bg.png'
    bg.save(bg_path)
    make_web_qr()
    html = build_html(data_uri(bg_path), data_uri(GROUP_QR), data_uri(WEB_QR), data_uri(PAN_QR))
    html_path = ARTIFACT / 'event-poster.html'
    html_path.write_text(html)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={'width': bp.W, 'height': bp.H}, device_scale_factor=1)
        page.goto(html_path.as_uri(), wait_until='load')
        page.evaluate('document.fonts.ready')
        page.wait_for_timeout(1800)
        page.screenshot(path=str(OUT))
        browser.close()
    print('完成 →', OUT, OUT.stat().st_size, 'bytes')


if __name__ == '__main__':
    main()
