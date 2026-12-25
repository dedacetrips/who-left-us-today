# -*- coding: utf-8 -*-
"""
生成 archive.html（历史档案页）

- 直接复用 index.html 的整段 <style>，保证列表卡片/时间轴/抽屉视觉与主站像素级一致
- 只追加少量历史页专属样式（年份切换条、精简说明）
- 页面逻辑写在模板里，不依赖构建产物

用法: python3.11 scripts/build_archive_html.py
"""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(BASE, 'index.html')
OUT = os.path.join(BASE, 'archive.html')

# 抽取主站 CSS
s = open(INDEX, encoding='utf-8').read()
a = s.find('<style>'); b = s.find('</style>', a) + len('</style>')
BASE_CSS = s[a:b]

EXTRA_CSS = """
<style>
/* ── 历史页专属 ── */
.archive-banner{
  border:1px solid var(--line-2);padding:12px 14px;margin-top:22px;
  font-size:12.5px;color:var(--ink-2);line-height:1.75;background:var(--paper-2);
}
.archive-banner b{color:var(--ink);font-weight:600}
a.back{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line-2)}
a.back:hover{border-color:var(--ink)}
/* ── 左侧年份时间轴（桌面）/ 顶部横滑（移动） ── */
.archive-layout{display:flex;gap:26px;align-items:flex-start;margin-top:6px}
.year-rail{
  width:118px;flex:0 0 118px;position:sticky;top:84px;
  max-height:calc(100vh - 108px);overflow-y:auto;
  padding:4px 0 10px;scrollbar-width:none;-ms-overflow-style:none;
}
.year-rail::-webkit-scrollbar{display:none}
.year-list{position:relative;display:flex;flex-direction:column;gap:14px}
.year-list::before{
  content:"";position:absolute;left:4px;top:7px;bottom:7px;
  border-left:1px dashed var(--line-2);
}
.year-item{
  position:relative;display:flex;align-items:center;gap:8px;
  text-decoration:none;color:var(--ink-3);font-family:var(--mono);
  font-size:12px;line-height:1;padding:1px 0;transition:color .18s;
}
.year-item .dot{
  width:9px;height:9px;flex:0 0 9px;border-radius:50%;
  border:1px solid var(--line-2);background:var(--paper);
  position:relative;z-index:1;transition:.18s;
}
.year-item .n{font-size:9px;opacity:.5;margin-left:auto}
.year-item:hover{color:var(--ink)}
.year-item:hover .dot{border-color:var(--ink)}
.year-item.on{color:var(--ink);font-weight:600}
.year-item.on .dot{background:var(--ink);border-color:var(--ink)}
.year-item[aria-current="page"] .y{text-decoration:underline;text-underline-offset:3px}
.archive-main{flex:1;min-width:0}
@media (max-width:900px){
  .archive-layout{display:block}
  .year-rail{position:static;width:auto;max-height:none;overflow:visible;padding:0;margin-bottom:10px}
  .year-list{
    flex-direction:row;overflow-x:auto;gap:7px;padding-bottom:12px;
    border-bottom:1px solid var(--line);scrollbar-width:none;-ms-overflow-style:none;
  }
  .year-list::-webkit-scrollbar{display:none}
  .year-list::before{display:none}
  .year-item{
    flex:0 0 auto;border:1px solid var(--line-2);padding:7px 12px;
    border-radius:2px;gap:6px;white-space:nowrap;
  }
  .year-item .dot{display:none}
  .year-item .n{margin-left:2px}
  .year-item.on{border-color:var(--ink)}
}
.year-meta{
  display:flex;align-items:baseline;justify-content:space-between;
  padding:20px 0 4px;
}
.year-meta .ym-t{font-family:var(--serif);font-size:22px;letter-spacing:.04em}
.year-meta .ym-s{font-size:11px;letter-spacing:.14em;color:var(--ink-4)}
.loading-year{padding:60px 0;text-align:center;color:var(--ink-3);font-size:13px}
.card-role.archive-role{color:var(--ink-2)}
.no-result{padding:60px 0;text-align:center;color:var(--ink-3)}
.no-result .big{font-family:var(--serif);font-size:40px;color:var(--line-2);line-height:1}
.no-result p{font-size:13px;line-height:1.8;margin-top:12px}
/* ── Hero 小字叙述 + 署名 ── */
.hero-statement{
  font-family:var(--serif);font-size:14px;line-height:1.9;
  color:var(--ink-2);margin:0 0 8px;max-width:62ch;letter-spacing:.01em;
}
.hero-sign{
  font-family:var(--serif);font-size:12px;color:var(--ink-3);
  text-align:right;letter-spacing:.06em;margin:0 0 2px;max-width:62ch;
}
/* ── 语言切换 ── */
.lang-switch{
  display:inline-flex;align-items:center;border:1px solid var(--line-2);
  border-radius:2px;overflow:hidden;font-size:11px;letter-spacing:.06em;
}
.lang-switch button{
  appearance:none;border:0;background:transparent;color:var(--ink-3);
  font:inherit;padding:5px 11px;cursor:pointer;transition:.18s;line-height:1;
}
.lang-switch button + button{border-left:1px solid var(--line-2)}
.lang-switch button.on{background:var(--ink);color:var(--paper);font-weight:600}
.lang-switch button:not(.on):hover{color:var(--ink)}
/* ── 双语简介 ── */
.card-summary{
  font-size:11.5px;line-height:1.6;color:var(--ink-3);
  margin:4px 0 6px;display:-webkit-box;-webkit-line-clamp:2;
  -webkit-box-orient:vertical;overflow:hidden;
}
.sheet-summary{
  font-family:var(--serif);font-size:14px;line-height:1.75;color:var(--ink-2);
  margin:2px 0 16px;padding-left:12px;border-left:2px solid var(--line-2);
}
.sheet-note{
  font-size:11px;color:var(--ink-4);letter-spacing:.03em;margin:14px 0 4px;
}
</style>
"""

HTML = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="theme-color" content="#000000">
<title>今天谁离开了我们</title>
<link rel="icon" href="data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgMTAwIDEwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIiBhcmlhLWhpZGRlbj0idHJ1ZSI+PHBhdGggZD0iTTUwLjAwLDU5LjUwIEw0OS4xOSw2MC4yNCBMNDguNzUsNjAuOTcgTDQ4LjM5LDYxLjcxIEw0OC4wOCw2Mi40NSBMNDcuODEsNjMuMTggTDQ3LjU2LDYzLjkyIEw0Ny4zMyw2NC42NSBMNDcuMTMsNjUuMzkgTDQ2Ljk0LDY2LjEyIEw0Ni43Nyw2Ni44NSBMNDYuNjEsNjcuNTggTDQ2LjQ2LDY4LjMxIEw0Ni4zMiw2OS4wNCBMNDYuMTksNjkuNzcgTDQ0Ljk5LDc3LjY3IEM0My4zMiw4My44MiAzOS4wMSw4OC44OSAzMy41NSw5Mi4wNiBDNDMuNDksOTUuNjggNTYuNTEsOTUuNjggNjYuNDUsOTIuMDYgQzYwLjk5LDg4Ljg5IDU2LjY4LDgzLjgyIDU1LjAxLDc3LjY3IEw1My44Miw3MC40OSBDNTMuNDQsNjguMjMgNTIuNDgsNjUuOTkgNTEuMDIsNjMuOTkgTDQ4LjI1LDYwLjI0IEM0OC44Myw1OS45NyA0OS41Nyw1OS43MyA1MC4wMCw1OS41MCBaIiBmaWxsPSIjZmZmIi8+PC9zdmc+">
__BASE_CSS__
__EXTRA_CSS__
</head>
<body>
<div class="mourn-band"></div>

<header class="topbar">
  <div class="brand">
    <div class="brand-mark"><svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M50 60 L30 92 Q50 98 70 92 Z" fill="#fff"/></svg></div>
    <div class="brand-name" id="brandName">今天谁离开了我们</div>
  </div>
  <div class="topbar-spacer"></div>
  <nav class="topnav" aria-label="站点导航">
    <a href="index.html" id="navToday">今天</a>
    <a href="services.html" id="navServices">生命服务图谱</a>
  </nav>
  <div class="lang-switch" id="langSwitch" role="group" aria-label="Language / 语言">
    <button type="button" data-lang="zh" class="on">中文</button>
    <button type="button" data-lang="en">EN</button>
  </div>
</header>

<main class="wrap">
  <section class="hero">
    <p class="hero-kicker">WHO LEFT US . TODAY</p>
    <p class="hero-statement">伊壁鸠鲁说："死亡对我们而言，什么也不是——我们存在时，它尚未到来；它到来时，我们已不在。"可我们依然记下每一个名字。因为死亡或许与逝者无关，却与留下来的人有关：记住他们，是我们对待生命的方式。</p>
    <p class="hero-sign">——冥冥之中团队</p>
    <p class="hero-sub" id="heroSub"></p>
  </section>

  <section class="stats">
    <div class="stat"><span class="stat-n" id="sTotal">—</span><span class="stat-l" id="sTotalLabel">—</span></div>
    <div class="stat"><span class="stat-n" id="sAvg">—</span><span class="stat-l" id="sAvgLabel">—</span></div>
  </section>

  <div class="archive-layout">
    <aside class="year-rail" aria-label="年份导航">
      <nav class="year-list" id="yearList"></nav>
    </aside>

    <div class="archive-main">
      <div class="toolbar" style="top:69px">
        <div class="chips" id="chips"></div>
        <div class="search-row">
          <label class="search-box">
            <svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5" stroke-linecap="round"/></svg>
            <input type="search" id="searchInput" placeholder="在当前年份搜索姓名、国家地区或身份…" autocomplete="off">
          </label>
        </div>
        <div class="result-row"><span class="result-count" id="resultCount"></span></div>
      </div>

      <div class="year-meta">
        <div class="ym-t" id="yearTitle">—</div>
        <div class="ym-s" id="yearRange">—</div>
      </div>

      <div class="timeline" id="timeline">
        <div class="loading-year">正在加载档案…</div>
      </div>

      <div class="load-more" id="loadMore" role="button" tabindex="0" aria-label="加载更多">
        <span class="load-spin"></span>加载更多 <span class="load-num"></span>
      </div>
    </div>
  </div>

  <footer class="foot">
    <p>逝世日期以逝者本国媒体或家属、供职机构公布的信息为准；死因仅在公开披露时记录。所有文字为编辑整理，不作商业用途。</p>
    <p class="foot-copy">© 2026 MingMingStudio. All rights reserved. 本站文字、数据整理与页面编排受著作权保护；人物资料来自公开报道，版权归原权利人。仅供纪念、教育与研究，禁止整站镜像、批量转售及移除署名；引用请注明出处。</p>
    <p class="foot-org">本网站由对生命及死亡教育感兴趣的伙伴组成的去中心化团队冥冥之中（MingMingStudio）负责运营与管理。</p>
    <div class="sign">WHO LEFT US .TODAY — 记住你终将离去</div>
  </footer>
</main>

<div class="overlay" id="overlay"></div>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="sheetName" tabindex="-1">
  <div class="sheet-grip"><i></i><button class="sheet-close" id="sheetClose" aria-label="关闭">✕</button></div>
  <div class="sheet-inner" id="sheetInner"></div>
</div>

<button class="to-top" id="toTop" aria-label="回到顶部">↑</button>

<script src="data/sri-manifest.js"></script>
<script src="archive-data/archive-index.js"></script>
<script src="archive-data/i18n.js"></script>
<script>
/* ═══════════ SRI 完整性校验 ═══════════
   data/sri-manifest.js 提供各数据文件的 SHA-384。
   动态加载脚本时带 integrity（浏览器原生校验）；校验失败则去掉 integrity 重试一次，
   保证数据更新后即便漏跑 build_sri.py 也不会白屏。 */
function sriLoad(src, opts){
  opts = opts || {};
  const integrity = (window.SRI_MANIFEST || {})[src] || "";
  let retried = false;
  function attempt(useSRI){
    const s = document.createElement("script");
    s.src = src;
    if (useSRI && integrity){ s.integrity = integrity; s.crossOrigin = "anonymous"; }
    let done = false;
    const timer = setTimeout(() => { if (!done) fail(); }, opts.timeout || 20000);
    function ok(){
      if (done) return; done = true; clearTimeout(timer);
      if (opts.check && !opts.check()){ s.remove(); fail(); return; }
      opts.onload && opts.onload(s);
    }
    function fail(){
      if (done) return; done = true; clearTimeout(timer); s.remove();
      if (useSRI && integrity && !retried){ retried = true; attempt(false); return; }
      opts.onerror && opts.onerror();
    }
    s.onload = ok; s.onerror = fail;
    document.head.appendChild(s);
  }
  attempt(true);
}

/* ═══════════ 历史档案页 ═══════════
   数据：archive-data/YYYY.js（window.ARCHIVE_YYYY 对象数组），一次加载一年。
   索引：archive-data/archive-index.js（window.ARCHIVE_INDEX），首屏即可渲染左侧年份轴与统计。
*/
const IDX = window.ARCHIVE_INDEX || {years:[], total:0, fieldOrder:[]};
const I18N = window.ARCHIVE_I18N || {country:{},field:{},category:{},cause:{},ui:{},heroCN:'',heroEN:''};
const $ = s => document.querySelector(s);
const pad = n => String(n).padStart(2,"0");
const WEEK = ["星期日","星期一","星期二","星期三","星期四","星期五","星期六"];
const WEEK_EN = ["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"];
const parseD = s => { const [y,m,d] = s.split("-").map(Number); return new Date(y, m-1, d); };
const fmtDot = s => { const dt = parseD(s); return `${pad(dt.getMonth()+1)}.${pad(dt.getDate())}`; };
const fmtCn  = s => { const dt = parseD(s); return `${dt.getFullYear()} 年 ${dt.getMonth()+1} 月 ${dt.getDate()} 日`; };
const fmtEn  = s => { const dt = parseD(s); const m=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][dt.getMonth()]; return `${m} ${dt.getDate()}, ${dt.getFullYear()}`; };

/* ═══════════ 语言：zh / en ═══════════ */
let LANG = "zh";
const LS_KEY = "wlu_lang";
const T = (k) => (LANG==="en" ? (I18N.ui[k] ?? k) : k);
/* 结构化字段翻译 */
function trCountry(c){
  if (!c) return c;
  return c.split(";").map(x => {
    const p = x.trim();
    return (LANG==="en" && I18N.country[p]) ? I18N.country[p] : p;
  }).join(LANG==="en" ? ", " : ";");
}
function trField(f){ return (LANG==="en" && I18N.field[f]) ? I18N.field[f] : f; }
function trCat(c){ return (LANG==="en" && I18N.category[c]) ? I18N.category[c] : c; }
function trCause(c){ return (LANG==="en" && I18N.cause[c]) ? I18N.cause[c] : c; }
/* 身份字段：中文模式优先 identityCN；英文模式优先 identityEn（已剥离人名）；
   无对应字段时回退原 identity；英文模式含中文时用「国别 + 领域」拼装。 */
function trIdentity(r){
  if (LANG!=="en") return (r.idcn || r.r || "");
  const raw = (r.iden || r.r || "");
  if (raw && !/[\u4e00-\u9fff]/.test(raw)) return raw;
  // 含中文：用「国别 + 领域标签」拼英文，避免中文残留
  const nation = trCountry(r.c).split(",")[0].trim();
  const fields = (r.f||[]).map(trField).join(", ");
  return [nation, fields].filter(Boolean).join(" — ") || "—";
}
/* 简介：英文用 summary（已英文化），中文用 summaryCN */
function trSummary(x){
  if (LANG==="en") return (x.summaryEn||"");
  const cn = (x.summaryCn||"").trim();
  const idc = (x.idcn||"").trim();
  // 中文模式：简介与身份重复时不显示（避免「演员 / 演员」两行）
  if (cn && idc && (cn===idc || (cn.length<=14 && (idc.includes(cn)||cn.includes(idc))))) return "";
  return cn;
}
/* 姓名：英文模式优先显示原文名 */
function trName(x){ return (LANG==="en" && x.o) ? x.o : x.n; }

let curYear = null;          // 当前年份字符串
let RAW = [];                // 当前年份原始数据
let DATA = [];               // 当前年份映射后数据
let PORTRAITS = {};          // 姓名 -> 头像路径（仅 2026 有）
let activeField = "全部";
let keyword = "";
let currentList = [], renderedCount = 0, lastDate = null, lastDayEl = null, lastMonth = null, monthCounts = {};
let suppressLoad = false, loading = false;
const PAGE_SIZE = 50;

/* 头像加载失败兜底：回退成姓名首字方块（与主站一致） */
document.addEventListener("error", (e) => {
  const img = e.target;
  if (!img || img.tagName !== "IMG") return;
  const box = img.parentElement;
  if (!box || !box.classList.contains("has-face")) return;
  const name = img.getAttribute("alt") || "";
  box.classList.remove("has-face");
  img.remove();
  box.textContent = name.replace(/·/g, "").slice(0, 1) || "?";
}, true);

/* ── 首屏统计 ── */
const yMin = IDX.years[IDX.years.length-1]?.year || "";
const yMax = IDX.years[0]?.year || "";
function renderHeroSub(){
  $("#heroSub").textContent = LANG==="en"
    ? `${yMin} — ${yMax}　·　${IDX.total.toLocaleString("en-US")} people`
    : `${yMin} — ${yMax}　·　共 ${IDX.total.toLocaleString("zh-CN")} 位`;
}
renderHeroSub();

/* ── 左侧年份时间轴 ── */
const yearList = $("#yearList");
function renderYears(){
  yearList.innerHTML = IDX.years.map(y => {
    const compact = y.count >= 1000 ? (y.count/1000).toFixed(1) + "k" : String(y.count);
    const on = y.year === curYear;
    const title = LANG==="en" ? `${y.year} · ${y.count.toLocaleString('en-US')}` : `${y.year} 年 · ${y.count.toLocaleString('zh-CN')} 条`;
    return `<a class="year-item ${on?'on':''}" href="#y${y.year}" data-y="${y.year}"
      ${on?'aria-current="page"':''} title="${title}">
      <span class="dot"></span><span class="y">${y.year}</span><span class="n">${compact}</span>
    </a>`;
  }).join("");
}
yearList.addEventListener("click", e => {
  const b = e.target.closest(".year-item");
  if (!b) return;
  e.preventDefault();
  const y = b.dataset.y;
  if (y === curYear) return;
  history.pushState(null, "", "#y" + y);
  loadYear(y, true);
});
window.addEventListener("popstate", () => {
  const m = location.hash.match(/^#y(\d{4})$/);
  const target = (m && IDX.years.some(y => y.year === m[1]))
    ? m[1]
    : (IDX.years[0] || {}).year;
  if (target && target !== curYear) loadYear(target, true);
});

/* ── 加载某年 ── */
let scrollMode = "top";
function loadYear(year, fromUser){
  const meta = IDX.years.find(y => y.year === year);
  if (!meta || loading) return;
  scrollMode = fromUser ? "list" : "top";
  curYear = year;
  loading = true;
  renderYears();
  activeField = "全部"; keyword = "";
  $("#searchInput").value = "";
  const loc = LANG==="en" ? "en-US" : "zh-CN";
  $("#yearTitle").textContent = LANG==="en" ? String(year) : year + " 年";
  $("#yearRange").textContent = LANG==="en"
    ? `${meta.count.toLocaleString(loc)} people · avg. age ${meta.avgAge}`
    : `${meta.count.toLocaleString(loc)} 位 · 平均 ${meta.avgAge} 岁`;
  $("#sTotal").innerHTML = meta.count.toLocaleString(loc) + `<small>${LANG==="en"?"":"位"}</small>`;
  $("#sTotalLabel").textContent = LANG==="en" ? `Deaths in ${year}` : `${year}年逝者数`;
  $("#sAvg").innerHTML = meta.avgAge + `<small>${LANG==="en"?"":"岁"}</small>`;
  $("#sAvgLabel").textContent = LANG==="en" ? `Average age in ${year}` : `${year}年平均享年`;
  $("#timeline").innerHTML = `<div class="loading-year">${LANG==="en"
    ? `Loading ${year} archive (${meta.count.toLocaleString(loc)} records)…`
    : `正在加载 ${year} 年档案（${meta.count.toLocaleString(loc)} 条）…`}</div>`;
  $("#chips").innerHTML = "";
  $("#resultCount").textContent = "";

  // 已加载过则直接用缓存
  const varName = meta.var;
  if (window[varName]) { finishLoad(window[varName], meta); return; }

  sriLoad(meta.file, {
    check: () => !!window[varName],
    onload: () => { finishLoad(window[varName], meta); },
    onerror: () => {
      $("#timeline").innerHTML = `<div class="no-result"><div class="big">†</div><p>${year} 年档案加载失败，请检查网络后重试。</p></div>`;
      loading = false;
    }
  });
}

function finishLoad(arr, meta){
  RAW = arr;
  DATA = arr.map(x => ({
    d: x.date, n: x.name, o: x.nameOrig || "", age: x.age || 0, c: x.country || "",
    f: x.fields || [], r: x.identity || "", idcn: x.identityCN || "", iden: x.identityEn || "", id: x.id,
    summaryEn: x.summary || "", summaryCn: x.summaryCN || "",
    bio: x.bio || "", facts: x.facts || [],
    obit: x.obit || null, portrait: x.portrait || null,
    src: x.source || "", wiki: x.wikipedia || null,
    cause: x.causeOfDeath || null, causeCat: x.causeCategory || null
  }));
  PORTRAITS = {};
  DATA.forEach(x => { if (x.portrait) PORTRAITS[x.n] = x.portrait; });
  loading = false;
  renderChips();
  render({mode: scrollMode});
  scrollMode = "top";
}

/* ── 筛选器 ── */
function allFields(){
  const fc = IDX.years.find(y => y.year === curYear).fields || {};
  return (IDX.fieldOrder || []).filter(f => fc[f]);
}
function renderChips(){
  const fc = IDX.years.find(y => y.year === curYear).fields || {};
  const items = [{k:"全部", n:IDX.years.find(y=>y.year===curYear).count}].concat(
    allFields().map(f => ({k:f, n:fc[f]||0}))
  );
  $("#chips").innerHTML = items.map(({k,n}) => `
    <button class="chip ${k===activeField?'on':''}" data-k="${k}">${trField(k)}<span class="num">${n}</span></button>
  `).join("");
}
$("#chips").addEventListener("click", e => {
  const b = e.target.closest(".chip");
  if (!b) return;
  activeField = b.dataset.k; renderChips(); render();
});
$("#searchInput").addEventListener("input", e => {
  keyword = e.target.value.trim().toLowerCase();
  if (keyword && activeField !== "全部"){ activeField = "全部"; renderChips(); }
  render();
});

function match(x){
  if (activeField !== "全部" && !x.f.includes(activeField)) return false;
  if (!keyword) return true;
  const pool = [x.n, x.o, x.c, trCountry(x.c), x.r,
    x.f.join(" "), x.f.map(trField).join(" "), x.summaryEn, x.summaryCn].join(" ");
  return pool.toLowerCase().includes(keyword);
}

/* ── 渲染时间轴 ── */
const timelineEl = $("#timeline");
function resultText(){
  const loc = LANG==="en" ? "en-US" : "zh-CN";
  if (LANG==="en"){
    return currentList.length === DATA.length
      ? `${currentList.length.toLocaleString(loc)} records · shown ${renderedCount}`
      : `${currentList.length.toLocaleString(loc)} / ${DATA.length.toLocaleString(loc)} · shown ${renderedCount}`;
  }
  return currentList.length === DATA.length
    ? `${currentList.length.toLocaleString(loc)} 条记录 · 已显示 ${renderedCount}`
    : `${currentList.length.toLocaleString(loc)} / ${DATA.length.toLocaleString(loc)} 条 · 已显示 ${renderedCount}`;
}
const PERSON_UNIT = () => (LANG==="en" ? "" : " 位");
function applyScroll(opt){
  if (!opt || opt.mode !== "list"){ window.scrollTo(0, 0); return; }
  // 等时间轴 DOM 插入完成后再滚动，否则 smooth 动画会被布局重绘打断
  requestAnimationFrame(() => {
    const layout = document.querySelector(".archive-layout");
    const top = layout ? layout.getBoundingClientRect().top + window.scrollY - 78 : 0;
    window.scrollTo({top: Math.max(0, top), behavior: "smooth"});
  });
}
function render(opt){
  currentList = DATA.filter(match);
  renderedCount = 0; lastDate = null; lastDayEl = null; lastMonth = null; monthCounts = {};
  timelineEl.innerHTML = "";
  suppressLoad = true;
  setTimeout(() => { suppressLoad = false; }, 250);
  $("#resultCount").textContent = resultText();
  if (!currentList.length){
    timelineEl.innerHTML = `<div class="no-result"><div class="big">†</div><p>${LANG==="en"
      ? 'No one matched.<br>Try another keyword, or tap "All".'
      : '没有找到符合条件的人。<br>试试换个关键词，或点回「全部」。'}</p></div>`;
    updateLoadMore(); applyScroll(opt); return;
  }
  appendBatch();
  applyScroll(opt);
}

function appendBatch(){
  if (renderedCount >= currentList.length){ updateLoadMore(); return; }
  const batch = currentList.slice(renderedCount, renderedCount + PAGE_SIZE);
  const byDate = {};
  batch.forEach(x => { (byDate[x.d] = byDate[x.d] || []).push(x); });
  const ds = Object.keys(byDate).sort().reverse();
  ds.forEach(d => {
    const items = byDate[d];
    if (d === lastDate && lastDayEl){
      const cards = lastDayEl.querySelector(".cards");
      cards.insertAdjacentHTML("beforeend", items.map(cardHTML).join(""));
      bindCards(cards, cards.querySelectorAll(".card").length - items.length);
      lastDayEl.querySelector(".day-count").textContent = cards.querySelectorAll(".card").length + PERSON_UNIT();
    } else {
      const m = d.slice(0,7);
      if (m !== lastMonth){
        const mm = +m.split("-")[1];
        const mn = LANG==="en" ? ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][mm-1] : (mm + " 月");
        timelineEl.insertAdjacentHTML("beforeend", `
          <div class="month-head">
            <span class="month-num">${mn}</span>
            <span class="month-cnt" data-month="${m}">0${PERSON_UNIT()}</span>
          </div>`);
        lastMonth = m; monthCounts[m] = 0;
      }
      const dt = parseD(d);
      timelineEl.insertAdjacentHTML("beforeend", `
        <section class="day">
          <header class="day-head">
            <div class="day-num">${fmtDot(d)}</div>
            <div class="day-week">${LANG==="en" ? WEEK_EN[dt.getDay()] : WEEK[dt.getDay()]}</div>
            <div class="day-count">${items.length}${PERSON_UNIT()}</div>
          </header>
          <div class="cards">${items.map(x => cardHTML(x)).join("")}</div>
        </section>`);
      lastDayEl = timelineEl.lastElementChild;
      bindCards(lastDayEl.querySelector(".cards"), 0);
      lastDate = d;
    }
    monthCounts[lastMonth] = (monthCounts[lastMonth] || 0) + items.length;
    const mh = timelineEl.querySelector(`.month-cnt[data-month="${lastMonth}"]`);
    if (mh) mh.textContent = monthCounts[lastMonth] + " 位";
  });
  renderedCount += batch.length;
  $("#resultCount").textContent = resultText();
  updateLoadMore();
}

function bindCards(container, fromIdx){
  const els = container.querySelectorAll(".card");
  for (let i = fromIdx; i < els.length; i++){
    const el = els[i];
    el.style.animationDelay = Math.min((i-fromIdx)*20, 220) + "ms";
    el.addEventListener("click", () => openSheet(+el.dataset.idx));
    el.addEventListener("keydown", e => {
      if (e.key === "Enter" || e.key === " "){ e.preventDefault(); openSheet(+el.dataset.idx); }
    });
  }
}

function updateLoadMore(){
  const el = $("#loadMore");
  if (!el) return;
  const loc = LANG==="en" ? "en-US" : "zh-CN";
  if (renderedCount >= currentList.length){
    el.innerHTML = LANG==="en"
      ? `<span class="load-done">All ${renderedCount} shown</span>`
      : `<span class="load-done">已显示全部 ${renderedCount} 位</span>`;
    el.classList.add("done");
  } else {
    el.innerHTML = LANG==="en"
      ? `Load more <span class="load-num">(shown ${renderedCount} / ${currentList.length.toLocaleString(loc)})</span>`
      : `加载更多 <span class="load-num">（已显示 ${renderedCount} / ${currentList.length.toLocaleString(loc)}）</span>`;
    el.classList.remove("done");
  }
}

const loadMoreEl = $("#loadMore");
if (loadMoreEl){
  const io = new IntersectionObserver(entries => {
    if (entries[0].isIntersecting && !suppressLoad && renderedCount < currentList.length) appendBatch();
  }, { rootMargin: "300px" });
  io.observe(loadMoreEl);
  loadMoreEl.addEventListener("click", () => {
    if (renderedCount < currentList.length) appendBatch();
  });
}

function escHtml(s){ return String(s||"").replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function mdInline(s){ return escHtml(s).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>"); }

/* ── 讣告原文（详情打开时按 id 分片按需加载，与主站一致） ── */
const obitsMap = () => window.OBITS_DATA || window.OBITS || null;
const OBIT_SHARDS = 16;
const obitShardState = {};
function obitShardOf(id){
  let h = 0x811c9dc5;
  const bytes = new TextEncoder().encode(String(id));
  for(let i=0;i<bytes.length;i++){ h ^= bytes[i]; h = Math.imul(h, 0x01000193) >>> 0; }
  return h % OBIT_SHARDS;
}
function loadObits(id, cb){
  if (obitsMap() && obitsMap()[id]){ cb(); return; }
  const shard = obitShardOf(id);
  let st = obitShardState[shard];
  if (!st){ st = obitShardState[shard] = {loading:false, loaded:false, queue:[], fallback:false}; }
  if (st.loaded){ cb(); return; }
  st.queue.push(cb);
  if (st.loading) return;
  st.loading = true;
  const flush = () => { st.loading=false; st.loaded=true; const q=st.queue; st.queue=[]; q.forEach(f=>f()); };
  const failAll = () => {
    st.loading=false; const q=st.queue; st.queue=[];
    const btn = $("#obitBtn .obit-btn-t");
    if (btn) btn.textContent = LANG==="en" ? "Obituary failed to load, tap to retry" : "讣告加载失败，点击重试";
  };
  const loadFull = () => {
    if (st.fallback){ failAll(); return; }
    st.fallback = true;
    sriLoad("data/obits.js", { timeout: 30000, check: () => !!obitsMap(), onload: flush, onerror: failAll });
  };
  sriLoad("data/obits-shards/s" + shard + ".js", {
    timeout: 15000,
    check: () => !!obitsMap(),
    onload: () => { if (!obitsMap()[id]) loadFull(); else flush(); },
    onerror: loadFull
  });
}
function obitText(o){
  if (LANG==="en") return (o.textEn || o.text || "");
  return (o.textCN || o.text || "");
}
function obitHTML(o){
  const en = LANG==="en";
  const body = obitText(o);
  if (o.level === "无公开讣告"){
    const m = body.match(en ? /\*\*Note\*\*:\s*([^\n]+)/ : /\*\*说明\*\*：([^\n]+)/);
    const lead = en ? "No public obituary found. " : "未检索到公开讣告。";
    return `<p class="obit-none">${lead}${m ? mdInline(m[1].trim()) : ""}</p>`;
  }
  if (en && !o.textEn){
    return `<div class="obit-body"><p>${en?"English translation not yet available.":""}</p></div>`;
  }
  const lines = body.split(/\n+/).map(s => s.trim()).filter(Boolean);
  let out = "", list = [];
  const flush = () => {
    if (list.length){ out += `<ul class="obit-list">${list.map(x => `<li>${mdInline(x)}</li>`).join("")}</ul>`; list = []; }
  };
  lines.forEach(s => {
    const li = s.match(/^[-•]\s+(.+)$/);
    if (li) list.push(li[1]);
    else { flush(); out += `<p>${mdInline(s)}</p>`; }
  });
  flush();
  let src = o.source || "";
  if (en && src.trim()==="（无）") src = "(none)";
  return `<div class="obit-body">${out}</div>${src ? `<div class="obit-src">${en?"Source":"来源"}：${escHtml(src)}</div>` : ""}`;
}
function bindObit(x){
  const btn = $("#obitBtn"), wrap = $("#obitWrap"), inner = $("#obitInner");
  if (!btn || !wrap || !inner) return;
  const label = btn.querySelector(".obit-btn-t"), lv = btn.querySelector(".obit-btn-lv");
  const closedLabel = () => inner.dataset.lv === "C" ? (LANG==="en"?"Obituary":"讣告情况") : (LANG==="en"?"Read obituary":"阅读讣告原文");
  const openLabel = () => inner.dataset.lv === "C" ? (LANG==="en"?"Collapse":"收起") : (LANG==="en"?"Collapse obituary":"收起讣告");
  btn.addEventListener("click", () => {
    if (wrap.classList.contains("open")){
      wrap.classList.remove("open"); btn.dataset.state = "closed";
      label.textContent = closedLabel();
      return;
    }
    if (inner.dataset.ready === LANG){
      wrap.classList.add("open"); btn.dataset.state = "open";
      label.textContent = openLabel();
      return;
    }
    label.textContent = LANG==="en" ? "Loading…" : "加载中…";
    loadObits(x.id, () => {
      const o = (obitsMap() || {})[x.id];
      if (!o){ label.textContent = LANG==="en" ? "Obituary unavailable" : "讣告暂不可用"; return; }
      inner.innerHTML = obitHTML(o);
      inner.dataset.ready = LANG;
      inner.dataset.lv = o.level === "无公开讣告" ? "C" : "AB";
      lv.textContent = o.level;
      wrap.classList.add("open"); btn.dataset.state = "open";
      label.textContent = openLabel();
    });
  });
}

function cardHTML(x){
  const idx = DATA.indexOf(x);
  const name = trName(x);
  const mono = escHtml(name.replace(/·/g,"").slice(0,1) || "?");
  const face = PORTRAITS[x.n]
    ? `<div class="mono has-face"><img src="${escHtml(PORTRAITS[x.n])}" alt="${escHtml(name)}" loading="lazy" decoding="async"></div>`
    : `<div class="mono">${mono}</div>`;
  const origLine = LANG==="en"
    ? (x.n && x.n!==name ? `<div class="card-orig">${escHtml(x.n)}</div>` : "")
    : `<div class="card-orig">${escHtml(x.o)}</div>`;
  const summary = trSummary(x);
  return `
    <article class="card" data-idx="${idx}" tabindex="0" role="button" aria-label="${LANG==="en"?"View ":"查看 "}${escHtml(name)}">
      ${face}
      <div class="card-main">
        <div class="card-name-row">
          <h3 class="card-name">${escHtml(name)}</h3>
          <span class="card-age">${x.age ? x.age + (LANG==="en" ? " yrs" : " 岁") : ""}</span>
        </div>
        ${origLine}
        <div class="card-role archive-role">${escHtml(trIdentity(x))}</div>
        ${summary ? `<div class="card-summary">${escHtml(summary)}</div>` : ""}
        <div class="card-tags">
          ${x.f.map(f => `<span class="tag primary">${escHtml(trField(f))}</span>`).join("")}
          ${x.c ? `<span class="tag">${escHtml(trCountry(x.c))}</span>` : ""}
        </div>
      </div>
      <div class="card-arrow">→</div>
    </article>`;
}

/* ── 详情抽屉 ── */
const overlay = $("#overlay"), sheet = $("#sheet"), sheetInner = $("#sheetInner");
let curIdx = -1, lastFocused = null;
function openSheet(idx){
  const x = DATA[idx];
  if (!x) return;
  if (curIdx === -1) lastFocused = document.activeElement;
  curIdx = idx;
  const en = LANG==="en";
  const dt = parseD(x.d);
  const name = trName(x);
  const unknown = en ? "Unknown" : "未详";
  const causeHtml = x.cause
    ? `${escHtml(trCause(x.cause))}${x.causeCat ? `<span class="fact-cat">${escHtml(trCat(x.causeCat))}</span>` : ""}`
    : `<span class="fact-none">${unknown}</span>`;
  const headFace = PORTRAITS[x.n]
    ? `<div class="sheet-mono has-face"><img src="${escHtml(PORTRAITS[x.n])}" alt="${escHtml(name)}"></div>`
    : `<div class="sheet-mono">${escHtml(name.replace(/·/g,"").slice(0,1) || "?")}</div>`;
  const origLine = en
    ? (x.n && x.n!==name ? `<div class="sheet-orig">${escHtml(x.n)}</div>` : "")
    : `<div class="sheet-orig">${escHtml(x.o)}</div>`;
  const summary = trSummary(x);
  const summaryHtml = summary ? `<p class="sheet-summary">${escHtml(summary)}</p>` : "";
  // 长文本（生平/要点/讣告）保留中文；英文模式标注说明
  const bioNote = en ? `<div class="sheet-note">Biography available in Chinese only</div>` : "";
  const bioHtml = x.bio ? `${bioNote}<p class="sheet-bio">${escHtml(x.bio)}</p>` : "";
  const factsHtml = (x.facts && x.facts.length)
    ? `<div class="sheet-sec-title">${en?"Key facts":"生平要点"}</div><ul class="fact-list">${x.facts.map(f => `<li>${escHtml(f)}</li>`).join("")}</ul>`
    : "";
  const obitHtml = x.obit ? `
    <button class="obit-btn" id="obitBtn" data-state="closed">
      <span class="obit-btn-t">${en?"Read obituary":"阅读讣告原文"}</span>
      <span class="obit-btn-r"><span class="obit-btn-lv"></span><span class="obit-btn-arrow">▾</span></span>
    </button>
    <div class="obit-wrap" id="obitWrap"><div class="obit-inner" id="obitInner"></div></div>` : "";
  sheetInner.innerHTML = `
    <div class="sheet-head">
      ${headFace}
      <div style="min-width:0">
        <h2 class="sheet-h1" id="sheetName">${escHtml(name)}</h2>
        ${origLine}
        <div class="sheet-role">${escHtml(trIdentity(x))}</div>
      </div>
    </div>
    ${summaryHtml}
    <div class="sheet-facts">
      <div class="fact"><span class="fact-k">${en?"Date of death":"卒日"}</span><span class="fact-v">${dt.getMonth()+1}.${dt.getDate()}</span></div>
      <div class="fact"><span class="fact-k">${en?"Age":"享年"}</span><span class="fact-v">${x.age ? x.age + (en?"":" 岁") : unknown}</span></div>
      <div class="fact"><span class="fact-k">${en?"Country / Region":"国家地区"}</span><span class="fact-v">${escHtml(x.c ? trCountry(x.c) : unknown)}</span></div>
      <div class="fact"><span class="fact-k">${en?"Cause of death":"死因"}</span><span class="fact-v">${causeHtml}</span></div>
    </div>
    ${bioHtml}
    ${factsHtml}
    ${obitHtml}
    <div class="sheet-src">${en?"Source":"资料来源"}：
      ${x.src ? `<a class="src-link" href="${escHtml(x.src)}" target="_blank" rel="noopener noreferrer">${escHtml(x.src.replace(/^https?:\/\//,"").replace(/\/$/,""))} ↗</a>` : `<span class="fact-none">${en?"Not marked":"未标注"}</span>`}
      <br>${en?"Date of death":"逝世日期"}：${en?fmtEn(x.d):fmtCn(x.d)}（${en?WEEK_EN[dt.getDay()]:WEEK[dt.getDay()]}）
      ${x.wiki ? `<br>${en?"Wikipedia":"维基百科"}：<a class="wiki-link" href="${escHtml(x.wiki)}" target="_blank" rel="noopener noreferrer">${en?"View entry":"查看条目"} ↗</a>` : ""}
    </div>
    <div class="sheet-nav">
      <button class="nav-btn" id="prevBtn" ${curIdx<=0?"disabled":""}>${en?"← Previous":"← 前一位"}</button>
      <button class="nav-btn" id="nextBtn" ${curIdx>=DATA.length-1?"disabled":""}>${en?"Next →":"后一位 →"}</button>
    </div>`;
  overlay.classList.add("show");
  sheet.classList.add("show");
  document.body.style.overflow = "hidden";
  sheet.scrollTop = 0;
  sheet.focus({ preventScroll: true });
  $("#prevBtn").onclick = () => openSheet(curIdx-1);
  $("#nextBtn").onclick = () => openSheet(curIdx+1);
  bindObit(x);
}
function closeSheet(){
  overlay.classList.remove("show");
  sheet.classList.remove("show");
  document.body.style.overflow = "";
  if (lastFocused && lastFocused.focus) lastFocused.focus({ preventScroll: true });
}
$("#sheetClose").onclick = closeSheet;
overlay.addEventListener("click", closeSheet);
document.addEventListener("keydown", e => { if (e.key === "Escape") closeSheet(); });

/* ── 回到顶部 ── */
const toTop = $("#toTop");
window.addEventListener("scroll", () => {
  toTop.classList.toggle("show", window.scrollY > 600);
}, {passive:true});
toTop.onclick = () => window.scrollTo({top:0, behavior:"smooth"});

/* ═══════════ 语言切换 / IP 判断 ═══════════ */
function applyStaticI18n(){
  // 页面静态文案（不随年份数据变）
  document.documentElement.lang = LANG==="en" ? "en" : "zh-CN";
  $("#langSwitch").querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.lang===LANG));
  $("#brandName") && ($("#brandName").textContent = LANG==="en" ? "Who Left Us Today" : "今天谁离开了我们");
  $("#navToday") && ($("#navToday").textContent = LANG==="en" ? "Today" : "今天");
  $("#navServices") && ($("#navServices").textContent = LANG==="en" ? "Life Services" : "生命服务图谱");
  const heroS = $(".hero-statement"); if (heroS) heroS.textContent = LANG==="en" ? I18N.heroEN : I18N.heroCN;
  const heroSign = $(".hero-sign"); if (heroSign) heroSign.textContent = LANG==="en" ? "— MingMingStudio" : "——冥冥之中团队";
  const kicker = $(".hero-kicker"); if (kicker) kicker.textContent = "WHO LEFT US . TODAY";
  $("#searchInput").placeholder = LANG==="en" ? "Search name, country or identity in this year…" : "在当前年份搜索姓名、国家地区或身份…";
  $("#toTop").setAttribute("aria-label", LANG==="en" ? "Back to top" : "回到顶部");
  $("#sheetClose").setAttribute("aria-label", LANG==="en" ? "Close" : "关闭");
  const foot = $(".foot");
  if (foot){
    const ps = foot.querySelectorAll("p");
    if (ps[0]) ps[0].textContent = LANG==="en"
      ? "Dates follow announcements by home-country media, family or institutions; causes of death are recorded only when publicly disclosed. All text is editorially compiled, for non-commercial use."
      : "逝世日期以逝者本国媒体或家属、供职机构公布的信息为准；死因仅在公开披露时记录。所有文字为编辑整理，不作商业用途。";
    if (ps[1]) ps[1].textContent = LANG==="en"
      ? "© 2026 MingMingStudio. All rights reserved. All text, data compilation and page layout are protected by copyright; biographical material comes from public reports and remains the property of the respective rights holders. For commemorative, educational and research use only. No full-site mirroring, bulk resale or removal of attribution. Please cite sources when quoting."
      : "© 2026 冥冥之中（MingMingStudio）· 版权所有。本站文字、数据整理与页面编排受著作权保护；人物资料来自公开报道，版权归原权利人。仅供纪念、教育与研究，禁止整站镜像、批量转售及移除署名；引用请注明出处。";
    if (ps[2]) ps[2].textContent = LANG==="en"
      ? "This site is run by MingMingStudio, a decentralized team of people interested in life and death education."
      : "本网站由对生命及死亡教育感兴趣的伙伴组成的去中心化团队冥冥之中（MingMingStudio）负责运营与管理。";
    const sign = foot.querySelector(".sign");
    if (sign) sign.textContent = LANG==="en" ? "WHO LEFT US .TODAY — Remember, you too will depart" : "WHO LEFT US .TODAY — 记住你终将离去";
  }
  renderHeroSub();
}
function setLang(lang, remember){
  if (lang===LANG) return;
  LANG = lang;
  if (remember) try { localStorage.setItem(LS_KEY, lang); } catch(e){}
  applyStaticI18n();
  renderYears();
  if (curYear){
    // 重渲染年份标题/统计（loadYear 里设置的文案）
    const meta = IDX.years.find(y => y.year === curYear);
    const loc = LANG==="en" ? "en-US" : "zh-CN";
    if (meta){
      $("#yearTitle").textContent = LANG==="en" ? String(curYear) : curYear + " 年";
      $("#yearRange").textContent = LANG==="en"
        ? `${meta.count.toLocaleString(loc)} people · avg. age ${meta.avgAge}`
        : `${meta.count.toLocaleString(loc)} 位 · 平均 ${meta.avgAge} 岁`;
      $("#sTotal").innerHTML = meta.count.toLocaleString(loc) + `<small>${LANG==="en"?"":"位"}</small>`;
      $("#sTotalLabel").textContent = LANG==="en" ? `Deaths in ${curYear}` : `${curYear}年逝者数`;
      $("#sAvg").innerHTML = meta.avgAge + `<small>${LANG==="en"?"":"岁"}</small>`;
      $("#sAvgLabel").textContent = LANG==="en" ? `Average age in ${curYear}` : `${curYear}年平均享年`;
    }
    // 用当前数据重渲染：重建 chips + 列表；详情若打开则同步
    renderChips();
    render({mode:"top"});
    if (curIdx >= 0) openSheet(curIdx);
  }
}
$("#langSwitch").addEventListener("click", e => {
  const b = e.target.closest("button[data-lang]");
  if (b) setLang(b.dataset.lang, true);
});
/* IP 判断：中国 -> 中文，其他 -> 英文；手动选择(localStorage)优先 */
function detectLangByIP(){
  // 1) 手动选择优先
  try {
    const saved = localStorage.getItem(LS_KEY);
    if (saved==="zh" || saved==="en"){ setLang(saved, false); return; }
  } catch(e){}
  // 2) IP 接口（多个备选，任一可用即可）
  const endpoints = [
    "https://ipwho.is/",
    "https://ipapi.co/json/"
  ];
  let done = false;
  const fallback = () => {
    if (done) return; done = true;
    // 3) 浏览器语言兜底
    const nav = (navigator.language||"").toLowerCase();
    setLang(nav.startsWith("zh") ? "zh" : "en", false);
  };
  let pending = endpoints.length;
  endpoints.forEach(url => {
    const ctl = new AbortController();
    const t = setTimeout(() => ctl.abort(), 3500);
    fetch(url, {signal: ctl.signal}).then(r => r.json()).then(d => {
      clearTimeout(t);
      if (done) return;
      let country = d.country_code || d.countryCode || d.country || "";
      if (typeof country==="string" && country.length>2) country = d.country_code || d.countryCode || "";
      country = String(country).toUpperCase();
      if (country){ done = true; setLang(country==="CN" ? "zh" : "en", false); }
      else if (--pending===0) fallback();
    }).catch(() => { clearTimeout(t); if (--pending===0) fallback(); });
  });
  setTimeout(fallback, 4200);
}

/* ── 启动：优先读 URL hash，否则默认最新年份 ── */
applyStaticI18n();
const hm = location.hash.match(/^#y(\d{4})$/);
const startYear = (hm && IDX.years.some(y => y.year === hm[1]))
  ? hm[1]
  : (IDX.years[0] || {}).year;
loadYear(startYear);
detectLangByIP();
</script>
</body>
</html>
'''

out = HTML.replace('__BASE_CSS__', BASE_CSS).replace('__EXTRA_CSS__', EXTRA_CSS)
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(out)
print(f'已生成 {os.path.basename(OUT)} ({len(out)} 字符)')
print('复用主站 CSS:', len(BASE_CSS), '字符')
