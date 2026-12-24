import art
M = "https://mgwksa.com/"
def IMG(path, alt="", cls=""):
    # local copy first (img/mgw/<same path>), falls back to the mgwksa.com original until images are self-hosted
    return (f'<img src="img/mgw/{path}" alt="{alt}" class="{cls}" loading="lazy" '
            f'onerror="if(!this.dataset.f){{this.dataset.f=1;this.src=\'{M}{path}\'}}else{{this.style.visibility=\'hidden\'}}">')
CI = lambda silver=False: f'<svg class="ci" viewBox="0 0 32 32"><circle cx="16" cy="16" r="15" fill="url(#{"sC" if silver else "gC"})"/><circle cx="16" cy="16" r="10" fill="none" stroke="{"#8c949b" if silver else "#a8661a"}" stroke-opacity=".55" stroke-width="1.5"/></svg>'
COINPRICE = lambda silver=False: f'<svg viewBox="0 0 34 42"><ellipse cx="17" cy="21" rx="12" ry="19" fill="url(#{"sC" if silver else "gC"})" stroke="{"#8c949b" if silver else "#a8661a"}" stroke-opacity=".5"/><ellipse cx="17" cy="21" rx="7" ry="13" fill="none" stroke="{"#8c949b" if silver else "#a8661a"}" stroke-opacity=".45"/></svg>'

def HEAD(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#f5f5f8">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png"><link rel="icon" href="favicon.ico" sizes="any"><link rel="apple-touch-icon" href="favicon-180.png"><link rel="manifest" href="site.webmanifest"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css"></head><body>{art.DEFS}'''

def header(active=""):
    def L(h,t,k): return f'<li><a class="link{" on" if active==k else ""}" href="{h}">{t}</a></li>'
    return f'''<header><div class="wrap nav"><a class="brand" href="index.html" aria-label="mgwapp home">{art.logo_mark()}<b>mgw<span>app</span></b></a>
<nav aria-label="Main"><ul>{L("buy-gold.html","Buy Gold","g")}{L("buy-silver.html","Buy Silver","s")}{L("gmiles.html","G-Miles","m")}{L("about.html","About","a")}{L("redeem.html","Redeem","r")}
<li><a class="btn btn-sm" href="get-started.html">Login / Sign Up</a></li></ul></nav>
<div class="tools"><div class="market" role="group" aria-label="Country"><button data-cur="AED">UAE<i> · AED</i></button><button data-cur="SAR">KSA<i> · SAR</i></button></div><button class="burger" aria-label="Menu" aria-expanded="false">☰</button></div></div></header>'''

FOOT = '''<footer><div class="wrap"><div class="fgrid">
<div><a class="brand" href="index.html">''' + art.logo_mark() + '''<b>mgw<span>app</span></b></a><p style="margin-top:14px;max-width:32ch">Gold purchases redefined. Buy, save and redeem gold and silver in the UAE and Saudi Arabia.</p>
<div class="social"><a href="#" aria-label="Facebook">f</a><a href="#" aria-label="LinkedIn">in</a><a href="#" aria-label="Instagram">ig</a></div></div>
<div><h4>Explore</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="buy-gold.html">Buy Gold</a></li><li><a href="redeem.html">Redeem</a></li><li><a href="gmiles.html">G-Miles</a></li></ul></div>
<div><h4>More</h4><ul><li><a href="terms-and-conditions.html">T&amp;C</a></li><li><a href="privacy-policy.html">Privacy policy</a></li><li><a href="blogs.html">Blogs</a></li><li><a href="contact.html">Contact Us</a></li><li><a href="stores.html">Our Stores</a></li></ul></div>
<div><h4>Contact</h4><ul><li><p>UAE: <a href="tel:+97142549088">+971 4 254 9088</a></p></li><li><p>KSA: <a href="tel:+966558821916">+966 55 882 1916</a></p></li><li><a href="mailto:support@mgwapp.com">support@mgwapp.com</a></li></ul></div></div>
<p class="risk">Precious-metal prices go up and down and the value of your holdings can fall as well as rise. Nothing on this website is investment advice. Prices shown are indicative until confirmed at checkout.</p>
<div class="legal"><span>© <span class="yr"></span> mgwapp. All rights reserved.</span><span>Dubai · Jeddah</span></div></div></footer>
<script src="js/main.js"></script></body></html>'''

def faq(items):
    return '<div class="faq">' + "".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in items) + '</div>'
FAQ_MAIN = [
 ("What is the minimum purchase?","You can buy gold from 100 AED in the UAE or 100 SAR in Saudi Arabia. Silver starts from 10."),
 ("Can I buy without adding funds first?","Yes. You can pay directly with your card or another payment method, without first adding money to your mgwapp Points."),
 ("How do I buy gold or silver?","Create an account in the app, add funds or choose a payment method, pick an amount or weight, and confirm. Your gold is added to your wallet."),
 ("Can I sell my gold for cash?","Not for cash. You can Vaultize your gold, which converts it into mgwapp Points that you can use to buy again, or you can redeem it as physical gold."),
 ("What is G-Miles and how does cancellation work?","G-Miles is a 12-month monthly saving plan. You start from 100 and go up in multiples of 100. You can cancel, but stopping before the full term may mean you lose some plan benefits."),
]
def widget(start="gold"):
    return f'''<div class="appcard rv" id="app" data-start="{start}"><span class="demo" id="demo" style="display:none">Demo prices</span>
<h3>Choose Your Wealth</h3>
<div class="tabs" role="tablist"><button class="on" data-t="gold">{CI()}Buy Gold</button><button data-t="silver">{CI(True)}Buy Silver</button><button data-t="gm">G-Miles</button></div>
<div class="live"><div class="pp">{COINPRICE()}<div><small>Gold /g</small><b><span class="cur">AED</span> <span id="pg">—</span></b></div></div><div class="pp">{COINPRICE(True)}<div><small>Silver /g</small><b><span class="cur">AED</span> <span id="ps">—</span></b></div></div></div>
<div id="p-buy"><div class="units"><label><input type="radio" name="unit" value="cur" checked> In <span class="cur">AED</span></label><label>In Grams <input type="radio" name="unit" value="g"></label></div>
<div class="amountbox"><div class="l"><span class="cur">AED</span><input id="amt" type="number" inputmode="decimal" step="any" min="0" aria-label="Amount"></div><div class="r" id="side">0.00 gm</div></div>
<div class="slider"><input type="range" id="rng" aria-label="Amount slider"></div><div class="minmax"><span id="minl"></span><span id="maxl"></span></div>
<div class="chips" id="chips"></div><div class="hint" id="hint"></div><button class="btn" id="go" data-go>Proceed to Buy Gold</button></div>
<div id="p-gm" style="display:none"><div class="gmbox"><div><label>Monthly amount (<span class="cur">AED</span>)</label><div class="chips" style="margin:6px 0 0"><button class="gmchip on" data-v="100">100</button><button class="gmchip" data-v="250">250</button><button class="gmchip" data-v="500">500</button><button class="gmchip" data-v="1000">1000</button></div></div>
<div><label>Frequency</label><select disabled><option>Monthly</option></select></div><div><label for="gmdate">Start date</label><input type="date" id="gmdate"></div><div><label>Period</label><select disabled><option>12 Months</option></select></div></div>
<div class="hint">You will pay <b><span class="cur">AED</span> <span id="gmamt">100</span></b> every month for 12 months. Gold is bought at the price on each date.</div><button class="btn" data-go>Proceed</button></div></div>'''

def steps(items):
    return '<div class="steps">' + "".join(f'<div class="step rv"><div class="no">{i}</div><h3>{t}</h3><p>{d}</p>{IMG(im,t) if im else ""}</div>' for i,(t,d,im) in enumerate(items,1)) + '</div>'
BUY = [("Create an account","Sign up in the mgwapp app and complete your ID verification.","media/cms-pages/setup/Create_an_Account_1_1.png"),("Add funds","Add money to your wallet with the payment method you prefer.","media/cms-pages/setup/Add_Fund_to_your_Wallet_1_1.png"),("Buy gold","Choose an amount, confirm, and your gold is added. You can also skip the wallet and pay directly.","media/cms-pages/setup/buy_gold_1_1.png")]
VAULT = [("Check your balance","See your gold and silver balance and its live value in the app.","media/cms-pages/setup/mobile-1_c67JJgQ.png"),("Choose a quantity","Enter the grams to Vaultize, or pick 25%, 50%, 75% or 100%.","media/cms-pages/setup/mobile-2_cXgFO7S.png"),("Confirm","Confirm, and the value is added to your mgwapp Points.","media/cms-pages/setup/mobile-3_4sWrSPZ.png")]
GM = [("Create a plan","Open G-Miles in the app and set your monthly amount (from 100, in multiples of 100) for 12 months.","media/cms-pages/setup/mobile-1_YdUAGOq.png"),("Fund the plan","Pay each monthly instalment with mgwapp Points or another payment method.","media/cms-pages/setup/mobile-2_3LBwnw8.png"),("Track your progress","Follow your plan in the app and receive your benefits after the final instalment.","media/cms-pages/setup/mobile-3_rDwku9L.png")]

def badges():
    return f'<div class="badges"><a href="#">{IMG("media/cms-pages/home/play_store.jpg","Get it on Google Play")}</a><a href="#">{IMG("media/cms-pages/home/app_store.jpg","Download on the App Store")}</a><a href="#">{IMG("media/cms-pages/home/app_gallery.jpg","Explore it on AppGallery")}</a></div>'
def appband(title="Your gold, in your pocket."):
    return f'''<section style="padding-top:0"><div class="wrap"><div class="appband rv"><div><span class="eyebrow" style="color:var(--navy)">Get the app</span><h2>{title}</h2><p class="lead" style="color:#2a3566">Download the mgwapp app and start building your wealth in minutes.</p>{badges()}</div>
<div class="phoneimg">{IMG("media/cms-pages/home/MGW_Screen.png","mgwapp app screen")}<div class="mock" style="margin-top:-6px"><i class="a"></i><i class="b"></i><i class="c"></i></div></div></div></div></section>'''

def page(title, desc, active, body):
    return HEAD(title+" | mgwapp", desc) + header(active) + "<main>" + body + "</main>" + FOOT

def phero(h, p): return f'<section class="phero"><div class="wrap"><h1>{h}</h1><p class="lead">{p}</p></div></section>'

# ---------- home ----------
home = page("mgwapp – Buy Gold & Silver Online, UAE & Saudi Arabia","Buy 24K gold and 99.9% silver from 100 AED / SAR at live prices. Redeem as physical gold and build gold monthly with G-Miles. mgwapp serves the UAE and Saudi Arabia.","","" + f'''
<section class="hero"><div class="wrap hero-grid"><div class="rv"><span class="eyebrow">mgwapp · UAE &amp; KSA</span><h1>Invest in <span class="gt">gold</span> with mgwapp</h1>
<p class="lead">Buy 24K gold and 99.9% silver from just 100 AED / SAR at live market prices, redeem it as physical gold, and build your gold every month with G-Miles.</p>
<ul class="ticks"><li>Live prices, refreshed every 30 seconds</li><li>Redeem as physical gold in the UAE and Saudi Arabia</li><li>Build gold monthly with a G-Miles plan from 100</li></ul>
<div class="qr">{IMG("media/cms-pages/home/mgw-qrcode.webp","QR code to download the app")}<div><b>Scan to download the mgwapp app</b><span>Available on Google Play, App Store and AppGallery</span></div></div></div>
{widget()}</div></section>

<section><div class="wrap"><div class="panel tabwrap rv"><div class="head center"><span class="eyebrow">How it works</span><h2>Gold purchases, <span class="gt">hassle free</span></h2></div>
<div class="center"><div class="tabsbar"><button class="on" data-tab="t-buy">Buy Gold</button><button data-tab="t-vault">Vaultize</button><button data-tab="t-gm">G-Miles</button></div></div>
<div class="tabpanel on" id="t-buy">{steps(BUY)}</div><div class="tabpanel" id="t-vault">{steps(VAULT)}</div><div class="tabpanel" id="t-gm">{steps(GM)}</div></div></div></section>

<section style="padding-top:0"><div class="wrap"><div class="head center rv"><span class="eyebrow">Jewellery</span><h2>Shop by category</h2><p class="lead">Redeem your gold into jewellery from our collections.</p></div>
<div class="cats"><a class="cat rv" href="#"><div class="art">{art.bangle()}</div><h3>Bangles</h3></a><a class="cat rv" href="#"><div class="art">{art.ring()}</div><h3>Rings</h3></a><a class="cat rv" href="#"><div class="art">{art.necklace()}</div><h3>Pendant</h3></a><a class="cat rv" href="#"><div class="art">{art.bracelet()}</div><h3>Bracelet</h3></a></div></div></section>

<section style="padding-top:0"><div class="wrap"><div class="head center rv"><span class="eyebrow">Coins &amp; bars</span><h2>Trending collections</h2></div>
<div class="prods">{"".join(f'<div class="prod rv"><div class="im">{IMG(p,"Gold product")}</div><div class="row"><b>{n}</b><button class="bell" aria-label="Notify me"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"/></svg></button></div></div>' for p,n in [("media/product_listing/Mobile-_Trending_Collections-163-200-01_LEqIkqn.png","Collection 1"),("media/product_listing/Mobile-_Trending_Collections-163-200-02.png","Collection 2"),("media/product_listing/Mobile-_Trending_Collections-163-200-03.png","Collection 3"),("media/product_listing/Mobile-_Trending_Collections-163-200-04.png","Collection 4")])}</div></div></section>

<section style="padding-top:0"><div class="wrap"><div class="plans rv"><div><span class="eyebrow" style="color:#9fb0ff">G-Miles</span><h2>Lucrative monthly plans</h2><p class="lead">Save a little every month and collect your gold at the end of the plan. Start from 100, set it up once, and save regularly.</p>
<div class="feat3"><div>Start from 100 AED / SAR</div><div>Set up once and save regularly</div><div>Get 24K gold coins or bars</div></div><a class="btn" style="margin-top:26px" href="gmiles.html">Explore G-Miles</a></div><div class="art">{art.jar()}</div></div></div></section>

{appband()}
<section style="padding-top:0"><div class="wrap"><div class="head center rv"><span class="eyebrow">FAQ</span><h2>Frequently asked questions</h2></div>{faq(FAQ_MAIN)}</div></section>''')

# ---------- buy pages ----------
def buypage(metal):
    G = metal=="gold"; n = "Gold" if G else "Silver"
    return page(f"Buy {n} Online", f"Buy {'24K gold' if G else '99.9% silver'} online from {'100' if G else '10'} AED / SAR at live prices with mgwapp.", "g" if G else "s",
     f'''<section class="hero"><div class="wrap hero-grid"><div class="rv"><span class="eyebrow">Buy {n}</span><h1>Buy <span class="gt">{n.lower()}</span> online, at live prices</h1>
<p class="lead">{'Buy 24K gold' if G else 'Buy 99.9% fine silver'} from just {'100' if G else '10'} AED / SAR. Prices update every 30 seconds and you can redeem as physical gold in the UAE and Saudi Arabia.</p>
<ul class="ticks"><li>Choose an amount or a weight in grams</li><li>Pay by card or with your wallet funds</li><li>Keep it in your wallet, Vaultize it, or redeem it</li></ul></div>{widget("gold" if G else "silver")}</div></section>
<section><div class="wrap"><div class="head center rv"><span class="eyebrow">How to buy</span><h2>Buy {n.lower()} <span class="gt">hassle free</span></h2></div>{steps(BUY)}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="head center rv"><span class="eyebrow">FAQ</span><h2>Good to know</h2></div>{faq(FAQ_MAIN[:3])}</div></section>{appband()}''')
buy_gold, buy_silver = buypage("gold"), buypage("silver")

gmiles = page("G-Miles – Monthly Gold Savings Plan","Build gold every month with G-Miles from 100 AED / SAR over 12 months with mgwapp.","m",f'''
<section class="hero"><div class="wrap hero-grid"><div class="rv"><span class="eyebrow">G-Miles</span><h1>Build your gold <span class="gt">every month</span></h1><p class="lead">A 12-month plan that buys gold for you each month. Start from 100 AED / SAR and go up in multiples of 100.</p>
<ul class="ticks"><li>Set it up once and save regularly</li><li>Choose your monthly amount and start date</li><li>Get 24K gold coins or bars when the plan ends</li></ul></div>{widget("gm")}</div></section>
<section><div class="wrap"><div class="head center rv"><span class="eyebrow">How it works</span><h2>Three steps to your <span class="gt">G-Miles plan</span></h2></div>{steps(GM)}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="head center rv"><span class="eyebrow">FAQ</span><h2>About G-Miles</h2></div>{faq([("What is G-Miles?","G-Miles is a systematic investment plan (SIP): you pay a fixed amount every month for 12 months, and the accumulated funds buy gold at the end of the plan."),("What is the minimum amount?","You can start from 100 AED / SAR per month, in multiples of 100."),("Can I cancel my plan?","Yes, but cancelling before the full term may mean you lose some benefits of the plan.")])}</div></section>{appband()}''')

about = page("About mgwapp","mgwapp makes buying, saving and redeeming gold simple, transparent and secure in the UAE and Saudi Arabia.","a",f'''
<section class="hero"><div class="wrap hero-grid"><div class="rv"><span class="eyebrow">About us</span><h1>Empowering your wealth with <span class="gt">digital gold</span></h1><p class="lead">mgwapp lets you buy, save and redeem 24K gold and 99.9% silver from your phone, with live prices and a clear record of every transaction.</p><a class="btn" href="get-started.html">Get Started Now</a>
<div class="stats"><div class="stat"><b>24K</b><span>Certified gold</span></div><div class="stat"><b>From 100</b><span>AED / SAR</span></div><div class="stat"><b>30 s</b><span>Live price updates</span></div></div></div>
<div class="phoneimg rv">{IMG("media/cms-pages/about/mobile.png","mgwapp app")}<div class="mock"><i class="a"></i><i class="b"></i><i class="c"></i></div></div></div></section>
<section><div class="wrap"><div class="head center rv"><span class="eyebrow">What we stand for</span><h2>Built on trust</h2></div><div class="cards3">
<div class="card rv"><div class="ic">{art.icon("lock")}</div><h3>Security</h3><p>Strong encryption and multi-factor login protect your account, backed by regular security reviews and monitoring.</p></div>
<div class="card rv"><div class="ic">{art.icon("coin")}</div><h3>Transparency</h3><p>Live prices, an instant view of your portfolio value, and a full history of every transaction.</p></div>
<div class="card rv"><div class="ic">{art.icon("bolt")}</div><h3>Accessibility</h3><p>Buy, Vaultize or track your gold any time, on any device, 24/7.</p></div></div></div></section>
<section style="padding-top:0"><div class="wrap split"><div class="rv"><span class="eyebrow">Our mission</span><h2>Gold made <span class="gt">accessible</span></h2><p class="lead">We want gold investment to be available to everyone through a secure, transparent and easy-to-use platform. By combining trust, technology and convenience, we help people build and preserve their wealth.</p></div>
<div class="rv" style="text-align:center"><svg viewBox="0 0 300 260" style="max-width:340px;margin-inline:auto">{art.stack(150,200,7,70)}</svg></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="head center rv"><span class="eyebrow">Your questions answered</span><h2>Buy Gold · Vaultize · G-Miles</h2></div>{faq(FAQ_MAIN)}</div></section>
{appband("Start building your financial legacy.")}''')

redeem = page("Redeem Your Gold","Redeem your gold as physical metal in the UAE and Saudi Arabia with mgwapp.","r",f'''
{phero("Redeem your gold","Turn the gold you own in mgwapp into physical gold, collected in the country where your account is registered.")}
<section style="padding-top:0"><div class="wrap"><div class="cards3">
<div class="card rv"><div class="ic">{art.icon("id")}</div><h3>1. Log in</h3><p>Sign in to your mgwapp account. Redemption is available to verified accounts.</p></div>
<div class="card rv"><div class="ic">{art.icon("coin")}</div><h3>2. Choose what to redeem</h3><p>Pick the available coin or bar size. Denominations, availability and any fees are shown before you confirm.</p></div>
<div class="card rv"><div class="ic">{art.icon("box")}</div><h3>3. Collect</h3><p>Receive confirmation of your collection or delivery details, and collect your gold with valid ID.</p></div></div>
<div class="center rv" style="margin-top:34px"><a class="btn" href="get-started.html">Log in to redeem</a></div></div></section>{appband()}''')

getstarted = page("Get Started","Download the mgwapp app or log in to start buying gold and silver.","",f'''
{phero("Get started with mgwapp","Download the app to create your account and start buying gold and silver.")}
<section style="padding-top:0"><div class="wrap"><div class="panel center rv"><div class="qr" style="margin:0 auto 24px">{IMG("media/cms-pages/home/mgw-qrcode.webp","QR code")}<div style="text-align:left"><b>Scan to download</b><span>Point your phone camera at the code</span></div></div>{badges().replace('class="badges"','class="badges" style="justify-content:center"')}<p class="hint" style="margin-top:22px">Developers: connect your web login here (see README).</p></div></div></section>''')

def post(slug,title,excerpt,paras):
    body = "".join(f"<p>{p}</p>" for p in paras)
    return slug, page(title,excerpt,"",f'''{phero(title,"December 2026 · mgwapp")}<section style="padding-top:0"><div class="wrap"><article class="article rv">{body}<p><em>This article is for general information only and is not investment advice. Gold prices can fall as well as rise.</em></p><p><a class="btn" href="blogs.html">Back to blogs</a></p></article></div></section>''')
POSTS=[
 post("blog-digital-gold","Why digital gold deserves a place in a long-term plan","A look at why many savers hold some gold alongside other assets.",["Gold has been used as a store of value for centuries, and many people keep a small share of their savings in it to balance other assets.","Digital gold makes this easier. Instead of travelling to a shop, you can buy small amounts from 100 AED or SAR, see the live price, and keep a record of every purchase in one place.","Prices still move up and down, so it helps to think in years rather than days, and to buy regularly in small amounts. A monthly G-Miles plan is one way to do that without trying to time the market."]),
 post("blog-back-to-school","Back to school: an easy way to start saving gold for your child","How small, regular gold purchases can build a future fund.",["Many parents want to set something aside for their children but do not know where to start.","Buying gold in small amounts, for example through a monthly plan, lets you build a balance over time without a large first payment.","Choose an amount you can keep up every month, check your balance in the app, and decide later whether to hold it, Vaultize it or redeem it as physical gold."]),
 post("blog-best-platform","How to choose a platform to buy gold online in the UAE and Saudi Arabia","What to check before you buy gold online.",["Before choosing a platform, check how prices are shown, whether the purity is stated, what the fees are, and how you can redeem or withdraw.","Look for clear terms, a visible company name and licence details, and support you can reach by phone or email.","mgwapp shows live prices per gram, states 24K gold and 99.9% silver, and lets you redeem physical gold in the country where your account is registered."]),
 post("blog-how-to-buy","How to buy digital gold in the UAE and Saudi Arabia: a step-by-step guide","From signing up to owning your first gram.",["First, download the mgwapp app and create an account. You will be asked to verify your identity.","Second, pick gold or silver, enter an amount in AED or SAR or a weight in grams, and check the live price.","Third, pay with your card or wallet funds and confirm. Your gold appears in your wallet straight away, and you can add more, Vaultize it, or redeem it later."]),
]
blogs = page("Blogs","Guides and articles about buying, saving and redeeming gold with mgwapp.","",f'''{phero("Blogs","Guides and ideas for building your wealth with gold.")}<section style="padding-top:0"><div class="wrap"><div class="blog">{"".join(f'<a class="post rv" href="{s}.html"><div class="pimg"><svg viewBox="0 0 140 140">{art.stack(70,100,4,34)}</svg></div><div class="pb"><time>December 2026</time><h3>{t}</h3><p>{e}</p></div></a>' for (s,_),(t,e) in zip(POSTS,[("Why digital gold deserves a place in a long-term plan","A look at why many savers hold some gold alongside other assets."),("Back to school: an easy way to start saving gold for your child","How small, regular gold purchases can build a future fund."),("How to choose a platform to buy gold online in the UAE and Saudi Arabia","What to check before you buy gold online."),("How to buy digital gold in the UAE and Saudi Arabia: a step-by-step guide","From signing up to owning your first gram.")]))}</div></div></section>''')

contact = page("Contact Us","Contact the mgwapp team in Dubai and Jeddah for help with buying gold, vault storage or G-Miles.","",f'''{phero("Contact us","Our team is here to help with gold purchases, Vault storage and G-Miles plans.")}
<section style="padding-top:0"><div class="wrap"><div class="contact">
<div class="card rv"><h3>United Arab Emirates</h3><p><b>Caratore Jewellery Trading L.L.C</b><br>Office OF-204, Heirs Abdul Rahman Bin Faris Building, Al Murar, Dubai</p><a href="tel:+97142549088">+971 4 254 9088</a><a href="mailto:support@mgwapp.com">support@mgwapp.com</a></div>
<div class="card rv"><h3>Kingdom of Saudi Arabia</h3><p><b>Caratore Company</b><br>Jeddah, Kingdom of Saudi Arabia</p><a href="tel:+966558821916">+966 55 882 1916</a><a href="https://wa.me/966558821916">WhatsApp us</a><a href="mailto:support@mgwapp.com">support@mgwapp.com</a></div></div></div></section>''')

stores = page("Our Stores","mgwapp offices and partner stores in the UAE and Saudi Arabia.","",f'''{phero("Our stores","Find our offices and partner stores.")}
<section style="padding-top:0"><div class="wrap"><div class="filters"><button class="on" data-f="all">All</button><button data-f="dubai">Dubai</button><button data-f="jeddah">Jeddah</button></div>
<div class="store rv" data-c="dubai"><h3>Dubai office</h3><p>Office OF-204, Heirs Abdul Rahman Bin Faris Building, Al Murar, Dubai, UAE<br><a href="tel:+97142549088" style="color:var(--accent)">+971 4 254 9088</a></p></div>
<div class="store rv" data-c="jeddah"><h3>Jeddah office</h3><p>Jeddah, Kingdom of Saudi Arabia<br><a href="tel:+966558821916" style="color:var(--accent)">+966 55 882 1916</a></p></div>
<p class="hint">Partner redemption stores will be listed here soon.</p></div></section>''')

exec(open("legal_part.py").read())
out = {"index.html":home,"buy-gold.html":buy_gold,"buy-silver.html":buy_silver,"gmiles.html":gmiles,"about.html":about,"redeem.html":redeem,"get-started.html":getstarted,"blogs.html":blogs,"contact.html":contact,"stores.html":stores,"terms-and-conditions.html":terms,"privacy-policy.html":privacy}
for s,c in POSTS: out[s+".html"]=c
for n,c in out.items(): open(n,"w").write(c)
import os
for old in ("terms.html","privacy.html"):
    if os.path.exists(old): os.remove(old)
print(len(out),"pages")
