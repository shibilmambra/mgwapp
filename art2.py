import art
def phone(w=210, screen="home"):
    """App phone mockup (inline SVG, original UI), 210x430 box."""
    return f'''<svg viewBox="0 0 210 430" width="{w}" class="phone" role="img" aria-label="mgwapp app screen">
<rect x="2" y="2" width="206" height="426" rx="34" fill="#0a1450"/><rect x="8" y="8" width="194" height="414" rx="29" fill="#f3f5fd"/>
<rect x="78" y="14" width="54" height="14" rx="7" fill="#0a1450"/>
<g font-family="Poppins,Inter,sans-serif">
<image href="img/mgw-logo.png" x="18" y="32" width="74" height="23.4" preserveAspectRatio="xMinYMid meet"/>
<rect x="18" y="68" width="82" height="56" rx="14" fill="#fff"/><text x="28" y="86" font-size="7.5" fill="#6b7396">Gold balance</text><text x="28" y="106" font-size="15" font-weight="700" fill="#0a1450">192.278 g</text>
<rect x="110" y="68" width="82" height="56" rx="14" fill="#fff"/><text x="120" y="86" font-size="7.5" fill="#6b7396">Silver balance</text><text x="120" y="106" font-size="15" font-weight="700" fill="#0a1450">120.278 g</text>
<rect x="18" y="134" width="174" height="96" rx="18" fill="url(#navyg)"/>
<text x="32" y="156" font-size="8" fill="#c9d0ff">Wallet value</text><text x="32" y="182" font-size="21" font-weight="700" fill="#fff">35,560.76</text>
<rect x="32" y="196" width="46" height="20" rx="10" fill="#fff"/><text x="55" y="210" font-size="8.5" font-weight="700" fill="#0a1450" text-anchor="middle">Buy</text>
<rect x="84" y="196" width="46" height="20" rx="10" fill="#7b8ff0"/><text x="107" y="210" font-size="8.5" font-weight="700" fill="#fff" text-anchor="middle">Sell</text>
<rect x="136" y="196" width="46" height="20" rx="10" fill="#7b8ff0"/><text x="159" y="210" font-size="8.5" font-weight="700" fill="#fff" text-anchor="middle">Add funds</text>
<rect x="18" y="242" width="174" height="62" rx="16" fill="#dfe3fb"/><text x="30" y="260" font-size="8" fill="#6b7396">Live prices / g</text>
<circle cx="38" cy="282" r="9" fill="url(#gC)"/><text x="52" y="285" font-size="10.5" font-weight="700" fill="#0a1450" class="tick">438.08</text>
<circle cx="116" cy="282" r="9" fill="url(#sC)"/><text x="130" y="285" font-size="10.5" font-weight="700" fill="#0a1450">5.45</text>
<rect x="18" y="316" width="174" height="64" rx="16" fill="url(#lavg)"/><text x="30" y="340" font-size="12" font-weight="700" fill="#0a1450">Gold Bloom</text><text x="30" y="356" font-size="7.5" fill="#33407a">Save monthly, watch it bloom</text>
<rect x="30" y="364" width="52" height="12" rx="6" fill="#0a1450"/>
<g fill="#9aa3cf"><circle cx="40" cy="404" r="5"/><circle cx="84" cy="404" r="5"/><circle cx="126" cy="404" r="5"/><circle cx="170" cy="404" r="5"/></g><circle cx="40" cy="404" r="7" fill="#e6cdf8"/>
</g></svg>'''

SHARED = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="navyg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a4bd0"/><stop offset="1" stop-color="#0a1450"/></linearGradient>
<linearGradient id="lavg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d4d9fb"/><stop offset="1" stop-color="#e6cdf8"/></linearGradient>
</defs></svg>'''

def fcoin(r, cls="", silver=False):
    return f'<svg class="fc {cls}" viewBox="-{r+6} -{r+6} {2*r+12} {2*r+12}" width="{2*r+12}">{art.coin(0,0,r,silver,"M")}</svg>'

def hero1():
    """Slide 1: phone + floating coins + bars."""
    return f'''<div class="scene"><div class="orb"></div>
<div class="ph">{phone(230)}</div>
{fcoin(54,"c1")}{fcoin(34,"c2",True)}{fcoin(26,"c3")}{fcoin(40,"c4")}
<svg class="bars" viewBox="0 0 300 150">{art.bar(10,70,.8)}{art.bar(70,38,.8)}{art.bar(40,8,.8)}</svg>
<svg class="sp s1" viewBox="-16 -16 32 32" width="26"><use href="#spark" fill="#fff"/></svg><svg class="sp s2" viewBox="-16 -16 32 32" width="18"><use href="#spark" fill="#ffe08a"/></svg><svg class="sp s3" viewBox="-16 -16 32 32" width="22"><use href="#spark" fill="#fff"/></svg></div>'''

def hero2():
    """Slide 2: Gold Bloom plan – growing coin stack + calendar."""
    cal = "".join(f'<rect x="{12+(i%4)*38}" y="{44+(i//4)*34}" width="30" height="26" rx="8" fill="{"#e6cdf8" if i<7 else "#fff"}" fill-opacity="{1 if i<7 else .25}"/>' + (f'<path d="M{20+(i%4)*38} {58+(i//4)*34}l5 5 9-10" fill="none" stroke="#0a1450" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>' if i<7 else "") for i in range(12))
    return f'''<div class="scene"><div class="orb"></div>
<svg class="cal" viewBox="0 0 170 190" width="260"><rect width="170" height="190" rx="26" fill="#fff" fill-opacity=".14" stroke="#fff" stroke-opacity=".4"/><text x="85" y="30" text-anchor="middle" font-family="Poppins,sans-serif" font-weight="700" font-size="13" fill="#fff">12-month plan</text>{cal}</svg>
<svg class="stk" viewBox="0 0 240 260" width="300"><g class="grow">{art.stack(120,210,3,62)}</g><g class="grow g2" style="transform-origin:120px 210px">{art.stack(120,130,5,40)}</g></svg>
{fcoin(38,"c1")}{fcoin(30,"c3")}{fcoin(24,"c4",True)}
<svg class="sp s1" viewBox="-16 -16 32 32" width="26"><use href="#spark" fill="#fff"/></svg><svg class="sp s3" viewBox="-16 -16 32 32" width="22"><use href="#spark" fill="#ffe08a"/></svg></div>'''

def hero3():
    """Slide 3: redeem – gift box + jewellery."""
    return f'''<div class="scene"><div class="orb"></div>
<div class="gift">{art.necklace()}</div><div class="gift g2">{art.ring()}</div><div class="gift g3">{art.bangle()}</div>
{fcoin(44,"c1")}{fcoin(28,"c2",True)}{fcoin(24,"c4")}
<svg class="sp s1" viewBox="-16 -16 32 32" width="26"><use href="#spark" fill="#fff"/></svg><svg class="sp s2" viewBox="-16 -16 32 32" width="20"><use href="#spark" fill="#ffe08a"/></svg></div>'''

def howphone():
    return phone(250)
