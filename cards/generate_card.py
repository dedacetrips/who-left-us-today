# -*- coding: utf-8 -*-
"""人物档案卡片生成器（样张阶段）：读取 data/deaths.js 的人物，渲染竖版分享卡片。"""
import json, html, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
DATA = ROOT.parent / "data" / "deaths.js"

SERIF = '"Noto Serif CJK SC","Songti SC",serif'
SANS = '"Noto Sans CJK SC","PingFang SC",sans-serif'
MONO = '"SF Mono",Menlo,Consolas,monospace'

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:__HEIGHT__px;overflow:hidden;background:#000;color:#fff;
  font-family:%s;-webkit-font-smoothing:antialiased;position:relative}
.noise{position:absolute;inset:0;pointer-events:none;opacity:.5;z-index:2;
  background-image:url("data:image/svg+xml,%%3Csvg xmlns='http://www.w3.org/2000/svg'%%3E%%3Cfilter id='n'%%3E%%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3'%%3C/filter%%3E%%3Crect width='100%%25' height='100%%25' filter='url(%%23n)' opacity='0.06'%%3C/svg%%3E%%3C/svg%%3E")}
.deco{position:absolute;inset:0;z-index:0;pointer-events:none}
""" % SANS


def load_person(pid):
    s = DATA.read_text(encoding="utf-8")
    d = json.loads(re.search(r"window\.DEATHS_DATA\s*=\s*(\{.*\})", s, re.S).group(1))
    cols = d["cols"]
    for row in d["rows"]:
        r = dict(zip(cols, row))
        if r.get("id") == pid:
            return r
    raise SystemExit(f"未找到人物 {pid}")


def esc(x):
    return html.escape(str(x or ""))


def birth_year(p):
    m = re.search(r"(1[89]\d{2}|20\d{2})\s*年\s*生", p.get("bio", ""))
    return m.group(1) if m else ""


def date_cn(p):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", p.get("date", ""))
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else ("", "", "")


def clip(text, n):
    return text[:n] + ("…" if len(text) > n else "")


def render(css, body, out, height=1920, deco=""):
    base = BASE_CSS.replace("__HEIGHT__", str(height))
    page_html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{base}{css}</style></head><body>{deco}{body}<div class='noise'></div></body></html>"
    tmp = ROOT / ".tmp-card.html"
    tmp.write_text(page_html, encoding="utf-8")
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        pg = b.new_page(viewport={"width": 1080, "height": height}, device_scale_factor=1)
        pg.goto(tmp.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        pg.screenshot(path=str(ROOT / out))
        b.close()
    tmp.unlink()
    print("已生成", out)


# ─────────────────────────── A：还原详情版 ───────────────────────────
def style_a(p):
    y, mo, day = date_cn(p)
    first = p["name"].replace("·", "")[0]
    cause = p.get("causeOfDeath") or "未详"
    css = f"""
    .wrap{{position:relative;z-index:1;padding:88px 84px;height:100%;display:flex;flex-direction:column}}
    .top{{display:flex;justify-content:space-between;align-items:center;font-family:{MONO};
      font-size:19px;letter-spacing:.24em;color:#888;padding-bottom:26px;border-bottom:1px solid #333}}
    .top .date{{letter-spacing:.08em;color:#666}}
    .head{{display:flex;gap:34px;align-items:flex-start;margin-top:58px}}
    .mono{{width:190px;height:190px;border:1.5px solid #fff;display:grid;place-items:center;flex:0 0 190px;
      font-family:{SERIF};font-size:104px;line-height:1}}
    .h-meta{{padding-top:4px;min-width:0}}
    .h1{{font-family:{SERIF};font-size:70px;font-weight:400;line-height:1.2;letter-spacing:.02em;margin-bottom:12px}}
    .orig{{font-family:{MONO};font-size:23px;color:#8f8f8f;letter-spacing:.02em;margin-bottom:16px}}
    .role{{font-family:{SERIF};font-size:25px;line-height:1.6;color:#d6d6d6}}
    .summary{{font-family:{SERIF};font-size:27px;line-height:1.85;color:#d6d6d6;
      padding-left:22px;border-left:2px solid #444;margin:52px 0 0}}
    .facts{{display:grid;grid-template-columns:1fr 1fr;margin-top:56px;border-top:1px solid #333;border-bottom:1px solid #333}}
    .fact{{padding:26px 20px 28px 0;border-bottom:1px solid #262626}}
    .fact:nth-child(odd){{border-right:1px solid #262626;padding-right:20px}}
    .fact:nth-child(even){{padding-left:34px}}
    .fact:nth-last-child(-n+2){{border-bottom:0}}
    .fk{{font-family:{MONO};font-size:17px;letter-spacing:.14em;color:#666;display:block;margin-bottom:12px}}
    .fv{{font-family:{SERIF};font-size:38px;color:#fff}}
    .bio{{font-family:{SERIF};font-size:25px;line-height:2;color:#b8b8b8;margin-top:48px;text-align:justify}}
    .points{{margin-top:40px}}
    .plab{{font-family:{MONO};font-size:17px;letter-spacing:.16em;color:#666;margin-bottom:18px}}
    .pt{{display:flex;gap:16px;margin-bottom:14px;font-family:{SERIF};font-size:23px;line-height:1.7;color:#b8b8b8}}
    .pt i{{font-family:{MONO};font-size:16px;color:#666;font-style:normal;padding-top:7px;flex:0 0 30px}}
    .foot{{margin-top:auto;padding-top:30px;border-top:1px solid #333;display:flex;justify-content:space-between;align-items:flex-end}}
    .foot .brand{{font-family:{SERIF};font-size:25px;letter-spacing:.04em}}
    .foot .url{{font-family:{MONO};font-size:18px;letter-spacing:.06em;color:#666}}
    """
    body = f"""
    <div class="wrap">
      <div class="top"><span>WHO LEFT US . TODAY</span><span class="date">{y}.{mo:02d}.{day:02d}</span></div>
      <div class="head">
        <div class="mono">{esc(first)}</div>
        <div class="h-meta">
          <div class="h1">{esc(p['name'])}</div>
          <div class="orig">{esc(p.get('nameOrig',''))}</div>
          <div class="role">{esc(p.get('identity',''))}</div>
        </div>
      </div>
      <p class="summary">{esc(p.get('summary',''))}</p>
      <div class="facts">
        <div class="fact"><span class="fk">卒日</span><span class="fv">{mo}.{day}</span></div>
        <div class="fact"><span class="fk">享年</span><span class="fv">{p.get('age','')} 岁</span></div>
        <div class="fact"><span class="fk">国家地区</span><span class="fv">{esc(p.get('country',''))}</span></div>
        <div class="fact"><span class="fk">死因</span><span class="fv">{esc(cause)}</span></div>
      </div>
      <p class="bio">{esc(p.get('bio',''))}</p>
      <div class="points">
        <div class="plab">生平要点 / KEY FACTS</div>
        {''.join(f'<div class="pt"><i>{i+1:02d}</i><span>{esc(clip(f, 42))}</span></div>' for i,f in enumerate(p.get('facts',[])[:3]))}
      </div>
      <div class="foot">
        <span class="brand">今天谁离开了我们</span>
        <span class="url">wholeleftus.today</span>
      </div>
    </div>"""
    return css, body


# ─────────────────────────── B：极简大字版 ───────────────────────────
def style_b(p, portrait="none"):
    y, mo, day = date_cn(p)
    by = birth_year(p)
    portrait_path = "assets/portraits/" + p["id"] + ".webp"
    img = f'<img class="face" src="../{portrait_path}" alt="{esc(p["name"])}">' if portrait != "none" and p.get("portrait") else ""

    face_css = {
        "none": "",
        "left": """
        .head{display:flex;align-items:center;gap:34px}
        .face{width:190px;height:190px;object-fit:contain;flex:0 0 190px;
          border:1px solid #444;padding:8px}
        .mid{margin-top:0}
        """,
        "top": """
        .top{text-align:center}
        .face{width:230px;height:230px;object-fit:contain;display:block;margin:0 auto 44px;
          border:1px solid #444;padding:10px}
        .mid{text-align:center;margin-top:0}
        .mid .orig,.mid .role,.mid .summary{margin-left:auto;margin-right:auto}
        .years .dash{margin:0 8px}
        .rule{margin-left:auto;margin-right:auto}
        .facts{justify-content:center}
        """,
    }[portrait]

    css = f"""
    .wrap{{position:relative;z-index:1;padding:80px 84px;height:100%;display:flex;flex-direction:column;justify-content:space-between}}
    .top{{font-family:{MONO};font-size:18px;letter-spacing:.26em;color:#777}}
    .mid{{margin-top:-10px}}
    .name{{font-family:{SERIF};font-size:116px;font-weight:400;line-height:1.15;letter-spacing:.01em;margin-bottom:16px}}
    .orig{{font-family:{MONO};font-size:28px;color:#888;letter-spacing:.03em;margin-bottom:30px}}
    .years{{font-family:{MONO};font-size:60px;letter-spacing:.02em;color:#fff;line-height:1.1;margin-bottom:4px}}
    .years .dash{{color:#666;font-size:46px;margin:0 12px}}
    .rule{{width:110px;height:2px;background:#fff;margin:26px 0 30px}}
    .role{{font-family:{SERIF};font-size:27px;line-height:1.6;color:#a8a8a8;margin-bottom:26px}}
    .summary{{font-family:{SERIF};font-size:29px;line-height:1.85;color:#cfcfcf;max-width:830px}}
    .facts{{display:flex;gap:56px;margin-top:38px;font-family:{MONO};font-size:19px;color:#888;letter-spacing:.06em}}
    .facts b{{color:#fff;font-weight:400;font-family:{SERIF};font-size:26px;margin-left:10px}}
    .foot{{border-top:1px solid #333;padding-top:26px;display:flex;justify-content:space-between;align-items:flex-end}}
    .foot .brand{{font-family:{SERIF};font-size:26px;letter-spacing:.04em}}
    .foot .url{{font-family:{MONO};font-size:18px;color:#666}}
    {face_css}
    """
    if portrait == "left":
        head = f'<div class="head">{img}<div><div class="name">{esc(p["name"])}</div><div class="orig">{esc(p.get("nameOrig",""))}</div></div></div>'
        mid = f"""
        {head}
        <div class="years">{by or '——'}<span class="dash">—</span>{y}</div>
        <div class="rule"></div>
        <div class="role">{esc(p.get('identity',''))}</div>
        <p class="summary">{esc(p.get('summary',''))}</p>
        <div class="facts">
          <span>卒日<b>{mo}.{day}</b></span>
          <span>享年<b>{p.get('age','')} 岁</b></span>
          <span>国家<b>{esc(p.get('country',''))}</b></span>
        </div>"""
    elif portrait == "top":
        mid = f"""
        {img}
        <div class="name">{esc(p['name'])}</div>
        <div class="orig">{esc(p.get('nameOrig',''))}</div>
        <div class="years">{by or '——'}<span class="dash">—</span>{y}</div>
        <div class="rule"></div>
        <div class="role">{esc(p.get('identity',''))}</div>
        <p class="summary">{esc(p.get('summary',''))}</p>
        <div class="facts">
          <span>卒日<b>{mo}.{day}</b></span>
          <span>享年<b>{p.get('age','')} 岁</b></span>
          <span>国家<b>{esc(p.get('country',''))}</b></span>
        </div>"""
    else:
        mid = f"""
        <div class="name">{esc(p['name'])}</div>
        <div class="orig">{esc(p.get('nameOrig',''))}</div>
        <div class="years">{by or '——'}<span class="dash">—</span>{y}</div>
        <div class="rule"></div>
        <div class="role">{esc(p.get('identity',''))}</div>
        <p class="summary">{esc(p.get('summary',''))}</p>
        <div class="facts">
          <span>卒日<b>{mo}.{day}</b></span>
          <span>享年<b>{p.get('age','')} 岁</b></span>
          <span>国家<b>{esc(p.get('country',''))}</b></span>
        </div>"""
    body = f"""
    <div class="wrap">
      <div class="top">WHO LEFT US . TODAY&nbsp;&nbsp;/&nbsp;&nbsp;{y}.{mo:02d}.{day:02d}</div>
      <div class="mid">
        {mid}
      </div>
      <div class="foot">
        <span class="brand">今天谁离开了我们</span>
        <span class="url">wholeleftus.today</span>
      </div>
    </div>"""
    return css, body


# ─────────────────────────── C：档案票据版 ───────────────────────────
def style_c(p):
    y, mo, day = date_cn(p)
    first = p["name"].replace("·", "")[0]
    cause = p.get("causeOfDeath") or "未详"
    css = f"""
    .wrap{{position:relative;z-index:1;margin:60px 60px 0;height:1800px;border:1px solid #444;padding:56px 58px;display:flex;flex-direction:column}}
    .corner{{position:absolute;width:26px;height:26px;border-color:#fff;border-style:solid}}
    .c1{{top:-1px;left:-1px;border-width:2px 0 0 2px}} .c2{{top:-1px;right:-1px;border-width:2px 2px 0 0}}
    .c3{{bottom:-1px;left:-1px;border-width:0 0 2px 2px}} .c4{{bottom:-1px;right:-1px;border-width:0 2px 2px 0}}
    .top{{display:flex;justify-content:space-between;align-items:center;font-family:{MONO};font-size:17px;letter-spacing:.2em;color:#888}}
    .top .no{{color:#fff}}
    .head{{display:flex;align-items:center;gap:30px;margin-top:64px;padding-bottom:42px;border-bottom:2px solid #fff}}
    .mono{{width:150px;height:150px;border:1px solid #666;display:grid;place-items:center;font-family:{SERIF};font-size:86px;flex:0 0 150px}}
    .h1{{font-family:{SERIF};font-size:64px;line-height:1.2;font-weight:400}}
    .orig{{font-family:{MONO};font-size:21px;color:#888;margin-top:8px}}
    .section{{margin-top:42px}}
    .lab{{font-family:{MONO};font-size:16px;letter-spacing:.2em;color:#666;margin-bottom:16px}}
    .summary{{font-family:{SERIF};font-size:29px;line-height:1.85;color:#e6e6e6}}
    .grid{{display:grid;grid-template-columns:1fr 1fr;gap:0;margin-top:44px;border:1px solid #333}}
    .cell{{padding:24px 22px;border-bottom:1px solid #333}}
    .cell:nth-child(odd){{border-right:1px solid #333}}
    .cell:nth-last-child(-n+2){{border-bottom:0}}
    .ck{{font-family:{MONO};font-size:15px;letter-spacing:.14em;color:#666;margin-bottom:10px}}
    .cv{{font-family:{SERIF};font-size:34px;color:#fff}}
    .lab2{{font-family:{MONO};font-size:15px;letter-spacing:.18em;color:#666;margin:40px 0 16px}}
    .pt{{display:flex;gap:14px;margin-bottom:13px;font-family:{SERIF};font-size:21px;line-height:1.7;color:#a8a8a8}}
    .pt i{{font-family:{MONO};font-size:14px;color:#666;font-style:normal;padding-top:6px;flex:0 0 28px}}
    .bio{{font-family:{SERIF};font-size:22px;line-height:1.95;color:#a8a8a8;margin-top:42px;text-align:justify}}
    .foot{{margin-top:auto;border-top:1px dashed #444;padding-top:24px;display:flex;justify-content:space-between;align-items:flex-end}}
    .foot .brand{{font-family:{SERIF};font-size:24px;letter-spacing:.04em}}
    .foot .url{{font-family:{MONO};font-size:17px;color:#666}}
    .stamp{{font-family:{SERIF};font-size:19px;color:#666;border:1px solid #444;padding:8px 14px;letter-spacing:.1em}}
    """
    body = f"""
    <div class="wrap">
      <i class="corner c1"></i><i class="corner c2"></i><i class="corner c3"></i><i class="corner c4"></i>
      <div class="top"><span class="no">ARCHIVE / {p['date'].replace('-','')}</span><span>WHO LEFT US . TODAY</span></div>
      <div class="head">
        <div class="mono">{esc(first)}</div>
        <div><div class="h1">{esc(p['name'])}</div><div class="orig">{esc(p.get('nameOrig',''))}</div></div>
      </div>
      <div class="section"><div class="lab">IDENTITY / 身份</div><div class="summary">{esc(p.get('identity',''))}</div></div>
      <div class="grid">
        <div class="cell"><div class="ck">卒日 DATE</div><div class="cv">{y}.{mo:02d}.{day:02d}</div></div>
        <div class="cell"><div class="ck">享年 AGE</div><div class="cv">{p.get('age','')} 岁</div></div>
        <div class="cell"><div class="ck">国家地区 REGION</div><div class="cv">{esc(p.get('country',''))}</div></div>
        <div class="cell"><div class="ck">死因 CAUSE</div><div class="cv">{esc(cause)}</div></div>
      </div>
      <div class="lab2">生平要点 / KEY FACTS</div>
      {''.join(f'<div class="pt"><i>{i+1:02d}</i><span>{esc(clip(f, 44))}</span></div>' for i,f in enumerate(p.get('facts',[])[:3]))}
      <div class="foot">
        <div><div class="brand">今天谁离开了我们</div><div class="url" style="margin-top:6px">wholeleftus.today</div></div>
        <div class="stamp">IN MEMORIAM</div>
      </div>
    </div>"""
    return css, body


# ─────────────────────────── 背景线条装饰层 ───────────────────────────
def deco_lines(kind, height):
    """返回 SVG 线条层（绝对定位、低透明、在文字下层）。"""
    W, H = 1080, height
    if kind == "diagonal":
        # 斜向细线：呼应海报的利落切割感
        lines = [
            (-200, 1350, 1300, 120, 2, .22), (-200, 1460, 1300, 230, 1, .14),
            (-200, 1550, 1300, 320, 1, .10), (-100, 250, 700, 1250, 1, .10),
            (760, 1600, 1300, 1050, 1, .12),
        ]
        s = "".join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-opacity="{a}" stroke-width="{w}"/>' for x1,y1,x2,y2,w,a in lines)
    elif kind == "geo":
        # 几何圆弧 + 基准线：纪念碑式的克制几何
        s = f'''
        <circle cx="540" cy="700" r="360" fill="none" stroke="#fff" stroke-opacity=".10" stroke-width="1.5"/>
        <circle cx="540" cy="700" r="520" fill="none" stroke="#fff" stroke-opacity=".06" stroke-width="1"/>
        <line x1="84" y1="300" x2="996" y2="300" stroke="#fff" stroke-opacity=".07" stroke-width="1"/>
        <line x1="84" y1="1150" x2="996" y2="1150" stroke="#fff" stroke-opacity=".07" stroke-width="1"/>
        <line x1="540" y1="120" x2="540" y2="1320" stroke="#fff" stroke-opacity=".05" stroke-width="1"/>'''
    else:  # grid
        s = ""
        for x in range(84, 997, 152):
            s += f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#fff" stroke-opacity=".045" stroke-width="1"/>'
        for y in range(80, H, 152):
            s += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#fff" stroke-opacity=".04" stroke-width="1"/>'
    return f'<svg class="deco" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{s}</svg>'


if __name__ == "__main__":
    pid = sys.argv[1] if len(sys.argv) > 1 else "20261201-warren-buffett"
    p = load_person(pid)
    slug = pid.split("-", 2)[-1]
    for key, fn, h in [("detail", style_a, 1920), ("archive", style_c, 1920)]:
        css, body = fn(p)
        render(css, body, f"card-{slug}-{key}.png", height=h)
    # B 版（3:4）最终：几何圆弧线条 + 头像居上居中
    css, body = style_b(p, portrait="top")
    render(css, body, f"card-{slug}-minimal.png", height=1440, deco=deco_lines("geo", 1440))
    css, body = style_b(p, portrait="left")
    render(css, body, f"card-{slug}-face-left.png", height=1440, deco=deco_lines("geo", 1440))
    print("B 版最终：头像居上居中 + 几何圆弧线条")
