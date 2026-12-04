#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生命之夜分享嘉宾海报 · 一键生成器

把固化的海报流程整合为一步：
  原图 → AI 抠图(rembg) → 白色描边 → 满版放大 + 深灰渐变 + 斜线纹理 + 颗粒
       → 手写标题 / 编号 / 品牌名 / 名字 / 简介 / 社交 → 1600×2133 PNG

用法：
  python3 build_poster.py                # 生成 guests.json 中全部嘉宾
  python3 build_poster.py bella          # 只生成指定嘉宾
  python3 build_poster.py bella --force  # 强制重新抠图（原图有更新时用）

guests.json 字段：
  source        原图文件名（必填，放在 posters/ 下）
  serial        编号，如 S03
  topic         话题，如 死亡咖啡馆
  name          展示名
  bio           简介，用 \n 换行
  socials       社交信息 [{"label":"小红书","value":"..."}, ...]
  topicColor    标题颜色，默认亮玫粉 #FF5C9A
  personHeight  人物放大高度，默认 2180（满版）
  personTop     人物顶部留白，默认 30
  outlineKernel 白色描边核大小，默认 41
  texture       背景纹理：diagonal(默认) / geo / grid / none
  grain         颗粒强度，默认 5
"""
import json, sys, html
from pathlib import Path

import numpy as np
import cv2
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "guests.json"
W, H = 1600, 2133

DEFAULTS = {
    "topicColor": "#FF5C9A",
    "personHeight": 2180,
    "personTop": 30,
    "outlineKernel": 41,
    "texture": "diagonal",
    "grain": 5,
}

# ---------------------------------------------------------------- 文字模板
TPL = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Ma+Shan+Zheng&display=swap" rel="stylesheet">
<style>
@page { size:1600px 2133px; margin:0; }
* { margin:0; padding:0; box-sizing:border-box; }
html,body { width:1600px; height:2133px; margin:0; overflow:hidden; }
body { position:relative; background:#111 url('__PORTRAIT__') center/cover no-repeat;
  font-family:"Noto Serif CJK SC","Songti SC","SimSun",serif; color:#fff; }
.top-shade { position:absolute; inset:0 0 auto 0; height:380px;
  background:linear-gradient(to bottom, rgba(0,0,0,.78) 0%, rgba(0,0,0,.42) 50%, rgba(0,0,0,0) 100%); }
.bottom-shade { position:absolute; left:0; right:0; bottom:0; height:1160px;
  background:linear-gradient(to top, rgba(0,0,0,.94) 0%, rgba(0,0,0,.84) 30%,
  rgba(0,0,0,.62) 58%, rgba(0,0,0,.28) 82%, rgba(0,0,0,0) 100%); }
.brand { position:absolute; bottom:58px; right:62px; font-size:24px; letter-spacing:3px;
  font-weight:400; color:rgba(255,255,255,.92); text-shadow:0 1px 8px rgba(0,0,0,.75); }
.serial { position:absolute; top:68px; right:62px; font-size:26px; letter-spacing:2px;
  color:rgba(255,255,255,.90); text-shadow:0 1px 8px rgba(0,0,0,.75); }
.topic { position:absolute; top:70px; left:0; right:0; text-align:center;
  font-family:"Ma Shan Zheng",cursive; font-size:200px; font-weight:400;
  letter-spacing:8px; color:__TOPIC_COLOR__; text-shadow:0 3px 24px rgba(0,0,0,.60); }
.name { position:absolute; left:60px; top:1360px; font-size:84px; font-weight:600;
  letter-spacing:2px; color:#fff; text-shadow:0 2px 10px rgba(0,0,0,.92), 0 0 22px rgba(0,0,0,.75); }
.rule1 { position:absolute; left:60px; top:1480px; width:1480px; height:2px;
  background:rgba(255,255,255,.50); }
.bio { position:absolute; left:60px; top:1510px; width:1420px; font-size:42px;
  line-height:1.6; font-weight:400; color:rgba(255,255,255,.96); letter-spacing:1px; }
.rule2 { position:absolute; left:60px; top:1690px; width:1480px; height:2px;
  background:rgba(255,255,255,.20); }
.socials { position:absolute; left:60px; top:1725px; font-size:35px; line-height:1.74;
  color:rgba(255,255,255,.95); letter-spacing:1px; }
.socials .row { display:flex; }
.socials .label { width:152px; flex:none; }
.socials .value { color:rgba(255,255,255,.98); }
</style></head><body>
<div class="top-shade"></div><div class="bottom-shade"></div>
<div class="brand">冥冥之中 · 生命之夜</div>
<div class="serial">__SERIAL__</div>
<div class="topic">__TOPIC__</div>
<div class="name">__NAME__</div>
<div class="rule1"></div>
<div class="bio">__BIO__</div>
<div class="rule2"></div>
<div class="socials">__SOCIALS__</div>
</body></html>"""


# ---------------------------------------------------------------- 图像处理
def get_cutout(gid, g, force=False):
    """抠图。已有缓存直接复用；原图更新用 --force 重抠。"""
    cut_path = ROOT / f"{gid}-cutout.png"
    src_path = ROOT / g["source"]
    if cut_path.exists() and not force:
        return Image.open(cut_path).convert("RGBA")
    from rembg import remove, new_session
    session = new_session("isnet-general-use")
    src = Image.open(src_path).convert("RGB")
    cut = remove(src, session=session)
    cut.save(cut_path)
    return cut


def add_outline(cut, kernel):
    """沿轮廓加白色描边，人物转灰度。描边在人物下层。"""
    rgba = np.array(cut)
    alpha = rgba[:, :, 3]
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel, kernel))
    dil = cv2.dilate(alpha, k, iterations=1)
    dil = cv2.GaussianBlur(dil, (0, 0), 2)
    _, dil = cv2.threshold(dil, 118, 255, cv2.THRESH_BINARY)
    ring = np.clip(dil.astype(np.int16) - alpha.astype(np.int16), 0, 255).astype(np.uint8)

    outline = np.zeros_like(rgba)
    outline[:, :, :3] = 255
    outline[:, :, 3] = ring

    gray = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2GRAY)
    gray = cv2.convertScaleAbs(gray, alpha=1.08, beta=-6)
    person = np.zeros_like(rgba)
    person[:, :, :3] = np.stack([gray] * 3, axis=-1)
    person[:, :, 3] = alpha

    layer = Image.fromarray(outline)
    layer.alpha_composite(Image.fromarray(person))
    return layer


def make_gradient():
    arr = np.zeros((H, W, 3), dtype=np.uint8)
    for y in range(H):
        v = int(44 - 16 * (y / H))
        arr[y, :, :] = v
    return Image.fromarray(arr).convert("RGBA")


def add_texture(bg, kind):
    if kind == "none":
        return bg
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if kind == "diagonal":
        for (x1, y1, x2, y2, w, a) in [
            (-200, 1500, 1800, 200, 2, .55), (-200, 1650, 1800, 350, 1, .38),
            (-200, 1730, 1800, 430, 1, .28), (200, 2200, 1900, 900, 1, .35),
            (-100, 480, 1200, 2100, 1, .22),
        ]:
            d.line([(x1, y1), (x2, y2)], fill=(255, 255, 255, int(255 * a)), width=w)
    elif kind == "geo":
        d.polygon([(0, H), (0, int(H * .35)), (W, int(H * .75))], outline=(255, 255, 255, 80))
        d.line([(0, int(H * .35)), (W, int(H * .75))], fill=(255, 255, 255, 100), width=2)
        d.line([(W, int(H * .75)), (W, H)], fill=(255, 255, 255, 80), width=2)
        d.line([(W, 0), (0, H)], fill=(255, 255, 255, 50), width=1)
        d.line([(int(W * .86), 0), (int(W * .86), int(H * .55))], fill=(255, 255, 255, 55), width=1)
    elif kind == "grid":
        for x in range(0, W, 160):
            d.line([(x, 0), (x, H)], fill=(255, 255, 255, 22), width=1)
        for y in range(0, H, 160):
            d.line([(0, y), (W, y)], fill=(255, 255, 255, 18), width=1)
    bg.alpha_composite(layer)
    return bg


def add_grain(img, strength):
    if not strength:
        return img
    a = np.array(img).astype(np.int16)
    n = np.random.normal(0, strength, a.shape[:2])[:, :, None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def build_background(gid, g, person, cfg):
    """纹理画在人物下层，颗粒只作用于背景，人物保持干净。"""
    bg = make_gradient()
    bg = add_texture(bg, cfg["texture"])
    bg = add_grain(bg.convert("RGB"), cfg["grain"]).convert("RGBA")

    th = cfg["personHeight"]
    tw = int(person.width * th / person.height)
    p = person.resize((tw, th), Image.LANCZOS)
    px = (W - tw) // 2
    py = cfg["personTop"]
    bg.alpha_composite(p, (px, py))

    out = ROOT / f"{gid}-bg.jpg"
    bg.convert("RGB").save(out, quality=92)
    return out


# ---------------------------------------------------------------- 渲染
def render(gid, g, bg_path, cfg):
    bio = "<br>".join(html.escape(x) for x in g["bio"].split("\n"))
    socials = "\n".join(
        f'<div class="row"><span class="label">{html.escape(s["label"])}</span>'
        f'<span class="value">{html.escape(s["value"])}</span></div>'
        for s in g.get("socials", [])
    )
    page = (TPL.replace("__PORTRAIT__", html.escape(bg_path.name))
               .replace("__SERIAL__", html.escape(g.get("serial", "")))
               .replace("__TOPIC__", html.escape(g.get("topic", "")))
               .replace("__NAME__", html.escape(g.get("name", "")))
               .replace("__BIO__", bio)
               .replace("__SOCIALS__", socials)
               .replace("__TOPIC_COLOR__", html.escape(cfg["topicColor"])))
    tmp = ROOT / f".tmpl-{gid}.html"
    tmp.write_text(page, encoding="utf-8")
    out = ROOT / f"{gid}-poster.png"
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        p = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        p.goto(tmp.resolve().as_uri())
        p.evaluate("document.fonts.ready")
        p.wait_for_timeout(1000)
        p.screenshot(path=str(out))
        b.close()
    tmp.unlink()
    return out


def build(gid, g, force=False):
    cfg = dict(DEFAULTS)
    cfg.update({k: g[k] for k in DEFAULTS if k in g})
    cut = get_cutout(gid, g, force)
    person = add_outline(cut, cfg["outlineKernel"])
    person.save(ROOT / f"{gid}-cutout-outline.png")
    bg = build_background(gid, g, person, cfg)
    out = render(gid, g, bg, cfg)
    print(f"[{gid}] 完成 → {out.name}")
    return out


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    force = "--force" in sys.argv
    ids = [a for a in sys.argv[1:] if not a.startswith("--")] or list(data.keys())
    for gid in ids:
        if gid not in data:
            print(f"未找到嘉宾: {gid}")
            continue
        build(gid, data[gid], force)


if __name__ == "__main__":
    main()
