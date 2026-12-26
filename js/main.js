/* ===== CONFIG – edit before going live ===== */
const CONFIG = {
  API_BASE: "",            // price server, e.g. https://mgw-price-server.onrender.com  (GET /price/XAU/AED). "" = demo prices
  REFRESH_MS: 30000,
  DEMO: { XAU: { AED: 439.0, SAR: 448.0 }, XAG: { AED: 5.45, SAR: 5.57 } },   // per gram, demo only
  RULES: {
    XAU: { min: 100, max: 1000, chips: [100, 250, 500, 1000], gchips: [0.5, 1, 1.5, 2], name: "Gold" },
    XAG: { min: 10, max: 100, chips: [10, 25, 50, 100], gchips: [1, 2, 5, 10], name: "Silver" },
  },
  APPS: {   // store links per country
    uae: { name: "MyGoldWallet (UAE)",
           android: "https://play.google.com/store/apps/details?id=com.mygoldwallet.app&pcampaignid=web_share",
           ios: "https://apps.apple.com/in/app/my-gold-wallet/id6720760587" },
    ksa: { name: "MGW KSA",
           android: "https://play.google.com/store/apps/details?id=com.mgwksa.mobile&pcampaignid=web_share",
           ios: "https://apps.apple.com/in/app/mgw-ksa/id6786497138" },
  },
};
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const getCur = () => { try { return localStorage.getItem("mgw_cur") || "AED"; } catch (e) { return "AED"; } };
const fmt = (n, d = 2) => Number(n).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

/* ---------- menu, reveal, year ---------- */
const burger = $(".burger"), menu = $("nav ul");
if (burger) {
  burger.addEventListener("click", () => { const o = menu.classList.toggle("open"); burger.setAttribute("aria-expanded", o); });
  $$("nav a, nav button").forEach(a => a.addEventListener("click", () => menu.classList.remove("open")));
}
const io = "IntersectionObserver" in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .1 }) : null;
$$(".rv").forEach(el => io ? io.observe(el) : el.classList.add("in"));
$$(".yr").forEach(e => e.textContent = new Date().getFullYear());

/* ---------- count-up stats ---------- */
$$("[data-count]").forEach(el => {
  const m = el.textContent.match(/^(\D*)([\d,]+)(.*)$/); if (!m || reduce) return;
  const [, pre, num, post] = m, target = +num.replace(/,/g, ""), comma = num.includes(",");
  const run = () => { const t0 = performance.now(); (function f(t) { const p = Math.min(1, (t - t0) / 1400), v = Math.round(target * (1 - Math.pow(1 - p, 3)));
    el.textContent = pre + (comma ? v.toLocaleString("en-US") : v) + post; if (p < 1) requestAnimationFrame(f); })(t0); };
  if (io) { const o = new IntersectionObserver(es => { if (es[0].isIntersecting) { run(); o.disconnect(); } }, { threshold: .6 }); o.observe(el); } else run();
});

/* ---------- carousels ---------- */
function carousel(items, dots, ms, prev, next) {
  if (!items.length) return;
  let i = 0, t;
  const show = n => { i = (n + items.length) % items.length; items.forEach((s, k) => s.classList.toggle("on", k === i)); dots.forEach((d, k) => d.classList.toggle("on", k === i)); };
  const auto = () => { clearInterval(t); if (!reduce) t = setInterval(() => show(i + 1), ms); };
  dots.forEach((d, k) => d.addEventListener("click", () => { show(k); auto(); }));
  prev && prev.addEventListener("click", () => { show(i - 1); auto(); });
  next && next.addEventListener("click", () => { show(i + 1); auto(); });
  auto();
}
const hero = $(".hero2");
if (hero) carousel($$(".slide", hero), $$(".dots button", hero), 6500);
const ps = $(".pslider");
if (ps) carousel($$(".pslide", ps), $$(".pdots button", ps), 5500, $(".parr.l", ps), $(".parr.r", ps));

/* ---------- product tabs ---------- */
$$(".ptabs").forEach(bar => bar.addEventListener("click", e => {
  const b = e.target.closest("button[data-m]"); if (!b) return;
  $$("button", bar).forEach(x => x.classList.toggle("on", x === b));
  $$(".mosaic").forEach(m => m.classList.toggle("on", m.id === b.dataset.m));
}));

/* ---------- currency + prices ---------- */
const st = { tab: "gold", unit: "cur", prices: {}, demo: false };
function syncMarket() { const c = getCur(); $$(".market button").forEach(b => b.classList.toggle("on", b.dataset.cur === c)); $$(".cur").forEach(e => e.textContent = c); }
$$(".market button").forEach(b => b.addEventListener("click", () => { try { localStorage.setItem("mgw_cur", b.dataset.cur); } catch (e) {} syncMarket(); loadPrices().then(() => document.dispatchEvent(new Event("curchange"))); }));
syncMarket();
async function loadPrices() {
  const c = getCur();
  for (const m of ["XAU", "XAG"]) {
    try {
      if (!CONFIG.API_BASE) throw 0;
      const r = await fetch(`${CONFIG.API_BASE}/price/${m}/${c}`); if (!r.ok) throw 0;
      const j = await r.json(); st.prices[m] = j.price_gram_24k ?? j.price_gram ?? j.price / 31.1035; st.demo = false;
    } catch (e) { st.prices[m] = CONFIG.DEMO[m][c]; st.demo = !CONFIG.API_BASE; }
  }
  ["pg", "hg"].forEach(id => { const e = document.getElementById(id); if (e) e.textContent = fmt(st.prices.XAU); });
  ["ps", "hs"].forEach(id => { const e = document.getElementById(id); if (e) e.textContent = fmt(st.prices.XAG); });
  const d = $("#demo"); if (d) d.style.display = st.demo ? "" : "none";
  document.dispatchEvent(new Event("pricesloaded"));
}

/* ---------- buy widget ---------- */
const app = $("#app");
if (app) {
  st.tab = app.dataset.start || "gold";
  const metal = () => (st.tab === "silver" ? "XAG" : "XAU");
  const amt = $("#amt"), side = $("#side"), rng = $("#rng"), hint = $("#hint"), go = $("#go"), minl = $("#minl"), maxl = $("#maxl"), chipsEl = $("#chips");
  function setup() {
    $$(".tabs button", app).forEach(b => b.classList.toggle("on", b.dataset.t === st.tab));
    const gm = st.tab === "gm";
    $("#p-buy").style.display = gm ? "none" : ""; $("#p-gm").style.display = gm ? "" : "none";
    if (gm) return;
    const R = CONFIG.RULES[metal()], p = st.prices[metal()] || CONFIG.DEMO[metal()][getCur()], cur = st.unit === "cur";
    chipsEl.innerHTML = (cur ? R.chips : R.gchips).map((v, i) => `<button data-v="${v}" class="${i === 0 ? "on" : ""}">${v}${cur ? "" : " g"}</button>`).join("");
    rng.min = cur ? R.min : +(R.min / p).toFixed(2); rng.max = cur ? R.max : +(R.max / p).toFixed(2); rng.step = cur ? 1 : 0.01;
    amt.value = (cur ? R.chips : R.gchips)[0]; minl.textContent = cur ? R.min : rng.min + " g"; maxl.textContent = cur ? R.max : rng.max + " g";
    go.textContent = `Proceed to Buy ${R.name}`; calc();
  }
  function calc() {
    if (st.tab === "gm") return;
    const R = CONFIG.RULES[metal()], p = st.prices[metal()]; if (!p) return;
    const cur = st.unit === "cur", v = parseFloat(amt.value) || 0, value = cur ? v : v * p, grams = cur ? v / p : v;
    side.textContent = cur ? `${grams.toFixed(2)} gm` : `${getCur()} ${fmt(value)}`;
    rng.value = v; rng.style.setProperty("--v", ((v - rng.min) / (rng.max - rng.min) * 100 || 0) + "%");
    $$("#chips button").forEach(b => b.classList.toggle("on", +b.dataset.v === v));
    const bad = value > 0 && value < R.min;
    hint.textContent = bad ? `Minimum purchase is ${getCur()} ${R.min}.` : "Final price is confirmed at checkout in the app.";
    hint.className = "hint" + (bad ? " err" : ""); go.disabled = !(value >= R.min);
  }
  $$(".tabs button", app).forEach(b => b.addEventListener("click", () => { st.tab = b.dataset.t; setup(); }));
  $$("input[name=unit]", app).forEach(r => r.addEventListener("change", () => { st.unit = r.value; setup(); }));
  amt.addEventListener("input", calc);
  rng.addEventListener("input", () => { amt.value = st.unit === "cur" ? Math.round(rng.value) : (+rng.value).toFixed(2); calc(); });
  chipsEl.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; amt.value = b.dataset.v; calc(); });
  $$(".gmchip", app).forEach(c => c.addEventListener("click", () => { $$(".gmchip", app).forEach(x => x.classList.toggle("on", x === c)); $("#gmamt").textContent = c.dataset.v; }));
  const d = $("#gmdate"); if (d) { const t = new Date(); t.setDate(t.getDate() + 1); d.value = t.toISOString().slice(0, 10); d.min = d.value; }
  document.addEventListener("curchange", setup);
  loadPrices().then(setup);
} else loadPrices();
setInterval(loadPrices, CONFIG.REFRESH_MS);
document.addEventListener("pricesloaded", () => { if (app && $("#amt") && !$("#amt").value) $$(".tabs button.on", app)[0]?.click(); });

/* ---------- Get the app: country -> phone OS -> store ---------- */
const ua = navigator.userAgent || "";
const isIOS = /iPad|iPhone|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
const isAndroid = /Android/i.test(ua);
const modal = $("#appmodal");
function closeModal() { modal.classList.remove("on"); }
function goStore(country) {
  const a = CONFIG.APPS[country];
  if (isIOS) { location.href = a.ios; return; }
  if (isAndroid) { location.href = a.android; return; }
  // desktop: show both stores for the chosen country
  $("#am1").style.display = "none"; $("#am2").style.display = "";
  $("#am2t").textContent = `Download ${a.name}`;
  $("#st-ios").href = a.ios; $("#st-and").href = a.android;
  $("#st-ios").target = $("#st-and").target = "_blank";
}
function openApp() { $("#am1").style.display = ""; $("#am2").style.display = "none"; modal.classList.add("on"); }
if (modal) {
  document.addEventListener("click", e => {
    const t = e.target.closest("[data-app]"); if (t) { e.preventDefault(); openApp(); return; }
    const c = e.target.closest("[data-country]"); if (c) { goStore(c.dataset.country); return; }
    if (e.target.closest("[data-back]")) { openApp(); return; }
    if (e.target.closest("[data-close]") || e.target === modal) closeModal();
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape") closeModal(); });
}
