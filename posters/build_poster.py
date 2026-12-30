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
  topicFontSize 标题字号，默认 200；超过 6 字自动缩放，避免换行溢出
  personHeight  人物放大高度，默认 2180（满版）
  personTop     人物顶部留白，默认 30
  outlineKernel 白色描边核大小，默认 41
  texture       背景纹理：diagonal(默认) / geo / grid / none
  grain         颗粒强度，默认 5
  theme         主题：dark(默认深底白字) / light(浅底 + textColor 文字)
  bgColor       light 主题底色，默认 #EAE9E5
  textColor     light 主题文字色，默认 #E1D57D
  doodles       背景简笔画：none(默认) / cafe(咖啡馆) / support(心理支持·围坐咨询) / book(真人图书馆·书本) / memorial(生命终章·纽扣生命树) / classroom(分龄生命教育·课桌书本上课) / farewell(生前葬礼体验·空椅花束信笺) / boardgame(生命桌游·棋盘骰子棋子卡牌) / hospice(安宁疗护·双手烛光十字枝叶)
  personColor   人物色彩：gray(默认黑白) / color(保留原图彩色)
  outlineColor  人物描边色，默认 #FFFFFF 白色
  outlineSolid  描边是否加实（淡化区域也保持实色），默认 false
  backdrop      人物下层几何色块：none(默认) / shard(不规则多边形) / arch(拱形) / diag(斜切)
  backdropColor 几何色块颜色，默认 #D0021B

【标准模板 · 2026-12-19 定稿】
guests.json 里的 `_template` 是标准样式基线，渲染时所有嘉宾自动继承。
新嘉宾只需添加内容字段即可，无需重复视觉参数：
  source    原图文件名（放 posters/ 下）
  serial    话题编号，如 S07
  topic / topicEn   话题中英文
  name / nameEn     姓名的中英文（脚本从 name 派生名字显示；英文名需单独写入页面 GUESTS）
  bio       简介，用 \\n 换行
  socials   [{"label":"小红书","value":"..."}, ...]
若某嘉宾需要不同于标准模板的视觉，可在该嘉宾配置里覆盖任意 DEFAULTS 参数。

标准样式（无红圈衬底）：暖沙底 #EDE0C8 + 咖啡简笔画 + 白描边彩色人物 + 深棕黑字，
backdrop=none。改动标准样式请只改 `_template`，不要逐个嘉宾改。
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
    "topicFontSize": 200,
    "personHeight": 2180,
    "personTop": 30,
    "outlineKernel": 41,
    "texture": "diagonal",
    "grain": 5,
    # 浅色主题：theme=light 时生效
    "theme": "dark",
    "bgColor": "#EAE9E5",
    "textColor": "#E1D57D",
    "doodles": "none",
    "personColor": "gray",
    "outlineColor": "#FFFFFF",
    "outlineSolid": False,
    "backdrop": "none",
    "backdropColor": "#D0021B",
    "bioFontSize": 42,
    "bioTop": 1510,
    "socialTop": 1690,
    "repairCutout": False,
}


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgba(h, a):
    r, g, b = hex_rgb(h)
    return f"rgba({r},{g},{b},{a})"


def brightness(h):
    r, g, b = hex_rgb(h)
    return 0.299 * r + 0.587 * g + 0.114 * b


def theme_colors(cfg):
    """按底色自动返回模板配色。支持任意 bgColor/textColor，明暗纹理自适应。"""
    theme = cfg.get("theme", "dark")
    default_bg = "#EAE9E5" if theme == "light" else "#111111"
    default_txt = "#E1D57D" if theme == "light" else "#ffffff"
    bg = cfg.get("bgColor", default_bg)
    txt = cfg.get("textColor", default_txt)
    light = brightness(bg) > 150
    if light:
        shadow = "0 1px 3px rgba(0,0,0,.35)"
        top = f"linear-gradient(to bottom, {rgba(bg,.94)} 0%, {rgba(bg,.58)} 50%, {rgba(bg,0)} 100%)"
        bottom = f"linear-gradient(to top, {rgba(bg,.98)} 0%, {rgba(bg,.92)} 30%, {rgba(bg,.62)} 58%, {rgba(bg,.16)} 82%, {rgba(bg,0)} 100%)"
        texture, tex_scale = (20, 20, 20), .45
        topic_shadow = "0 2px 8px rgba(0,0,0,.30)"
        name_shadow = shadow
    else:
        shadow = "0 1px 8px rgba(0,0,0,.75)"
        top = f"linear-gradient(to bottom, {rgba(bg,.80)} 0%, {rgba(bg,.44)} 50%, {rgba(bg,0)} 100%)"
        bottom = f"linear-gradient(to top, {rgba(bg,.96)} 0%, {rgba(bg,.86)} 30%, {rgba(bg,.64)} 58%, {rgba(bg,.30)} 82%, {rgba(bg,0)} 100%)"
        texture, tex_scale = (255, 255, 255), 1.0
        topic_shadow = "0 3px 24px rgba(0,0,0,.60)"
        name_shadow = "0 2px 10px rgba(0,0,0,.92), 0 0 22px rgba(0,0,0,.75)"
    return {
        "bodyBg": bg,
        "bodyColor": txt,
        "topShade": top,
        "bottomShade": bottom,
        "brand": rgba(txt, .95),
        "serial": rgba(txt, .92),
        "topicShadow": topic_shadow,
        "nameColor": txt,
        "nameShadow": name_shadow,
        "shadow": shadow,
        "rule1": rgba(txt, .36),
        "bio": rgba(txt, .97),
        "rule2": rgba(txt, .20),
        "social": rgba(txt, .95),
        "socialValue": txt,
        "texture": texture,
        "textureScale": tex_scale,
    }

# ---------------------------------------------------------------- 文字模板
TPL = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Ma+Shan+Zheng&display=swap" rel="stylesheet">
<style>
@page { size:1600px 2133px; margin:0; }
* { margin:0; padding:0; box-sizing:border-box; }
html,body { width:1600px; height:2133px; margin:0; overflow:hidden; }
body { position:relative; background:__BODY_BG__ url('__PORTRAIT__') center/cover no-repeat;
  font-family:"Noto Serif CJK SC","Songti SC","SimSun",serif; color:__BODY_COLOR__; }
.top-shade { position:absolute; inset:0 0 auto 0; height:380px;
  background:__TOP_SHADE__; }
.bottom-shade { position:absolute; left:0; right:0; bottom:0; height:1160px;
  background:__BOTTOM_SHADE__; }
.brand { position:absolute; bottom:58px; right:62px; font-size:24px; letter-spacing:3px;
  font-weight:400; color:__BRAND_COLOR__; text-shadow:__SHADOW__; }
.serial { position:absolute; top:68px; right:62px; font-size:26px; letter-spacing:2px;
  color:__SERIAL_COLOR__; text-shadow:__SHADOW__; }
.topic { position:absolute; top:70px; left:0; right:0; text-align:center;
  font-family:"Ma Shan Zheng",cursive; font-size:__TOPIC_SIZE__px; font-weight:400;
  letter-spacing:8px; color:__TOPIC_COLOR__; text-shadow:__TOPIC_SHADOW__; white-space:nowrap; }
.name { position:absolute; left:60px; top:1360px; font-size:84px; font-weight:600;
  letter-spacing:2px; color:__NAME_COLOR__; text-shadow:__NAME_SHADOW__; }
.rule1 { position:absolute; left:60px; top:1480px; width:1480px; height:2px;
  background:__RULE1__; }
.bio { position:absolute; left:60px; top:__BIO_TOP__px; width:1420px; font-size:__BIO_SIZE__px;
  line-height:1.6; font-weight:400; color:__BIO_COLOR__; letter-spacing:1px; text-shadow:__SHADOW__; }
.socials { position:absolute; left:60px; top:__SOCIAL_TOP__px; font-size:35px; line-height:1.74;
  color:__SOCIAL_COLOR__; letter-spacing:1px; width:max-content;
  border-top:2px solid __RULE2__; padding-top:33px; text-shadow:__SHADOW__; }
.socials .row { display:flex; }
.socials .label { width:152px; flex:none; }
.socials .value { color:__SOCIAL_VALUE__; }
</style></head><body>
<div class="top-shade"></div><div class="bottom-shade"></div>
<div class="brand">冥冥之中 · 生命之夜</div>
<div class="serial">__SERIAL__</div>
<div class="topic">__TOPIC__</div>
<div class="name">__NAME__</div>
<div class="rule1"></div>
<div class="bio">__BIO__</div>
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


def repair_cutout_alpha(cut, kernel=21):
    """修补抠图内部破洞（如浅色衣物与背景接近时被误抠），保留原始边缘细节。"""
    arr = np.array(cut)
    a = arr[:, :, 3]
    b = (a > 100).astype(np.uint8) * 255
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel, kernel))
    closed = cv2.morphologyEx(b, cv2.MORPH_CLOSE, k)
    ff = closed.copy()
    mask = np.zeros((closed.shape[0] + 2, closed.shape[1] + 2), np.uint8)
    cv2.floodFill(ff, mask, (0, 0), 255)
    holes = ((ff == 0) & (closed == 0)).astype(np.uint8) * 255
    arr[:, :, 3] = np.maximum(a, cv2.bitwise_or(closed, holes))
    return Image.fromarray(arr)


def add_outline(cut, kernel, keep_color=False, outline_color=(255, 255, 255), outline_solid=False):
    """沿轮廓加描边。默认白色、人物转灰度；keep_color=True 保留原图彩色。描边在人物下层。"""
    rgba = np.array(cut)
    alpha = rgba[:, :, 3]
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kernel, kernel))
    dil = cv2.dilate(alpha, k, iterations=1)
    dil = cv2.GaussianBlur(dil, (0, 0), 2)
    _, dil = cv2.threshold(dil, 118, 255, cv2.THRESH_BINARY)
    ring = np.clip(dil.astype(np.int16) - alpha.astype(np.int16), 0, 255).astype(np.uint8)
    if outline_solid:
        h = ring.shape[0]
        ramp = np.clip((0.82 * h - np.arange(h)[:, None]) / (0.27 * h), 0, 1).astype(np.float32)
        ring = (ring * ramp).astype(np.uint8)

    outline = np.zeros_like(rgba)
    outline[:, :, :3] = outline_color
    outline[:, :, 3] = ring

    person = np.zeros_like(rgba)
    if keep_color:
        rgb = rgba[:, :, :3].astype(np.int16)
        rgb = np.clip(rgb * 1.04 - 2, 0, 255).astype(np.uint8)
        person[:, :, :3] = rgb
    else:
        gray = cv2.cvtColor(rgba[:, :, :3], cv2.COLOR_RGB2GRAY)
        gray = cv2.convertScaleAbs(gray, alpha=1.08, beta=-6)
        person[:, :, :3] = np.stack([gray] * 3, axis=-1)
    person[:, :, 3] = alpha

    layer = Image.fromarray(outline)
    layer.alpha_composite(Image.fromarray(person))
    return layer


def make_gradient(cfg):
    """底色渐变：任意 bgColor 都按 ±6 做轻微明暗渐变，保持平面质感。"""
    bg = cfg.get("bgColor") or ("#EAE9E5" if cfg.get("theme") == "light" else "#111111")
    base = np.array(hex_rgb(bg), dtype=np.int16)
    shift = np.linspace(6, -6, H, dtype=np.int16)[:, None, None]
    arr = np.repeat(np.clip(base[None, None, :] + shift, 0, 255).astype(np.uint8), W, axis=1)
    return Image.fromarray(arr).convert("RGBA")


def add_texture(bg, kind, cfg):
    if kind == "none":
        return bg
    colors = theme_colors(cfg)
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def fill(alpha):
        return (*rgb, int(255 * alpha * scale))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if kind == "diagonal":
        for (x1, y1, x2, y2, w, a) in [
            (-200, 1500, 1800, 200, 2, .55), (-200, 1650, 1800, 350, 1, .38),
            (-200, 1730, 1800, 430, 1, .28), (200, 2200, 1900, 900, 1, .35),
            (-100, 480, 1200, 2100, 1, .22),
        ]:
            d.line([(x1, y1), (x2, y2)], fill=fill(a), width=w)
    elif kind == "geo":
        d.polygon([(0, H), (0, int(H * .35)), (W, int(H * .75))], outline=fill(.31))
        d.line([(0, int(H * .35)), (W, int(H * .75))], fill=fill(.39), width=2)
        d.line([(W, int(H * .75)), (W, H)], fill=fill(.31), width=2)
        d.line([(W, 0), (0, H)], fill=fill(.20), width=1)
        d.line([(int(W * .86), 0), (int(W * .86), int(H * .55))], fill=fill(.22), width=1)
    elif kind == "grid":
        for x in range(0, W, 160):
            d.line([(x, 0), (x, H)], fill=fill(.086), width=1)
        for y in range(0, H, 160):
            d.line([(0, y), (W, y)], fill=fill(.071), width=1)
    bg.alpha_composite(layer)
    return bg


def add_cafe_doodles(bg, colors):
    """浅色主题上的咖啡馆简笔画：杯子、蒸汽、咖啡豆、勺子。"""
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def cup(cx, cy, s):
        # 碟子
        d.ellipse([cx - 60*s, cy + 58*s, cx + 60*s, cy + 80*s], outline=line, width=max(2, int(5*s)))
        # 杯身
        d.line([(cx - 48*s, cy - 8*s), (cx - 38*s, cy + 52*s), (cx + 38*s, cy + 52*s), (cx + 48*s, cy - 8*s)],
               fill=line, width=max(2, int(5*s)), joint="curve")
        d.ellipse([cx - 48*s, cy - 28*s, cx + 48*s, cy + 12*s], outline=line, width=max(2, int(5*s)))
        # 杯把
        d.arc([cx + 44*s, cy - 16*s, cx + 92*s, cy + 38*s], start=270, end=90, fill=line, width=max(2, int(5*s)))
        # 蒸汽
        for off in (-22, 0, 22):
            x = cx + off*s
            d.line([(x, cy - 42*s), (x - 9*s, cy - 62*s), (x + 7*s, cy - 84*s), (x - 3*s, cy - 104*s)],
                   fill=thin, width=max(2, int(4*s)), joint="curve")

    def bean(cx, cy, s, tilt=0):
        d.ellipse([cx - 20*s, cy - 11*s, cx + 20*s, cy + 11*s], outline=line, width=max(2, int(4*s)))
        d.line([(cx - 13*s, cy + 4*s - tilt*s), (cx, cy - 4*s + tilt*s), (cx + 13*s, cy + 4*s - tilt*s)],
               fill=thin, width=max(2, int(3*s)), joint="curve")

    def spoon(cx, cy, s):
        d.ellipse([cx - 13*s, cy - 22*s, cx + 13*s, cy + 10*s], outline=line, width=max(2, int(4*s)))
        d.line([(cx, cy + 10*s), (cx + 8*s, cy + 62*s)], fill=line, width=max(2, int(4*s)))

    cup(210, 560, 1.05)
    cup(1360, 640, .78)
    bean(150, 1080, 1.0, 1)
    bean(205, 1125, .75, -1)
    bean(1330, 1060, .9, -1)
    bean(1390, 1110, .7, 1)
    spoon(1235, 1245, .9)
    d.arc([1160, 1010, 1320, 1170], start=200, end=340, fill=thin, width=3)
    d.arc([100, 700, 240, 840], start=20, end=160, fill=thin, width=3)

    bg.alpha_composite(layer)
    return bg


def add_support_doodles(bg, colors):
    """心理精神社会支持主题简笔画：小人围坐团体咨询、一对一倾诉、对话气泡、心、握手。"""
    import math
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def person(cx, cy, s, facing=1):
        """坐着的简笔小人：圆头 + 身体 + 侧身朝向。cy 为头顶。"""
        r = 13 * s
        d.ellipse([cx - r, cy, cx + r, cy + 2 * r], outline=line, width=max(2, int(4 * s)))
        by = cy + 2 * r
        bh = 40 * s
        # 身体（略向 facing 侧倾）
        d.line([(cx, by), (cx + facing * 6 * s, by + bh)], fill=line, width=max(2, int(4 * s)))
        # 腿（盘坐）
        d.line([(cx + facing * 6 * s, by + bh), (cx - 16 * s, by + bh + 8 * s)], fill=thin, width=max(2, int(3 * s)))
        d.line([(cx + facing * 6 * s, by + bh), (cx + 18 * s, by + bh + 8 * s)], fill=thin, width=max(2, int(3 * s)))
        # 手臂（伸向圆心）
        d.line([(cx, by + 12 * s), (cx + facing * 20 * s, by + 20 * s)], fill=line, width=max(2, int(3 * s)))

    def bubble(cx, cy, s, w=54, h=36):
        """对话气泡：圆角矩形 + 小尾巴 + 三点。"""
        d.rounded_rectangle([cx - w * s, cy - h * s, cx + w * s, cy + h * s],
                            radius=14 * s, outline=line, width=max(2, int(4 * s)))
        d.polygon([(cx - 14 * s, cy + h * s - 2), (cx - 4 * s, cy + h * s + 18 * s),
                   (cx + 10 * s, cy + h * s - 2)], outline=line)
        d.line([(cx - 14 * s, cy + h * s - 2), (cx - 4 * s, cy + h * s + 18 * s),
                (cx + 10 * s, cy + h * s - 2)], fill=line, width=max(2, int(3 * s)))
        for dx in (-18, 0, 18):
            d.ellipse([cx + dx * s - 3 * s, cy - 3 * s, cx + dx * s + 3 * s, cy + 3 * s], fill=thin)

    def heart(cx, cy, s):
        """心形（参数方程）。"""
        pts = []
        for i in range(0, 64):
            t = i / 63 * 2 * math.pi
            x = 16 * math.sin(t) ** 3
            y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            pts.append((cx + x * s, cy - y * s))
        d.line(pts, fill=line, width=max(2, int(3 * s)), joint="curve")

    # 左上一对一倾诉：两个小人对坐 + 中间对话气泡
    person(180, 430, 1.0, facing=1)
    person(340, 430, 1.0, facing=-1)
    bubble(260, 360, .95)
    # 右上团体围坐：一圈小人朝向中心 + 中心心形
    gcx, gcy, gs = 1385, 400, .78
    for deg in (0, 60, 120, 180, 240, 300):
        a = math.radians(deg)
        px = gcx + 78 * math.cos(a)
        py = gcy + 52 * math.sin(a)
        face = 1 if px < gcx else -1
        person(px, py, gs, facing=face)
    heart(gcx, gcy - 6, .95)

    # 左中：心 + 对话气泡
    heart(150, 940, 1.05)
    bubble(180, 1080, .6)
    # 右中：两人 + 心
    person(1290, 1010, .85, facing=1)
    person(1420, 1010, .85, facing=-1)
    heart(1355, 990, .6)
    # 右下：大对话气泡
    bubble(1330, 1250, .8)
    # 左下的弧线点缀（围坐感）
    d.arc([80, 1180, 300, 1400], start=20, end=170, fill=thin, width=3)

    bg.alpha_composite(layer)
    return bg


def add_book_doodles(bg, colors):
    """真人图书馆主题简笔画：翻开的书本、叠放的书、对话气泡、人像（人以书为介交流）。"""
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def open_book(cx, cy, s):
        """翻开的书：左右两页 + 书脊 + 文字横线。"""
        d.line([(cx, cy + 6*s), (cx - 70*s, cy - 6*s), (cx - 70*s, cy + 54*s), (cx, cy + 66*s)],
               fill=line, width=max(2, int(4*s)), joint="curve")
        d.line([(cx, cy + 6*s), (cx + 70*s, cy - 6*s), (cx + 70*s, cy + 54*s), (cx, cy + 66*s)],
               fill=line, width=max(2, int(4*s)), joint="curve")
        d.line([(cx, cy + 6*s), (cx, cy + 66*s)], fill=line, width=max(2, int(3*s)))
        for i in range(3):
            y = cy + 18*s + i * 12*s
            d.line([(cx - 54*s, y), (cx - 10*s, y + 2*s)], fill=thin, width=max(2, int(2*s)))
            d.line([(cx + 10*s, y + 2*s), (cx + 54*s, y)], fill=thin, width=max(2, int(2*s)))

    def stacked_books(cx, cy, s):
        """叠放的书本。"""
        for i in range(3):
            y = cy - i * 16*s
            w = (58 - i * 4) * s
            d.rounded_rectangle([cx - w, y - 10*s, cx + w, y + 8*s], radius=3*s,
                                outline=line, width=max(2, int(3*s)))
            d.line([(cx - w + 6*s, y), (cx + w - 6*s, y)], fill=thin, width=max(2, int(2*s)))

    def bubble(cx, cy, s):
        """对话气泡。"""
        d.ellipse([cx - 46*s, cy - 28*s, cx + 46*s, cy + 28*s], outline=line, width=max(2, int(4*s)))
        d.polygon([(cx - 14*s, cy + 22*s), (cx - 24*s, cy + 42*s), (cx + 8*s, cy + 24*s)], outline=line)
        d.line([(cx - 14*s, cy + 22*s), (cx - 24*s, cy + 42*s), (cx + 8*s, cy + 24*s)], fill=line, width=max(2, int(3*s)))
        for dx in (-18, 0, 18):
            d.ellipse([cx + dx*s - 3*s, cy - 3*s, cx + dx*s + 3*s, cy + 3*s], fill=thin)

    def person_head(cx, cy, s):
        """小人头像（真人图书馆的"人"）。"""
        r = 20*s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=line, width=max(2, int(4*s)))
        d.arc([cx - 34*s, cy + 8*s, cx + 34*s, cy + 60*s], start=200, end=340, fill=line, width=max(2, int(4*s)))

    # 左上：翻开的书 + 对话气泡
    open_book(205, 470, 1.0)
    bubble(215, 660, .6)
    # 右上：叠放的书 + 人像
    stacked_books(1380, 420, 1.1)
    person_head(1370, 560, .9)
    # 左中：人像 + 翻开的书
    person_head(160, 980, .75)
    open_book(190, 1140, .6)
    # 右中：对话气泡 + 叠书
    bubble(1350, 1000, .65)
    stacked_books(1370, 1200, .7)
    d.arc([90, 720, 300, 920], start=20, end=160, fill=thin, width=3)

    bg.alpha_composite(layer)
    return bg


def add_memorial_doodles(bg, colors):
    """生命终章工作坊主题简笔画：纽扣、生命树、告别信笺、心。"""
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def button(cx, cy, s):
        """纽扣：外圈 + 内圈 + 四孔 + 十字缝线。"""
        r = 46*s
        d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=line, width=max(2, int(4*s)))
        d.ellipse([cx-r+9*s, cy-r+9*s, cx+r-9*s, cy+r-9*s], outline=thin, width=max(2, int(2*s)))
        # 四孔
        for dx in (-1, 1):
            for dy in (-1, 1):
                hx, hy = cx + dx*15*s, cy + dy*15*s
                d.ellipse([hx-5*s, hy-5*s, hx+5*s, hy+5*s], fill=line)
        # 十字缝线
        d.line([(cx-15*s, cy-15*s), (cx+15*s, cy+15*s)], fill=thin, width=max(2, int(2*s)))
        d.line([(cx+15*s, cy-15*s), (cx-15*s, cy+15*s)], fill=thin, width=max(2, int(2*s)))

    def life_tree(cx, cy, s):
        """生命树：树干 + 分叉 + 圆形树冠。cy 为树冠中心。"""
        # 树冠
        for dx, dy, r in [(-38,0,30),(38,0,30),(0,-32,34),(0,10,26)]:
            d.ellipse([cx+dx*s-r*s, cy+dy*s-r*s, cx+dx*s+r*s, cy+dy*s+r*s], outline=line, width=max(2, int(3*s)))
        # 树干
        d.line([(cx, cy+26*s), (cx, cy+110*s)], fill=line, width=max(2, int(5*s)))
        d.line([(cx, cy+80*s), (cx-30*s, cy+60*s)], fill=thin, width=max(2, int(3*s)))
        d.line([(cx, cy+70*s), (cx+28*s, cy+52*s)], fill=thin, width=max(2, int(3*s)))
        # 地面
        d.arc([cx-52*s, cy+108*s, cx+52*s, cy+140*s], start=200, end=340, fill=thin, width=max(2, int(3*s)))

    def letter(cx, cy, s):
        """告别信笺：矩形 + 折角 + 文字横线 + 心。"""
        w, h = 60*s, 44*s
        d.rounded_rectangle([cx-w, cy-h, cx+w, cy+h], radius=6*s, outline=line, width=max(2, int(4*s)))
        for i in range(3):
            y = cy - 18*s + i*16*s
            d.line([(cx-42*s, y), (cx+42*s, y)], fill=thin, width=max(2, int(2*s)))
        # 封口小三角
        d.line([(cx-w, cy-h), (cx, cy-6*s), (cx+w, cy-h)], fill=line, width=max(2, int(3*s)))

    def heart(cx, cy, s):
        import math
        pts=[]
        for i in range(0, 64):
            t=i/63*2*math.pi
            x=16*math.sin(t)**3
            y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
            pts.append((cx+x*s, cy-y*s))
        d.line(pts, fill=line, width=max(2, int(3*s)), joint="curve")

    # 左上：纽扣 + 心
    button(200, 470, 1.05)
    heart(200, 660, .8)
    # 右上：生命树
    life_tree(1380, 560, 1.0)
    # 左中：告别信笺
    letter(180, 1000, .95)
    # 右中：纽扣 + 心
    button(1360, 1080, .8)
    heart(1360, 1260, .6)
    d.arc([90, 1180, 300, 1380], start=20, end=170, fill=thin, width=3)

    bg.alpha_composite(layer)
    return bg


def add_classroom_doodles(bg, colors):
    """生日教育主题简笔画：课桌、翻开的书、叠书、铅笔、举手听课的小人。"""
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def desk(cx, cy, s):
        """课桌：桌面 + 斜书板 + 两条桌腿。"""
        # 桌面（略斜的矩形）
        d.polygon([(cx-70*s, cy-6*s), (cx+70*s, cy-6*s), (cx+64*s, cy+14*s), (cx-64*s, cy+14*s)],
                  outline=line)
        d.line([(cx-70*s, cy-6*s), (cx+70*s, cy-6*s), (cx+64*s, cy+14*s), (cx-64*s, cy+14*s), (cx-70*s, cy-6*s)],
               fill=line, width=max(2, int(4*s)), joint="curve")
        # 桌腿
        d.line([(cx-56*s, cy+15*s), (cx-58*s, cy+78*s)], fill=line, width=max(2, int(4*s)))
        d.line([(cx+56*s, cy+15*s), (cx+58*s, cy+78*s)], fill=line, width=max(2, int(4*s)))
        # 桌上摊开的书
        d.line([(cx, cy+2*s), (cx-44*s, cy-6*s), (cx-44*s, cy+16*s), (cx, cy+22*s)],
               fill=thin, width=max(2, int(2*s)), joint="curve")
        d.line([(cx, cy+2*s), (cx+44*s, cy-6*s), (cx+44*s, cy+16*s), (cx, cy+22*s)],
               fill=thin, width=max(2, int(2*s)), joint="curve")
        d.line([(cx, cy+2*s), (cx, cy+22*s)], fill=thin, width=max(2, int(2*s)))

    def open_book(cx, cy, s):
        """翻开的书：左右两页 + 书脊 + 文字横线。"""
        d.line([(cx, cy+6*s), (cx-70*s, cy-6*s), (cx-70*s, cy+54*s), (cx, cy+66*s)],
               fill=line, width=max(2, int(4*s)), joint="curve")
        d.line([(cx, cy+6*s), (cx+70*s, cy-6*s), (cx+70*s, cy+54*s), (cx, cy+66*s)],
               fill=line, width=max(2, int(4*s)), joint="curve")
        d.line([(cx, cy+6*s), (cx, cy+66*s)], fill=line, width=max(2, int(3*s)))
        for i in range(3):
            y = cy + 18*s + i*12*s
            d.line([(cx-54*s, y), (cx-10*s, y+2*s)], fill=thin, width=max(2, int(2*s)))
            d.line([(cx+10*s, y+2*s), (cx+54*s, y)], fill=thin, width=max(2, int(2*s)))

    def stacked_books(cx, cy, s):
        """叠放的书本。"""
        for i in range(3):
            y = cy - i*16*s
            w = (58 - i*4)*s
            d.rounded_rectangle([cx-w, y-10*s, cx+w, y+8*s], radius=3*s,
                                outline=line, width=max(2, int(3*s)))
            d.line([(cx-w+6*s, y), (cx+w-6*s, y)], fill=thin, width=max(2, int(2*s)))

    def student(cx, cy, s):
        """举手听课的小人：头 + 身体 + 举起的手臂。"""
        r = 24*s
        d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=line, width=max(2, int(4*s)))
        # 身体（肩到下摆的梯形）
        d.line([(cx-34*s, cy+30*s), (cx-40*s, cy+96*s)], fill=line, width=max(2, int(4*s)))
        d.line([(cx+34*s, cy+30*s), (cx+40*s, cy+96*s)], fill=line, width=max(2, int(4*s)))
        d.line([(cx-40*s, cy+96*s), (cx+40*s, cy+96*s)], fill=line, width=max(2, int(4*s)))
        # 举起的手臂
        d.line([(cx+30*s, cy+44*s), (cx+58*s, cy+8*s)], fill=line, width=max(2, int(4*s)))
        d.ellipse([cx+52*s, cy-2*s, cx+64*s, cy+10*s], outline=thin, width=max(2, int(2*s)))

    def pencil(cx, cy, s):
        """斜放的铅笔：笔身 + 笔尖 + 橡皮端。"""
        # 笔身双线
        d.line([(cx-46*s, cy+30*s), (cx+34*s, cy-50*s)], fill=line, width=max(2, int(7*s)))
        # 笔尖三角
        d.polygon([(cx+34*s, cy-50*s), (cx+48*s, cy-64*s), (cx+46*s, cy-44*s)], outline=line)
        d.line([(cx+46*s, cy-62*s), (cx+50*s, cy-58*s)], fill=thin, width=max(2, int(2*s)))

    # 左上：课桌 + 翻开的书
    desk(210, 470, 1.05)
    open_book(210, 660, .55)
    # 右上：举手小人 + 叠书
    student(1370, 520, .95)
    stacked_books(1370, 780, .9)
    # 左中：叠书 + 铅笔
    stacked_books(180, 1080, .85)
    pencil(300, 1210, .8)
    # 右中：课桌 + 翻开的书
    desk(1370, 1180, .9)
    d.arc([90, 1200, 300, 1400], start=20, end=170, fill=thin, width=3)

    bg.alpha_composite(layer)
    return bg


def add_farewell_doodles(bg, colors):
    """生前葬礼体验主题简笔画：空椅、花束、告别信笺、相框、海浪、心。"""
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def empty_chair(cx, cy, s):
        """空椅：椅背 + 座面 + 椅腿 + 椅背上的小丝带。cy 为椅背中点。"""
        # 椅背
        d.rounded_rectangle([cx-48*s, cy-70*s, cx+48*s, cy+6*s], radius=12*s,
                            outline=line, width=max(2, int(4*s)))
        # 椅背竖条
        d.line([(cx-22*s, cy-62*s), (cx-22*s, cy-2*s)], fill=thin, width=max(2, int(2*s)))
        d.line([(cx+22*s, cy-62*s), (cx+22*s, cy-2*s)], fill=thin, width=max(2, int(2*s)))
        # 座面
        d.line([(cx-58*s, cy+14*s), (cx+58*s, cy+14*s)], fill=line, width=max(2, int(5*s)))
        # 椅腿
        d.line([(cx-46*s, cy+16*s), (cx-50*s, cy+86*s)], fill=line, width=max(2, int(4*s)))
        d.line([(cx+46*s, cy+16*s), (cx+50*s, cy+86*s)], fill=line, width=max(2, int(4*s)))
        # 椅背上的小丝带（悼念意象）
        d.line([(cx, cy-70*s), (cx-16*s, cy-92*s)], fill=thin, width=max(2, int(2*s)))
        d.line([(cx, cy-70*s), (cx+16*s, cy-92*s)], fill=thin, width=max(2, int(2*s)))

    def bouquet(cx, cy, s):
        """花束：三朵小花 + 花茎 + 束带。cy 为花束中部。"""
        for dx, dy in [(-26, 0), (0, -18), (26, 0)]:
            fx, fy = cx + dx*s, cy + dy*s
            for a in range(0, 360, 60):
                import math
                rad = math.radians(a)
                px, py = fx + 10*s*math.cos(rad), fy + 10*s*math.sin(rad)
                d.ellipse([px-7*s, py-7*s, px+7*s, py+7*s], outline=line, width=max(2, int(2*s)))
            d.ellipse([fx-5*s, fy-5*s, fx+5*s, fy+5*s], outline=thin, width=max(2, int(2*s)))
            d.line([(fx, fy+12*s), (cx, cy+72*s)], fill=thin, width=max(2, int(2*s)))
        # 束带
        d.rounded_rectangle([cx-16*s, cy+44*s, cx+16*s, cy+56*s], radius=3*s,
                            outline=line, width=max(2, int(3*s)))

    def letter(cx, cy, s):
        """告别信笺：矩形 + 文字横线 + 折角。"""
        w, h = 58*s, 42*s
        d.rounded_rectangle([cx-w, cy-h, cx+w, cy+h], radius=6*s, outline=line, width=max(2, int(4*s)))
        for i in range(3):
            y = cy - 18*s + i*15*s
            d.line([(cx-40*s, y), (cx+40*s, y)], fill=thin, width=max(2, int(2*s)))
        d.line([(cx-w, cy-h), (cx, cy-4*s), (cx+w, cy-h)], fill=line, width=max(2, int(3*s)))

    def frame(cx, cy, s):
        """纪念相框：外框 + 内框 + 人像剪影。"""
        d.rounded_rectangle([cx-56*s, cy-66*s, cx+56*s, cy+66*s], radius=5*s,
                            outline=line, width=max(2, int(4*s)))
        d.rectangle([cx-42*s, cy-52*s, cx+42*s, cy+36*s], outline=thin, width=max(2, int(2*s)))
        r = 13*s
        d.ellipse([cx-r, cy-32*s-r, cx+r, cy-32*s+r], outline=thin, width=max(2, int(2*s)))
        d.arc([cx-28*s, cy-14*s, cx+28*s, cy+34*s], start=195, end=345,
              fill=thin, width=max(2, int(2*s)))

    def heart(cx, cy, s):
        import math
        pts=[]
        for i in range(0, 64):
            t=i/63*2*math.pi
            x=16*math.sin(t)**3
            y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
            pts.append((cx+x*s, cy-y*s))
        d.line(pts, fill=line, width=max(2, int(3*s)), joint="curve")

    def waves(cx, cy, s):
        """移动蓝海：三道海浪线。"""
        for i in range(3):
            y = cy + i*20*s
            pts = [(cx-70*s + j*10*s, y + 7*s*__import__('math').sin(j*.9)) for j in range(15)]
            d.line(pts, fill=thin if i else line, width=max(2, int(3*s)), joint="curve")

    # 左上：空椅 + 心
    empty_chair(200, 520, 1.0)
    heart(200, 700, .65)
    # 右上：花束
    bouquet(1380, 520, 1.05)
    # 左中：告别信笺 + 海浪
    letter(190, 1020, .95)
    waves(200, 1210, .9)
    # 右中：纪念相框 + 心
    frame(1370, 1040, .95)
    heart(1370, 1220, .6)
    d.arc([90, 1220, 300, 1420], start=20, end=170, fill=thin, width=3)

    bg.alpha_composite(layer)
    return bg


def add_boardgame_doodles(bg, colors):
    """生命桌游主题简笔画：方格棋盘、骰子、棋子、卡牌、路径格、心。"""
    import math
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def grid_board(cx, cy, s, n=4, cell=34):
        """方格棋盘：n×n 网格，隔格填点，一个大叉。"""
        w = n * cell * s
        x0, y0 = cx - w / 2, cy - w / 2
        for i in range(n + 1):
            d.line([(x0, y0 + i * cell * s), (x0 + w, y0 + i * cell * s)], fill=line, width=max(2, int(3 * s)))
            d.line([(x0 + i * cell * s, y0), (x0 + i * cell * s, y0 + w)], fill=line, width=max(2, int(3 * s)))
        for i in range(n):
            for j in range(n):
                if (i + j) % 2 == 0:
                    px, py = x0 + (i + .5) * cell * s, y0 + (j + .5) * cell * s
                    d.ellipse([px - 4 * s, py - 4 * s, px + 4 * s, py + 4 * s], fill=thin)

    def die(cx, cy, s, rot=0, faces=5):
        """骰子：旋转的圆角方框 + 点数。"""
        r = 44 * s
        pts = []
        for k in range(4):
            a = math.radians(rot + k * 90)
            pts.append((cx + r * 1.18 * math.cos(a), cy + r * 1.18 * math.sin(a)))
        d.polygon(pts, outline=line)
        d.line(pts + [pts[0]], fill=line, width=max(2, int(4 * s)))
        layout = {
            1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)],
            4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
            5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)],
            6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)],
        }
        a = math.radians(rot)
        ca, sa = math.cos(a), math.sin(a)
        for px, py in layout[faces]:
            ux, uy = px * 20 * s, py * 20 * s
            qx, qy = cx + ux * ca - uy * sa, cy + ux * sa + uy * ca
            d.ellipse([qx - 6 * s, qy - 6 * s, qx + 6 * s, qy + 6 * s], fill=line)

    def meeple(cx, cy, s):
        """棋子（米宝）：圆头 + 双臂 + 梯形身体。"""
        d.ellipse([cx - 17 * s, cy - 66 * s, cx + 17 * s, cy - 32 * s], outline=line, width=max(2, int(4 * s)))
        # 身体 + 双臂
        d.line([(cx - 10 * s, cy - 32 * s), (cx - 46 * s, cy - 6 * s)], fill=line, width=max(2, int(4 * s)))
        d.line([(cx + 10 * s, cy - 32 * s), (cx + 46 * s, cy - 6 * s)], fill=line, width=max(2, int(4 * s)))
        d.line([(cx - 24 * s, cy - 4 * s), (cx - 34 * s, cy + 46 * s), (cx + 34 * s, cy + 46 * s),
                (cx + 24 * s, cy - 4 * s)], fill=line, width=max(2, int(4 * s)), joint="curve")
        d.line([(cx - 24 * s, cy - 4 * s), (cx + 24 * s, cy - 4 * s)], fill=line, width=max(2, int(4 * s)))

    def cards(cx, cy, s):
        """叠放的三张卡牌：错位的圆角矩形 + 牌面点。"""
        for k in (-1, 0, 1):
            ox, oy = k * 16 * s, -abs(k) * 10 * s
            d.rounded_rectangle([cx - 34 * s + ox, cy - 48 * s + oy, cx + 34 * s + ox, cy + 48 * s + oy],
                                radius=6 * s, outline=line if k == 0 else thin, width=max(2, int(3 * s)))
        d.ellipse([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 10 * s], outline=thin, width=max(2, int(3 * s)))

    def path(cx, cy, s, cells=5):
        """弯曲路径格：一串小圆角方格。"""
        for i in range(cells):
            px = cx - cells * 18 * s + i * 36 * s
            py = cy + 12 * s * math.sin(i * 1.4)
            d.rounded_rectangle([px - 12 * s, py - 12 * s, px + 12 * s, py + 12 * s],
                                radius=4 * s, outline=thin if i else line, width=max(2, int(3 * s)))

    def heart(cx, cy, s):
        pts = []
        for i in range(0, 64):
            t = i / 63 * 2 * math.pi
            x = 16 * math.sin(t) ** 3
            y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            pts.append((cx + x * s, cy - y * s))
        d.line(pts, fill=line, width=max(2, int(3 * s)), joint="curve")

    # 左上：棋盘 + 骰子
    grid_board(200, 500, 1.0)
    die(310, 640, .75, rot=18, faces=5)
    # 右上：棋子 + 卡牌
    meeple(1330, 500, .95)
    cards(1430, 610, .7)
    # 左中：卡牌 + 心
    cards(170, 1010, .95)
    heart(190, 1210, .7)
    # 右中：骰子 + 棋子
    die(1360, 1010, .85, rot=-12, faces=6)
    meeple(1340, 1210, .8)
    # 路径格
    path(200, 1360, .8)
    path(1340, 1390, .75)
    d.arc([90, 1180, 300, 1380], start=20, end=170, fill=thin, width=3)

    bg.alpha_composite(layer)
    return bg


def add_hospice_doodles(bg, colors):
    """安宁疗护主题简笔画：托举的双手、烛光、照护十字、心与枝叶。"""
    import math
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.34)
    thin = stroke(.26)

    def candle(cx, cy, s):
        """烛台与烛火：短烛 + 火焰 + 光芒。"""
        w, h = 26 * s, 78 * s
        d.rounded_rectangle([cx - w / 2, cy, cx + w / 2, cy + h], radius=5 * s,
                            outline=line, width=max(2, int(3 * s)))
        d.line([(cx - w, cy + h), (cx + w, cy + h)], fill=line, width=max(2, int(3 * s)))
        d.line([(cx, cy + h), (cx, cy + h + 14 * s)], fill=thin, width=max(2, int(3 * s)))
        # 火焰
        pts = []
        for i in range(0, 40):
            t = i / 39 * 2 * math.pi
            x = 14 * s * math.sin(t) * (1 - .25 * math.cos(t))
            y = -22 * s + 22 * s * math.cos(t) - 6 * s * math.sin(2 * t)
            pts.append((cx + x, cy + y))
        d.line(pts, fill=line, width=max(2, int(3 * s)), joint="curve")
        for a in (-60, -30, 0, 30, 60):
            rad = math.radians(a - 90)
            d.line([(cx + 26 * s * math.cos(rad), cy - 22 * s + 26 * s * math.sin(rad)),
                    (cx + 38 * s * math.cos(rad), cy - 22 * s + 38 * s * math.sin(rad))],
                   fill=thin, width=max(2, int(2 * s)))

    def hands(cx, cy, s):
        """托举的双手：两条相对弧线 + 指节。"""
        for side in (-1, 1):
            pts = []
            for i in range(0, 24):
                t = i / 23
                x = cx + side * (10 + 78 * t) * s
                y = cy + (34 * t * t - 8 * t) * s
                pts.append((x, y))
            d.line(pts, fill=line, width=max(2, int(4 * s)), joint="curve")
            for k in range(3):
                fx = cx + side * (34 + k * 18) * s
                d.line([(fx, cy + (6 + k * 4) * s), (fx + side * 10 * s, cy - (12 - k * 3) * s)],
                       fill=thin, width=max(2, int(2.5 * s)))
        # 掌心上方的小心
        heart(cx, cy - 26 * s, .55 * s)

    def heart(cx, cy, s):
        pts = []
        for i in range(0, 64):
            t = i / 63 * 2 * math.pi
            x = 16 * math.sin(t) ** 3
            y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
            pts.append((cx + x * s, cy - y * s))
        d.line(pts, fill=line, width=max(2, int(3 * s)), joint="curve")

    def care_cross(cx, cy, s):
        """照护十字：圆圈内圆角十字。"""
        r = 44 * s
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=line, width=max(2, int(3 * s)))
        d.rounded_rectangle([cx - 8 * s, cy - 24 * s, cx + 8 * s, cy + 24 * s],
                            radius=3 * s, outline=thin, width=max(2, int(3 * s)))
        d.rounded_rectangle([cx - 24 * s, cy - 8 * s, cx + 24 * s, cy + 8 * s],
                            radius=3 * s, outline=thin, width=max(2, int(3 * s)))

    def branch(cx, cy, s, flip=1):
        """安详枝叶：弯枝 + 对称叶片。"""
        pts = [(cx + flip * (i * 11) * s, cy + (52 - i * i * 1.5) * s) for i in range(0, 9)]
        d.line(pts, fill=line, width=max(2, int(3 * s)), joint="curve")
        for i in range(1, 8):
            px, py = pts[i]
            for side in (-1, 1):
                ex = px + flip * side * 22 * s
                ey = py - 14 * s
                d.arc([min(px, ex), min(py, ey) - 6 * s, max(px, ex), max(py, ey) + 6 * s],
                      start=200 if side < 0 else 340, end=340 if side < 0 else 160,
                      fill=thin, width=max(2, int(2.5 * s)))

    # 左上：双手托举；右上：烛光
    hands(220, 480, 1.05)
    candle(1370, 460, 1.1)
    # 左中：照护十字 + 枝叶
    care_cross(170, 980, 1.0)
    branch(180, 1240, .9, flip=1)
    # 右中：心 + 枝叶
    heart(1380, 980, 1.15)
    branch(1420, 1240, .9, flip=-1)
    # 底部散点小星
    for x, y, r in [(330, 720, 5), (1250, 700, 6), (130, 700, 4), (1470, 800, 4)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=thin)

    bg.alpha_composite(layer)
    return bg


def add_improv_doodles(bg, colors):
    """死亡即兴主题简笔画：对话气泡、戏剧双面面具、随机卡片与星芒火花。"""
    import math
    rgb = colors["texture"]
    scale = colors["textureScale"]
    def stroke(alpha):
        return (*rgb, int(255 * alpha * max(scale, .8)))

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    line = stroke(.36)
    thin = stroke(.26)

    def bubble(cx, cy, w, h, tail=1, s=1):
        """对话气泡 + 尾部小三角 + 内部即兴波浪线。"""
        r = 22 * s
        d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2],
                            radius=r, outline=line, width=max(2, int(3 * s)))
        tx = cx + tail * w * .16
        d.polygon([(tx - 14 * s, cy + h / 2 - 2), (tx + 16 * s, cy + h / 2 - 2),
                   (tx + tail * 24 * s, cy + h / 2 + 26 * s)], outline=line)
        d.line([(tx - 14 * s, cy + h / 2 - 2), (tx + tail * 24 * s, cy + h / 2 + 26 * s)],
               fill=line, width=max(2, int(3 * s)))
        pts = [(cx - w * .26 + i * w * .52 / 24,
                cy + 7 * s * math.sin(i * .62)) for i in range(25)]
        d.line(pts, fill=thin, width=max(2, int(2.5 * s)), joint="curve")

    def mask(cx, cy, s, mood=1):
        """即兴戏剧面具：椭圆脸 + 眼洞 + 笑弧或泪滴。"""
        rx, ry = 52 * s, 68 * s
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=line, width=max(2, int(3.5 * s)))
        for side in (-1, 1):
            ex = cx + side * 19 * s
            d.arc([ex - 10 * s, cy - 24 * s, ex + 10 * s, cy - 6 * s],
                  start=15, end=165, fill=line, width=max(2, int(3 * s)))
        if mood > 0:
            d.arc([cx - 26 * s, cy + 4 * s, cx + 26 * s, cy + 36 * s],
                  start=15, end=165, fill=line, width=max(2, int(3 * s)))
        else:
            d.arc([cx - 26 * s, cy + 4 * s, cx + 26 * s, cy + 30 * s],
                  start=195, end=345, fill=line, width=max(2, int(3 * s)))
            # 一滴泪
            tx, ty = cx + 19 * s, cy + 14 * s
            d.line([(tx, ty), (tx - 5 * s, ty + 11 * s), (tx + 5 * s, ty + 11 * s), (tx, ty)],
                   fill=thin, width=max(2, int(2 * s)))

    def card(cx, cy, w, h, angle, mark="star", s=1):
        """飞出的即兴卡片：旋转矩形 + 中心符号。"""
        rad = math.radians(angle)
        ca, sa = math.cos(rad), math.sin(rad)
        def rot(x, y):
            return (cx + x * ca - y * sa, cy + x * sa + y * ca)
        corners = [rot(-w / 2, -h / 2), rot(w / 2, -h / 2), rot(w / 2, h / 2), rot(-w / 2, h / 2)]
        d.line(corners + [corners[0]], fill=line, width=max(2, int(3 * s)), joint="curve")
        if mark == "star":
            star(cx, cy, 16 * s)
        elif mark == "heart":
            pts = []
            for i in range(48):
                t = i / 47 * 2 * math.pi
                x = 14 * math.sin(t) ** 3
                y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
                pts.append((cx + x * s, cy - y * s))
            d.line(pts, fill=thin, width=max(2, int(2.5 * s)), joint="curve")
        else:
            d.arc([cx - 9 * s, cy - 17 * s, cx + 9 * s, cy - 1 * s], start=190, end=350,
                  fill=thin, width=max(2, int(2.5 * s)))
            d.line([(cx, cy - 1 * s), (cx, cy + 9 * s)], fill=thin, width=max(2, int(2.5 * s)))
            d.ellipse([cx - 2 * s, cy + 13 * s, cx + 2 * s, cy + 17 * s], fill=thin)

    def star(cx, cy, r):
        pts = []
        for i in range(8):
            a = i * math.pi / 4
            rr = r if i % 2 == 0 else r * .38
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d.line(pts + [pts[0]], fill=line, width=max(2, 3), joint="curve")

    def spark(cx, cy, r):
        d.line([(cx - r, cy), (cx + r, cy)], fill=thin, width=2)
        d.line([(cx, cy - r), (cx, cy + r)], fill=thin, width=2)

    # 左上：一大一小对话气泡（Yes, and 的即兴对话）
    bubble(245, 455, 230, 130, tail=1, s=1.0)
    bubble(420, 635, 140, 82, tail=-1, s=.75)
    # 右上：一喜一悲双面面具
    mask(1320, 430, 1.05, +1)
    mask(1460, 585, .72, -1)
    # 左中：飞出的卡片与星芒
    card(190, 980, 90, 126, -16, "star", 1.0)
    card(320, 1120, 76, 106, 18, "heart", .85)
    card(110, 1180, 64, 90, -28, "ask", .75)
    # 右中：即兴流动波浪与火花
    for k, y0 in enumerate((900, 945, 990)):
        pts = [(1270 + i * 14, y0 + 12 * math.sin(i * .55 + k * .8)) for i in range(18)]
        d.line(pts, fill=thin if k else line, width=max(2, 3), joint="curve")
    star(1410, 1130, 24)
    spark(1250, 1210, 16)
    spark(1480, 800, 13)
    spark(470, 800, 12)
    for x, y, r in [(350, 720, 4), (1220, 720, 5), (130, 720, 4), (1490, 1240, 4)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=thin)

    bg.alpha_composite(layer)
    return bg


def add_backdrop(bg, cfg):
    """人物下层的几何色块衬底，参考杂志封面做法。"""
    kind = cfg.get("backdrop", "none")
    if kind == "none":
        return bg
    color = hex_rgb(cfg.get("backdropColor", "#D0021B"))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    fill = color + (255,)
    if kind == "shard":
        pts = [
            (int(W * .27), int(H * .16)), (int(W * .74), int(H * .12)),
            (int(W * .90), int(H * .30)), (int(W * .83), int(H * .55)),
            (int(W * .63), int(H * .70)), (int(W * .30), int(H * .62)),
            (int(W * .18), int(H * .38)),
        ]
        d.polygon(pts, fill=fill)
    elif kind == "arch":
        d.ellipse([int(W * .16), int(H * .13), int(W * .84), int(H * .72)], fill=fill)
    elif kind == "diag":
        d.polygon([(0, int(H * .30)), (W, int(H * .10)), (W, int(H * .72)), (0, int(H * .58))], fill=fill)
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
    bg = make_gradient(cfg)
    bg = add_texture(bg, cfg["texture"], cfg)
    bg = add_grain(bg.convert("RGB"), cfg["grain"]).convert("RGBA")
    if cfg.get("doodles") == "cafe":
        bg = add_cafe_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "support":
        bg = add_support_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "book":
        bg = add_book_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "memorial":
        bg = add_memorial_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "classroom":
        bg = add_classroom_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "farewell":
        bg = add_farewell_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "boardgame":
        bg = add_boardgame_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "hospice":
        bg = add_hospice_doodles(bg, theme_colors(cfg))
    elif cfg.get("doodles") == "improv":
        bg = add_improv_doodles(bg, theme_colors(cfg))
    bg = add_backdrop(bg, cfg)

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
    c = theme_colors(cfg)
    page = (TPL.replace("__PORTRAIT__", html.escape(bg_path.name))
               .replace("__SERIAL__", html.escape(g.get("serial", "")))
               .replace("__TOPIC__", html.escape(g.get("topic", "")))
               .replace("__NAME__", html.escape(g.get("name", "")))
               .replace("__BIO__", bio)
               .replace("__BIO_SIZE__", str(int(cfg.get("bioFontSize", 42))))
               .replace("__BIO_TOP__", str(int(cfg.get("bioTop", 1510))))
               .replace("__SOCIAL_TOP__", str(int(cfg.get("socialTop", 1690))))
               .replace("__SOCIALS__", socials)
               .replace("__BODY_BG__", c["bodyBg"])
               .replace("__BODY_COLOR__", c["bodyColor"])
               .replace("__TOP_SHADE__", c["topShade"])
               .replace("__BOTTOM_SHADE__", c["bottomShade"])
               .replace("__BRAND_COLOR__", c["brand"])
               .replace("__SERIAL_COLOR__", c["serial"])
               .replace("__TOPIC_COLOR__", html.escape(cfg["topicColor"]))
               .replace("__TOPIC_SIZE__", str(int(cfg.get("topicFontSize", 200))))
               .replace("__TOPIC_SHADOW__", c["topicShadow"])
               .replace("__NAME_COLOR__", c["nameColor"])
               .replace("__NAME_SHADOW__", c["nameShadow"])
               .replace("__SHADOW__", c["shadow"])
               .replace("__RULE1__", c["rule1"])
               .replace("__BIO_COLOR__", c["bio"])
               .replace("__RULE2__", c["rule2"])
               .replace("__SOCIAL_COLOR__", c["social"])
               .replace("__SOCIAL_VALUE__", c["socialValue"]))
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


def load_config():
    """读取 guests.json，返回（嘉宾字典, 标准模板参数）。

    `_template`（下划线开头）是标准样式模板，不参与渲染；新嘉宾只写内容字段
    （source/serial/topic/topicEn/name/nameEn/bio/socials）即可自动继承模板参数。
    """
    data = json.loads(DATA.read_text(encoding="utf-8"))
    tpl = data.get("_template", {})
    tpl = {k: v for k, v in tpl.items() if not k.startswith("_")}
    guests = {k: v for k, v in data.items() if not k.startswith("_")}
    return guests, tpl


def build(gid, g, force=False, tpl=None):
    cfg = dict(DEFAULTS)
    if tpl:                                   # 标准模板作为基线
        cfg.update({k: tpl[k] for k in DEFAULTS if k in tpl})
    cfg.update({k: g[k] for k in DEFAULTS if k in g})   # 嘉宾特例覆盖
    # 长话题自动缩字号：>6 字线性收敛，确保单行不溢出 1600px 画面
    n = len(g.get("topic", ""))
    if n > 6 and "topicFontSize" not in g and not (tpl and "topicFontSize" in tpl):
        cfg["topicFontSize"] = max(110, int(1250 / n))
    cut = get_cutout(gid, g, force)
    if cfg.get("repairCutout"):
        cut = repair_cutout_alpha(cut)
    person = add_outline(cut, cfg["outlineKernel"], cfg.get("personColor") == "color",
                         hex_rgb(cfg.get("outlineColor", "#FFFFFF")),
                         cfg.get("outlineSolid", False))
    person.save(ROOT / f"{gid}-cutout-outline.png")
    bg = build_background(gid, g, person, cfg)
    out = render(gid, g, bg, cfg)
    print(f"[{gid}] 完成 → {out.name}")
    return out


def main():
    data, tpl = load_config()
    force = "--force" in sys.argv
    ids = [a for a in sys.argv[1:] if not a.startswith("--")] or list(data.keys())
    for gid in ids:
        if gid not in data:
            print(f"未找到嘉宾: {gid}")
            continue
        build(gid, data[gid], force, tpl)


if __name__ == "__main__":
    main()
