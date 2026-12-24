/* ===== CONFIG – edit before going live ===== */
const CONFIG = {
  API_BASE: "",            // your price server, e.g. https://api.mgwapp.com  (GET /price/XAU/AED). "" = DEMO prices
  REFRESH_MS: 30000,
  APP_URL: "get-started.html",   // where Proceed / Login / Sign Up send users (app or web login)
  DEMO: { XAU: { AED: 439.0, SAR: 448.0 }, XAG: { AED: 5.45, SAR: 5.57 } }, // per gram, demo only
  RULES: {
    XAU: { min: 100, max: 1000, chips: [100, 250, 500, 1000], gchips: [0.5, 1, 1.5, 2], name: "Gold" },
    XAG: { min: 10, max: 100, chips: [10, 25, 50, 100], gchips: [1, 2, 5, 10], name: "Silver" },
  },
};
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const getCur = () => localStorage.getItem("mgw_cur") || "AED";
const fmt = (n, d = 2) => Number(n).toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });

/* menu */
const burger = $(".burger"), menu = $("nav ul");
if (burger) {
  burger.addEventListener("click", () => { const o = menu.classList.toggle("open"); burger.setAttribute("aria-expanded", o); });
  $$("nav a").forEach(a => a.addEventListener("click", () => menu.classList.remove("open")));
}
/* reveal */
const io = "IntersectionObserver" in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: .1 }) : null;
$$(".rv").forEach(el => io ? io.observe(el) : el.classList.add("in"));
$$(".yr").forEach(e => e.textContent = new Date().getFullYear());

/* generic tabs */
$$(".tabsbar").forEach(bar => bar.addEventListener("click", e => {
  const b = e.target.closest("button[data-tab]"); if (!b) return;
  $$("button", bar).forEach(x => x.classList.toggle("on", x === b));
  const wrap = bar.closest(".tabwrap");
  $$(".tabpanel", wrap).forEach(p => p.classList.toggle("on", p.id === b.dataset.tab));
}));
/* stores filter */
$$(".filters").forEach(f => f.addEventListener("click", e => {
  const b = e.target.closest("button[data-f]"); if (!b) return;
  $$("button", f).forEach(x => x.classList.toggle("on", x === b));
  $$(".store[data-c]").forEach(s => s.style.display = (b.dataset.f === "all" || s.dataset.c === b.dataset.f) ? "" : "none");
}));
/* currency switch */
function syncMarket() { const c = getCur(); $$(".market button").forEach(b => b.classList.toggle("on", b.dataset.cur === c)); $$(".cur").forEach(e => e.textContent = c); }
$$(".market button").forEach(b => b.addEventListener("click", () => { localStorage.setItem("mgw_cur", b.dataset.cur); syncMarket(); document.dispatchEvent(new Event("curchange")); }));
syncMarket();

/* ===== buy widget ===== */
const app = $("#app");
if (app) {
  const st = { tab: app.dataset.start || "gold", unit: "cur", prices: {}, demo: false };
  const metal = () => (st.tab === "silver" ? "XAG" : "XAU");
  const amt = $("#amt"), side = $("#side"), rng = $("#rng"), hint = $("#hint"), go = $("#go"), minl = $("#minl"), maxl = $("#maxl");
  const chipsEl = $("#chips"), demoTag = $("#demo");

  async function loadPrices() {
    const c = getCur();
    for (const m of ["XAU", "XAG"]) {
      try {
        if (!CONFIG.API_BASE) throw 0;
        const r = await fetch(`${CONFIG.API_BASE}/price/${m}/${c}`); if (!r.ok) throw 0;
        const j = await r.json(); st.prices[m] = j.price_gram_24k ?? j.price_gram ?? j.price / 31.1035; st.demo = false;
      } catch (e) { st.prices[m] = CONFIG.DEMO[m][c]; st.demo = !CONFIG.API_BASE; }
    }
    $("#pg").textContent = fmt(st.prices.XAU); $("#ps").textContent = fmt(st.prices.XAG);
    demoTag.style.display = st.demo ? "" : "none";
    calc();
  }
  function setup() {
    $$(".tabs button", app).forEach(b => b.classList.toggle("on", b.dataset.t === st.tab));
    const gm = st.tab === "gm";
    $("#p-buy").style.display = gm ? "none" : ""; $("#p-gm").style.display = gm ? "" : "none";
    if (gm) { $("#gmamt").textContent = $(".gmchip.on")?.dataset.v || 100; return; }
    const R = CONFIG.RULES[metal()]; const p = st.prices[metal()] || CONFIG.DEMO[metal()][getCur()];
    const cur = st.unit === "cur";
    chipsEl.innerHTML = (cur ? R.chips : R.gchips).map((v, i) => `<button data-v="${v}" class="${i === 0 ? "on" : ""}">${cur ? "" : ""}${v}${cur ? "" : " g"}</button>`).join("");
    rng.min = cur ? R.min : +(R.min / p).toFixed(2); rng.max = cur ? R.max : +(R.max / p).toFixed(2); rng.step = cur ? 1 : 0.01;
    amt.value = (cur ? R.chips : R.gchips)[0]; minl.textContent = cur ? R.min : rng.min + " g"; maxl.textContent = cur ? R.max : rng.max + " g";
    $("#go").textContent = `Proceed to Buy ${R.name}`; calc("amt");
  }
  function calc(src) {
    if (st.tab === "gm") return;
    const R = CONFIG.RULES[metal()], p = st.prices[metal()]; if (!p) return;
    const cur = st.unit === "cur", v = parseFloat(amt.value) || 0;
    const value = cur ? v : v * p, grams = cur ? v / p : v;
    side.textContent = cur ? `${grams.toFixed(2)} gm` : `${getCur()} ${fmt(value)}`;
    rng.value = v; rng.style.setProperty("--v", ((v - rng.min) / (rng.max - rng.min) * 100 || 0) + "%");
    $$("#chips button").forEach(b => b.classList.toggle("on", +b.dataset.v === v));
    const bad = value > 0 && value < R.min;
    hint.textContent = bad ? `Minimum purchase is ${getCur()} ${R.min}.` : "Final price is confirmed at checkout in the app.";
    hint.className = "hint" + (bad ? " err" : ""); go.disabled = !(value >= R.min);
  }
  $$(".tabs button", app).forEach(b => b.addEventListener("click", () => { st.tab = b.dataset.t; setup(); }));
  $$("input[name=unit]", app).forEach(r => r.addEventListener("change", () => { st.unit = r.value; setup(); }));
  amt.addEventListener("input", () => calc("amt"));
  rng.addEventListener("input", () => { amt.value = st.unit === "cur" ? Math.round(rng.value) : (+rng.value).toFixed(2); calc("rng"); });
  chipsEl.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; amt.value = b.dataset.v; calc("chip"); });
  $$(".gmchip", app).forEach(c => c.addEventListener("click", () => { $$(".gmchip", app).forEach(x => x.classList.toggle("on", x === c)); $("#gmamt").textContent = c.dataset.v; }));
  $$("[data-go]", app).forEach(b => b.addEventListener("click", () => { location.href = CONFIG.APP_URL; }));
  document.addEventListener("curchange", () => { loadPrices().then(setup); });
  const d = $("#gmdate"); if (d) { const t = new Date(); t.setDate(t.getDate() + 1); d.value = t.toISOString().slice(0, 10); d.min = d.value; }
  loadPrices().then(setup); setInterval(loadPrices, CONFIG.REFRESH_MS);
}
