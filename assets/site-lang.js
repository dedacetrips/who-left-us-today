/* 站点通用语言控制器：首页 / 知识页 / 墓志铭页共用（历史页保留自身实现，localStorage 键一致）。 */
(function () {
  const KEY = "wlu_lang";
  const COMMON = {
    zh: {
      brand: "今天谁离开了我们",
      navToday: "今日",
      navHistory: "历史",
      navKnowledge: "知识",
      navEpitaphs: "墓志铭",
      navLifeNight: "生命之夜",
      close: "关闭",
      share: "分享",
      backToTop: "回到顶部"
    },
    en: {
      brand: "Who Left Us Today",
      navToday: "Today",
      navHistory: "History",
      navKnowledge: "Knowledge",
      navEpitaphs: "Epitaphs",
      navLifeNight: "Life Night",
      close: "Close",
      share: "Share",
      backToTop: "Back to top"
    }
  };

  function readStored() {
    try {
      const v = localStorage.getItem(KEY);
      return v === "zh" || v === "en" ? v : "";
    } catch (e) { return ""; }
  }

  let lang = readStored() || "zh";

  function applyCommon() {
    const t = COMMON[lang] || COMMON.zh;
    document.documentElement.lang = lang === "en" ? "en" : "zh-CN";
    const setText = (sel, value) => {
      const el = document.querySelector(sel);
      if (el && value) el.textContent = value;
    };
    setText("#brandName", t.brand);
    setText("#navToday", t.navToday);
    setText("#navHistory", t.navHistory);
    setText("#navKnowledge", t.navKnowledge);
    setText("#navEpitaphs", t.navEpitaphs);
    setText("#navLifeNight", t.navLifeNight);
    /* 关闭/分享按钮用图标呈现，仅更新无障碍标签，不覆盖 ✕ 图标 */
    const sheetClose = document.querySelector("#sheetClose");
    if (sheetClose) sheetClose.setAttribute("aria-label", t.close);
    const sheetShare = document.querySelector("#sheetShare");
    if (sheetShare) sheetShare.setAttribute("aria-label", t.share);
    const top = document.querySelector("#toTop");
    if (top) top.setAttribute("aria-label", t.backToTop);
    document.querySelectorAll("#langSwitch button[data-lang]").forEach(b => {
      b.classList.toggle("on", b.dataset.lang === lang);
      b.setAttribute("aria-pressed", b.dataset.lang === lang ? "true" : "false");
    });
  }

  function setLang(next, remember) {
    if (next !== "zh" && next !== "en") return;
    const changed = next !== lang;
    lang = next;
    if (remember) {
      try { localStorage.setItem(KEY, next); } catch (e) {}
    }
    applyCommon();
    if (changed) {
      window.dispatchEvent(new CustomEvent("site:langchange", { detail: { lang: next } }));
    }
  }

  function detect(cb) {
    const stored = readStored();
    if (stored) { cb(stored); return; }
    /* 纯浏览器语言判断：不请求外部 IP 接口，避免 CORS / 429 报错与首屏语言闪烁。
       用户始终可以通过右上角语言按钮手动覆盖（手动值写入 localStorage，优先于这里）。 */
    const primary = (navigator.language || (navigator.languages && navigator.languages[0]) || "").toLowerCase();
    cb(primary.startsWith("zh") ? "zh" : "en");
  }

  function init() {
    const box = document.querySelector("#langSwitch");
    if (box) {
      box.addEventListener("click", e => {
        const b = e.target.closest("button[data-lang]");
        if (b) setLang(b.dataset.lang, true);
      });
    }
    detect(next => setLang(next, false));
  }

  applyCommon();
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }

  window.SiteLang = {
    get: () => lang,
    peek: () => readStored() || "zh",
    set: setLang,
    applyCommon
  };
})();
