import art, art2, os, glob

PLAN = "Gold Bloom"          # <- renamed SIP plan (was G-Miles). Change here to rename everywhere.
PLAN_FILE = "gold-bloom.html"
STATS = [("30,000+","Savers across the Middle East"),("24K","Certified 999.9 pure gold"),("99.99%","Pure silver")]
REVIEWS = []   # add {"name","city","text","stars"} items to show the customer-reviews section (left empty on purpose: no invented testimonials)

PARTNERS = [
 dict(key="caratore", name="Caratore", url="https://caratore.ae/", logo="https://caratore.ae/cdn/shop/files/logo-dark.svg",
      tag="Designed to be desired. Meant to be owned.", blurb="Redeem your gold into Caratore fine jewellery in the UAE.",
      pics=["https://caratore.ae/cdn/shop/files/Pendent453.2x566.5-03.png","https://caratore.ae/cdn/shop/files/Ring_453.2_x_566.5-01.png","https://caratore.ae/cdn/shop/files/Ring453.2x566.5-03.png"]),
 dict(key="regal", dark=True, name="Regal Gold & Diamonds", url="https://regalgoldanddiamonds.com/", logo="https://regalgoldanddiamonds.com/assets/images/regal_gold_top_logo.png",
      tag="Where gold feels made for you.", blurb="Turn your digital gold into Regal's premium gold jewellery, coins and bars in Saudi Arabia.",
      pics=["https://regalgoldanddiamonds.com/assets/images/MEHRAB_800x600.png","https://regalgoldanddiamonds.com/assets/images/DIA_800x600.png","https://regalgoldanddiamonds.com/assets/images/CIARA_800x600.png"]),
 dict(key="hira", name="Hira Gold & Diamonds", url="https://hiragoldanddiamonds.com/", logo="img/partners/hira-logo.png",
      tag="Where beauty meets legacy.", blurb="Redeem your gold for Hira necklaces, rings, pendants and bangles.",
      pics=["https://hiragoldanddiamonds.com/wp-content/uploads/2024/11/Rectangle-6.png","https://hiragoldanddiamonds.com/wp-content/uploads/2024/11/Rectangle-5.png","https://hiragoldanddiamonds.com/wp-content/uploads/2024/11/Rectangle-4-1.png"]),
]
STRIP = [("Link Lumiere","Caratore","https://caratore.ae/cdn/shop/files/Pendent453.2x566.5-03.png"),("Rose Link","Caratore","https://caratore.ae/cdn/shop/files/Ring_453.2_x_566.5-01.png"),
 ("Mehrab","Regal","https://regalgoldanddiamonds.com/assets/images/MEHRAB_800x600.png"),("Twin Frame","Caratore","https://caratore.ae/cdn/shop/files/Ring453.2x566.5-03.png"),
 ("Necklace","Hira","https://hiragoldanddiamonds.com/wp-content/uploads/2024/12/Rectangle-11.jpg"),("Serpentine","Caratore","https://caratore.ae/cdn/shop/files/Ring453.2x566.5-02.png"),
 ("Dia","Regal","https://regalgoldanddiamonds.com/assets/images/DIA_800x600.png"),("Pendant","Hira","https://hiragoldanddiamonds.com/wp-content/uploads/2024/11/Rectangle-5.png"),
 ("Lattice Pave","Caratore","https://caratore.ae/cdn/shop/files/Ring453.2x566.5-05.png"),("Ciara","Regal","https://regalgoldanddiamonds.com/assets/images/CIARA_800x600.png"),
 ("Rings","Hira","https://hiragoldanddiamonds.com/wp-content/uploads/2024/11/Rectangle-6.png"),("Rose Chainline","Caratore","https://caratore.ae/cdn/shop/files/Ring453.2x566.5-06.png")]

def PIMG(url, alt, cls="", fallback=None, hide=False):
    """Partner image: local copy in img/partners/ first (get_partner_images.py), then the partner's own site; text fallback if both fail."""
    if not url.startswith("http"):      # file supplied by the team, stored in the repo
        fb0 = f"this.replaceWith(Object.assign(document.createElement('span'),{{className:'nologo',textContent:'{(fallback or alt).replace(chr(39),chr(8217))}'}}))"
        return f'<img src="{url}" alt="{alt}" class="{cls}" loading="lazy" onerror="{fb0}">'
    fn = "img/partners/" + url.split("//",1)[1].replace("/","_").split("?")[0]
    fb = "this.style.visibility='hidden'" if hide else f"this.replaceWith(Object.assign(document.createElement('span'),{{className:'nologo',textContent:'{(fallback or alt).replace(chr(39),chr(8217))}'}}))"
    return f'<img src="{fn}" alt="{alt}" class="{cls}" loading="lazy" onerror="if(!this.dataset.f){{this.dataset.f=1;this.src=\'{url}\'}}else{{{fb}}}">'

def HEAD(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#1f3496">
<link rel="icon" href="favicon-32.png?v=3" sizes="32x32" type="image/png"><link rel="icon" href="favicon-192.png?v=3" sizes="192x192" type="image/png"><link rel="shortcut icon" href="favicon.ico?v=3"><link rel="apple-touch-icon" href="favicon-180.png?v=3"><link rel="manifest" href="site.webmanifest">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css?v=4"></head><body>{art.DEFS}{art2.SHARED}'''

def header(active=""):
    root = "" if active == "home" else "index.html"
    def L(h,t,k=""): return f'<li><a class="link{" on" if active==k else ""}" href="{h}">{t}</a></li>'
    return f'''<header><div class="wrap nav"><a class="brand" href="index.html" aria-label="mgwapp home"><img class="logo" src="img/mgw-logo.png" alt="mgw - Manage | Gold | Wealth" width="146" height="46"></a>
<nav aria-label="Main"><ul>{L(root+"#products","Gold &amp; Silver")}{L(PLAN_FILE,PLAN,"plan")}{L(root+"#how","How it works")}{L(root+"#faq","FAQ")}
<li class="hide-lg"><button class="btn btn-black btn-sm" data-app>Get The App</button></li></ul></nav>
<div class="tools"><span class="pill hide-sm">GOLD <b><span class="cur">AED</span> <span id="hg">—</span></b> <i>/g</i></span><span class="pill hide-sm">SILVER <b><span class="cur">AED</span> <span id="hs">—</span></b> <i>/g</i></span>
<div class="market" role="group" aria-label="Country"><button data-cur="AED">UAE<i> · AED</i></button><button data-cur="SAR">KSA<i> · SAR</i></button></div><button class="burger" aria-label="Menu" aria-expanded="false">☰</button></div></div></header>'''

MODAL = '''<div class="modal" id="appmodal" role="dialog" aria-modal="true" aria-labelledby="amt"><div class="mbox"><button class="mx" aria-label="Close" data-close>×</button>
<div id="am1"><h3 id="amt">Get the app</h3><p>Choose your country. We will take you to the right store for your phone.</p>
<button class="opt" data-country="uae"><span class="fl">AE</span><div><b>United Arab Emirates</b><span>MyGoldWallet app · Dubai</span></div></button>
<button class="opt" data-country="ksa"><span class="fl">SA</span><div><b>Saudi Arabia</b><span>MGW KSA app · Jeddah</span></div></button></div>
<div id="am2" style="display:none"><button class="back" data-back>← Change country</button><h3 id="am2t">Download the app</h3><p>Open this page on your phone and we redirect you automatically, or pick your store:</p>
<div class="stores"><a id="st-ios" href="#" rel="noopener">App Store<small>iPhone and iPad</small></a><a id="st-and" href="#" rel="noopener">Google Play<small>Android</small></a></div></div></div></div>'''

FOOT = f'''{MODAL}<footer><div class="wrap"><div class="fgrid">
<div><a class="brand" href="index.html"><img class="logo" src="img/mgw-logo-white.png" alt="mgw - Manage | Gold | Wealth" width="170" height="54"></a><p style="margin-top:14px;max-width:32ch">Real gold and silver, bought online. One wallet for everything.</p>
<div class="social"><a href="#" aria-label="Instagram">ig</a><a href="#" aria-label="Facebook">f</a><a href="#" aria-label="X">x</a><a href="#" aria-label="LinkedIn">in</a><a href="#" aria-label="TikTok">tt</a><a href="#" aria-label="YouTube">yt</a></div></div>
<div><h4>Explore</h4><ul><li><a href="index.html#products">Gold &amp; Silver</a></li><li><a href="{PLAN_FILE}">{PLAN}</a></li><li><a href="index.html#how">How it works</a></li><li><a href="index.html#faq">FAQ</a></li></ul></div>
<div><h4>Legal</h4><ul><li><a href="terms-and-conditions.html">Terms &amp; Conditions</a></li><li><a href="privacy-policy.html">Privacy Policy</a></li></ul></div>
<div><h4>Say hello</h4><ul><li><p>Dubai: <a href="tel:+97142549088">+971 4 254 9088</a></p></li><li><p>Saudi: <a href="tel:+966558821916">+966 55 882 1916</a></p></li><li><a href="mailto:support@mgwapp.com">support@mgwapp.com</a></li></ul></div></div>
<p class="risk">Precious-metal prices move up and down and the value of your holdings can fall as well as rise. Nothing on this website is investment advice. Prices shown are indicative until confirmed at checkout.</p>
<div class="legal"><span>© <span class="yr"></span> mgwapp. All rights reserved.</span><span><a href="terms-and-conditions.html">Terms &amp; Conditions</a> &nbsp;·&nbsp; <a href="privacy-policy.html">Privacy Policy</a> &nbsp;·&nbsp; Dubai - Jeddah</span></div></div></footer>
<script src="js/main.js?v=4"></script></body></html>'''

def faq(items):
    return '<div class="faq">' + "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in items) + '</div>'
FAQ_MAIN = [
 ("What is the minimum purchase?","You can buy gold from 100 AED in the UAE or 100 SAR in Saudi Arabia. Silver starts from 10."),
 ("Can I buy without adding funds first?","Yes. You can pay directly with your card or another payment method, without first adding money to your wallet."),
 ("How do I buy gold or silver?","Download the app, register, verify your identity (KYC), add your bank details, and choose an amount or weight to buy."),
 ("Can I sell my gold for cash?","Not for cash. You can Vaultize your gold into mgwapp Points that you can use to buy again, or redeem it as physical gold or jewellery from our partners."),
 (f"What is {PLAN} and can I stop it?",f"{PLAN} is our 12-month monthly gold plan. You start from 100 and go up in multiples of 100. You can stop it, but ending before the full term may mean you lose some plan benefits."),
 ("Where can I redeem my gold?","With our redeem partners: Caratore in the UAE, and Regal Gold & Diamonds and Hira Gold & Diamonds. Availability and any fees are shown in the app before you confirm."),
]

def widget(start="gold"):
    CI = lambda s=False: f'<svg class="ci" viewBox="0 0 32 32"><circle cx="16" cy="16" r="15" fill="url(#{"sC" if s else "gC"})"/><circle cx="16" cy="16" r="10" fill="none" stroke="{"#8c949b" if s else "#a8661a"}" stroke-opacity=".55" stroke-width="1.5"/></svg>'
    CP = lambda s=False: f'<svg viewBox="0 0 34 42"><ellipse cx="17" cy="21" rx="12" ry="19" fill="url(#{"sC" if s else "gC"})" stroke="{"#8c949b" if s else "#a8661a"}" stroke-opacity=".5"/><ellipse cx="17" cy="21" rx="7" ry="13" fill="none" stroke="{"#8c949b" if s else "#a8661a"}" stroke-opacity=".45"/></svg>'
    return f'''<div class="appcard rv" id="app" data-start="{start}"><span class="demo" id="demo" style="display:none">Demo prices</span>
<h3>Choose Your Wealth</h3>
<div class="tabs" role="tablist"><button class="on" data-t="gold">{CI()}Buy Gold</button><button data-t="silver">{CI(True)}Buy Silver</button><button data-t="gm">{PLAN}</button></div>
<div class="live"><div class="pp">{CP()}<div><small>Gold /g</small><b><span class="cur">AED</span> <span id="pg">—</span></b></div></div><div class="pp">{CP(True)}<div><small>Silver /g</small><b><span class="cur">AED</span> <span id="ps">—</span></b></div></div></div>
<div id="p-buy"><div class="units"><label><input type="radio" name="unit" value="cur" checked> In <span class="cur">AED</span></label><label>In Grams <input type="radio" name="unit" value="g"></label></div>
<div class="amountbox"><div class="l"><span class="cur">AED</span><input id="amt" type="number" inputmode="decimal" step="any" min="0" aria-label="Amount"></div><div class="r" id="side">0.00 gm</div></div>
<div class="slider"><input type="range" id="rng" aria-label="Amount slider"></div><div class="minmax"><span id="minl"></span><span id="maxl"></span></div>
<div class="chips" id="chips"></div><div class="hint" id="hint"></div><button class="btn" id="go" data-app>Proceed to Buy Gold</button></div>
<div id="p-gm" style="display:none"><div class="gmbox"><div><label>Monthly amount (<span class="cur">AED</span>)</label><div class="chips" style="margin:6px 0 0"><button class="gmchip on" data-v="100">100</button><button class="gmchip" data-v="250">250</button><button class="gmchip" data-v="500">500</button><button class="gmchip" data-v="1000">1000</button></div></div>
<div><label>Frequency</label><select disabled><option>Monthly</option></select></div><div><label for="gmdate">Start date</label><input type="date" id="gmdate"></div><div><label>Period</label><select disabled><option>12 Months</option></select></div></div>
<div class="hint">You will pay <b><span class="cur">AED</span> <span id="gmamt">100</span></b> every month for 12 months. Gold is bought at the price on each date.</div><button class="btn" data-app>Start {PLAN} in the app</button></div></div>'''

def page(title, desc, active, body):
    return HEAD(title+" | mgwapp", desc) + header(active) + "<main>" + body + "</main>" + FOOT

ICON = {
 "user":'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/>',
 "shield":'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
 "bank":'<path d="M3 21h18M4 10h16M12 3 3 10M6 10v8M10 10v8M14 10v8M18 10v8"/>',
 "bars":'<path d="M3 17h8l2-4H5zM13 17h8l-2-4h-6zM8 13h8l-2-4h-4z"/>',
 "chart":'<path d="M3 3v18h18"/><path d="M7 15l4-5 3 3 5-7"/>',
 "gift":'<rect x="3" y="8" width="18" height="4"/><path d="M12 8v13M5 12v9h14v-9M7.5 8a2.5 2.5 0 1 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 1 1 0 5"/>'}
def ico(n): return f'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>'
def stp(n,t,d,i): return f'<div class="stp rv"><span class="ico">{ico(i)}</span><div><h4>{t}<b>{n}</b></h4><p>{d}</p></div></div>'

def mosaics():
    gb = lambda: f'<svg viewBox="0 0 300 150">{art.bar(10,70,1.2)}{art.bar(70,36,1.2)}</svg>'
    return f'''
<div class="mosaic on" id="m-gs">
 <div class="mc big"><div class="art"><svg viewBox="0 0 260 300"><g>{art2.phone(150).replace('<svg viewBox="0 0 210 430" width="150" class="phone"','<svg x="55" y="20" viewBox="0 0 210 430" width="150" class="phone"')}</g></svg></div><h3 style="font-size:1.4rem">Gold &amp; silver,<br>live in your pocket</h3><span class="tag">BOOK NOW</span></div>
 <div class="mc gold"><div class="art"><svg viewBox="0 0 200 200">{art.coin(100,70,48)}{art.coin(60,120,30,True)}</svg></div><h3 style="margin-top:130px">Buy from 100 AED / SAR</h3></div>
 <div class="mc violet"><div class="art"><svg viewBox="30 20 140 150">{art.stack(100,130,5,50,True)}</svg></div><h3 style="margin-top:130px">Silver from 10</h3></div>
 <div class="mc wide row"><div class="art"><svg viewBox="0 0 300 150">{art.bar(10,70,1.2)}{art.bar(70,36,1.2)}</svg></div><div><h3>Real gold &amp; silver, bought online.</h3><p>One wallet for everything.</p></div></div>
</div>
<div class="mosaic" id="m-plan">
 <div class="mc big"><div class="art"><svg viewBox="0 0 240 260">{art.stack(120,210,3,62)}{art.stack(120,130,5,40)}</svg></div><h3 style="font-size:1.4rem">{PLAN}:<br>save monthly, watch it grow</h3><a class="tag" href="{PLAN_FILE}">EXPLORE</a></div>
 <div class="mc gold"><div class="art"><svg viewBox="0 0 200 200">{art.coin(100,90,52)}</svg></div><h3 style="margin-top:130px">From 100 a month</h3></div>
 <div class="mc violet"><div class="art"><svg viewBox="0 0 200 200"><rect x="30" y="40" width="140" height="120" rx="18" fill="#fff"/><path d="M30 78h140" stroke="#7b8ff0" stroke-width="4"/><path d="M62 112l14 14 30-30" fill="none" stroke="#0f1a55" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg></div><h3 style="margin-top:130px">12 simple months</h3></div>
 <div class="mc wide row"><div class="art"><svg viewBox="0 0 300 150">{art.bar(10,70,1.2)}{art.bar(70,36,1.2)}</svg></div><div><h3>Collect gold at the end of your plan.</h3><p>Set it once, save regularly.</p></div></div>
</div>
<div class="mosaic" id="m-gift">
 <div class="mc big"><div class="art"><div style="height:100%;display:grid;place-items:center;width:100%">{art.necklace().replace("<svg","<svg style='height:80%;width:auto'",1)}</div></div><h3 style="font-size:1.4rem">Gift gold to<br>the people you love</h3><span class="tag">GIFT</span></div>
 <div class="mc gold"><div class="art"><svg viewBox="0 0 200 200">{art.coin(100,90,50)}</svg></div><h3 style="margin-top:130px">A gift that lasts</h3></div>
 <div class="mc violet"><div class="art"><svg viewBox="0 0 240 240">{art.ring().replace("<svg","<svg x='60' y='40' width='120' height='160'",1)}</svg></div><h3 style="margin-top:130px">Redeem as jewellery</h3></div>
 <div class="mc wide row"><div class="art"><svg viewBox="0 0 300 150">{art.bar(10,70,1.2)}</svg></div><div><h3>Birthdays, weddings, Eid and more.</h3><p>Celebrate with real gold.</p></div></div>
</div>'''

def pslides():
    out = ""
    for i,p in enumerate(PARTNERS):
        fbs = [art.necklace, art.ring, art.bangle]
        pics = "".join(f'<div class="pic"><div class="fb">{fbs[k]()}</div>{PIMG(u, p["name"]+" jewellery", hide=True)}</div>' for k,u in enumerate(p["pics"]))
        out += f'''<div class="pslide{" on" if i==0 else ""}"><div><span class="plogo{" dark" if p.get("dark") else ""}">{PIMG(p["logo"], p["name"], fallback=p["name"])}</span><h2>{p["tag"]}</h2><p>{p["blurb"]}</p><a class="btn" href="{p["url"]}" target="_blank" rel="noopener">Explore {p["name"].split(" &")[0]}</a></div><div class="pics">{pics}</div></div>'''
    return out

FB = [art.necklace, art.ring, art.bangle, art.bracelet]
def strip():
    items = "".join(f'<div class="mitem"><div class="im"><div class="fb">{FB[k%4]()}</div>{PIMG(u, n+" by "+b, hide=True)}</div><small>{n} · {b}</small></div>' for k,(n,b,u) in enumerate(STRIP))
    return f'<div class="marq"><div class="mtrack">{items}{items}</div></div>'

reviews_html = ""
if REVIEWS:
    cards = "".join(f'<div class="rcard"><p>{r["text"]}</p><div class="st">{"★"*r.get("stars",5)}</div><b>{r["name"]}</b><br><small>{r["city"]}</small></div>' for r in REVIEWS)
    reviews_html = f'<section class="reviews"><div class="wrap"><div class="sec-title rv"><h2>Read reviews, ride with confidence.</h2></div><div class="rcards">{cards}</div></div></section>'

stats = "".join(f'<div><b data-count>{a}</b><span>{b}</span></div>' for a,b in STATS)

home = page("mgwapp – Real Gold & Silver, Bought Online | UAE & Saudi Arabia","Buy real gold and silver online in the UAE and Saudi Arabia. One wallet for everything: buy, save monthly with Gold Bloom, and redeem as jewellery with our partners.","home",f'''
<section class="hero2 bnhero" aria-roledescription="carousel"><div class="slides">
<div class="slide bn on"><picture><source media="(max-width:1040px)" srcset="img/hero/slide-1-m.webp"><img class="bnimg" src="img/hero/slide-1.webp" alt="Woman checking her gold wallet on her phone" width="2400" height="1350"></picture><div class="txt"><h1>Real gold &amp; silver,<br><em>bought online.</em></h1><p>One wallet for everything. Buy 24K gold and 99.99% silver from 100 AED / SAR at live prices.</p><div class="cta"><button class="btn btn-gold" data-app>Get The App</button><a class="btn btn-line" href="#products">Explore</a></div></div></div>
<div class="slide bn"><picture><source media="(max-width:1040px)" srcset="img/hero/slide-2-m.webp"><img class="bnimg" src="img/hero/slide-2.webp" alt="Shopper carrying Caratore bags" width="2400" height="1350" loading="lazy"></picture><div class="txt"><h1>Turn digital gold into<br><em>real jewellery.</em></h1><p>Redeem with our trusted partners: Caratore, Regal Gold &amp; Diamonds and Hira Gold &amp; Diamonds.</p><div class="cta"><a class="btn btn-gold" href="#partners">See partners</a><button class="btn btn-line" data-app>Get The App</button></div></div></div>
<div class="slide bn"><picture><source media="(max-width:1040px)" srcset="img/hero/slide-3-m.webp"><img class="bnimg" src="img/hero/slide-3.webp" alt="Woman using the app in Dubai" width="2400" height="1350" loading="lazy"></picture><div class="txt"><h1>{PLAN}:<br><em>watch your gold grow.</em></h1><p>Save a fixed amount every month for 12 months and let your gold bloom. Start from just 100.</p><div class="cta"><a class="btn btn-gold" href="{PLAN_FILE}">Start {PLAN}</a><button class="btn btn-line" data-app>Get The App</button></div></div></div>
</div><div class="dots"><button class="on" aria-label="Slide 1"></button><button aria-label="Slide 2"></button><button aria-label="Slide 3"></button></div></section>
<div class="stats2 rv">{stats}</div>

<section id="products"><div class="wrap"><div class="sec-title rv"><h2>Adding life to life</h2><p>Products and services that meet your needs today</p></div>
<div class="ptabs"><button class="on" data-m="m-gs">Gold &amp; Silver</button><button data-m="m-plan">{PLAN}</button><button data-m="m-gift">GIFT</button></div>{mosaics()}</div></section>

<section style="padding-top:0"><div class="wrap"><div class="split"><div class="rv"><span class="eyebrow">Calculator</span><h2>See what your <span class="gt">money buys</span></h2><p class="lead">Move the slider, check the weight, then finish your purchase in the app. Prices follow the live market and the final price is confirmed at checkout.</p></div>{widget()}</div></div></section>

<section class="pslider" id="partners" aria-roledescription="carousel" style="padding:0">{pslides()}<button class="parr l" aria-label="Previous">‹</button><button class="parr r" aria-label="Next">›</button><div class="pdots"><button class="on"></button><button></button><button></button></div></section>

<section><div class="wrap"><div class="titleline rv"><h2>Adding life to life</h2></div></div>{strip()}</section>

<section class="how" id="how" style="padding-top:20px"><div class="wrap"><div class="howbar rv"><h2>How mgwapp Works?</h2><p>Your Gold Journey, Simplified</p></div>
<div class="circle"><div class="col l">{stp(1,"REGISTER","Create your mgwapp account in a few simple steps.","user")}{stp(2,"VERIFY (KYC)","Verify your identity securely to unlock your gold journey.","shield")}{stp(3,"ADD BANK DETAILS","Connect your bank account for seamless transactions.","bank")}</div>
<div class="mid rv">{art2.howphone()}</div>
<div class="col r">{stp(4,"BUY GOLD / SILVER","Choose your preferred way to buy gold or silver instantly.","bars")}{stp(5,"MANAGE YOUR GOLD","Track your holdings, live prices and transactions in real time.","chart")}{stp(6,"REDEEM","Convert your digital gold into physical gold or silver products.","gift")}</div></div></div></section>

<section style="padding-top:20px"><div class="wrap"><div class="trust rv"><span class="lbl">Trusted Partners</span><div class="tlogos">{"".join(f'<a class="{"dark" if p.get("dark") else ""}" href="{p["url"]}" target="_blank" rel="noopener" aria-label="{p["name"]}">{PIMG(p["logo"], p["name"], fallback=p["name"])}</a>' for p in PARTNERS)}</div></div></div></section>
{reviews_html}
<section id="faq"><div class="wrap"><div class="sec-title rv"><h2>Frequently asked questions</h2></div>{faq(FAQ_MAIN)}</div></section>''')

# ------- Gold Bloom page -------
STEPS = [("Create a plan",f"Open {PLAN} in the app and set your monthly amount (from 100, in multiples of 100) for 12 months."),("Fund each month","Pay each monthly instalment with your wallet or another payment method."),("Watch it bloom","Follow your plan in the app and receive your benefits after the final instalment.")]
bloom = page(f"{PLAN} – Monthly Gold Savings Plan",f"{PLAN}: save from 100 AED / SAR a month for 12 months and build your gold with mgwapp.","plan",f'''
<section class="hero2" style="padding:0"><div class="slides" style="min-height:560px"><div class="slide on"><div class="txt"><h1>{PLAN}:<br><em>save monthly, watch it grow.</em></h1><p>A 12-month plan that buys gold for you every month. Start from 100 AED / SAR and go up in multiples of 100.</p><div class="cta"><button class="btn btn-gold" data-app>Start in the app</button></div></div>{art2.hero2()}</div></div></section>
<section><div class="wrap split"><div class="rv"><span class="eyebrow">Plan it</span><h2>Plant monthly,<br><span class="gt">collect gold</span></h2><p class="lead">Pick an amount, a start date and let {PLAN} do the rest.</p></div>{widget("gm")}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-title rv"><h2>Three steps to your {PLAN}</h2></div><div class="steps">{"".join(f'<div class="step rv"><div class="no">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(STEPS,1))}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-title rv"><h2>About {PLAN}</h2></div>{faq([(f"What is {PLAN}?",f"{PLAN} is a 12-month monthly plan: you pay a fixed amount each month and gold is bought for you at the price on each date."),("What is the minimum amount?","From 100 AED / SAR per month, in multiples of 100."),("Can I cancel?","Yes, but cancelling before the full term may mean you lose some benefits of the plan.")])}</div></section>''')

exec(open("legal_part.py").read())
OLD = glob.glob("*.html")
out = {"index.html":home, PLAN_FILE:bloom, "terms-and-conditions.html":terms, "privacy-policy.html":privacy}
for n,c in out.items(): open(n,"w").write(c)
for f in OLD:
    if f not in out: os.remove(f); print("removed old page", f)
print(len(out),"pages")
