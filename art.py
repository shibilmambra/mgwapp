# Hand-built SVG illustrations (no external images needed)
DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="gF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6cf6a"/><stop offset=".55" stop-color="#e2a53a"/><stop offset="1" stop-color="#b9771d"/></linearGradient>
<linearGradient id="gT" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0b8"/><stop offset="1" stop-color="#f1c35b"/></linearGradient>
<linearGradient id="gS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c58a2a"/><stop offset="1" stop-color="#9d6416"/></linearGradient>
<linearGradient id="sF" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef1f3"/><stop offset=".6" stop-color="#c3cad0"/><stop offset="1" stop-color="#99a2aa"/></linearGradient>
<linearGradient id="sT" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe4e8"/></linearGradient>
<radialGradient id="gC" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff1b5"/><stop offset=".55" stop-color="#eab447"/><stop offset="1" stop-color="#b8761c"/></radialGradient>
<radialGradient id="sC" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#cfd6db"/><stop offset="1" stop-color="#97a0a8"/></radialGradient>
<linearGradient id="gR" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe9a0"/><stop offset=".5" stop-color="#e5a93d"/><stop offset="1" stop-color="#b8761c"/></linearGradient>
<path id="spark" d="M0-14C1-5 5-1 14 0 5 1 1 5 0 14-1 5-5 1-14 0-5-1-1-5 0-14Z"/>
</defs></svg>'''

def bar(x, y, s=1, silver=False, label="24K · 999.9"):
    f, t, sd = ("sF","sT","#8e979f") if silver else ("gF","gT","url(#gS)")
    return f'''<g transform="translate({x} {y}) scale({s})">
<ellipse cx="110" cy="78" rx="112" ry="9" fill="#5a3b0c" opacity=".16"/>
<polygon points="30,0 190,0 220,28 0,28" fill="url(#{t})"/>
<polygon points="0,28 220,28 214,72 6,72" fill="url(#{f})"/>
<polygon points="58,7 162,7 180,22 40,22" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1.5"/>
<polygon points="0,28 6,72 0,72" fill="none"/>
<path d="M0 28L6 72" stroke="#fff" stroke-opacity=".35" stroke-width="1.5"/>
<text x="110" y="56" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-size="14" font-weight="600" fill="#7a4a0c" fill-opacity=".8" letter-spacing="2">{label}</text></g>'''

def coin(cx, cy, r=34, silver=False, mark="M", rot=0):
    g = "sC" if silver else "gC"; ring = "#8c949b" if silver else "#a8661a"
    return f'''<g transform="translate({cx} {cy}) rotate({rot})"><ellipse cx="3" cy="{r+4}" rx="{r*.9}" ry="5" fill="#000" opacity=".12"/>
<circle r="{r}" fill="url(#{g})" stroke="{ring}" stroke-opacity=".55" stroke-width="1.5"/>
<circle r="{r*.72}" fill="none" stroke="{ring}" stroke-opacity=".6" stroke-width="1.4" stroke-dasharray="2 3"/>
<text y="{r*.2}" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="{r*.62}" fill="{ring}" fill-opacity=".85">{mark}</text></g>'''

def stack(cx, cy, n=5, r=34, silver=False):
    g = "sC" if silver else "gC"; ring = "#8c949b" if silver else "#a8661a"; out = ""
    for i in range(n):
        y = cy - i*9
        out += f'<rect x="{cx-r}" y="{y}" width="{2*r}" height="10" fill="url(#{"sF" if silver else "gS"})"/><ellipse cx="{cx}" cy="{y+10}" rx="{r}" ry="{r*.3}" fill="url(#{"sF" if silver else "gS"})"/>'
    y = cy-(n-1)*9
    out += f'<ellipse cx="{cx}" cy="{y}" rx="{r}" ry="{r*.3}" fill="url(#{g})" stroke="{ring}" stroke-opacity=".5"/><ellipse cx="{cx}" cy="{y}" rx="{r*.7}" ry="{r*.2}" fill="none" stroke="{ring}" stroke-opacity=".5" stroke-dasharray="2 3"/>'
    return f'<g><ellipse cx="{cx+4}" cy="{cy+14}" rx="{r*1.05}" ry="{r*.3}" fill="#000" opacity=".12"/>{out}</g>'

def spark(x, y, s=1, c="#fff"):
    return f'<use href="#spark" transform="translate({x} {y}) scale({s})" fill="{c}"/>'

def hero_art():
    return f'''<svg viewBox="0 0 520 640" role="img" aria-label="Illustration of gold bars and coins">
<defs><clipPath id="arch"><path d="M0 640V260C0 116 116 0 260 0s260 116 260 260v380z"/></clipPath></defs>
<g clip-path="url(#arch)"><rect width="520" height="640" fill="#f6dfb8"/>
<circle cx="260" cy="240" r="190" fill="#fbe9c6"/><circle cx="260" cy="240" r="130" fill="#fff3da"/>
<g stroke="#e9c98e" stroke-width="2" opacity=".7">{''.join(f'<line x1="260" y1="250" x2="{260+420*__import__("math").cos(a*3.14159/12):.0f}" y2="{250+420*__import__("math").sin(a*3.14159/12):.0f}"/>' for a in range(24))}</g>
<path d="M0 520C120 480 200 540 300 510S470 470 520 500V640H0z" fill="#e8cf9f"/>
{bar(24,262,.98)}{bar(272,262,.98)}{bar(148,196,.98)}
{stack(262,140,5,30)}{coin(70,170,28,False,"M",-12)}{coin(452,176,22,True,"S",14)}
{spark(76,96,1.2,"#fff")}{spark(448,84,.9,"#fff")}{spark(250,60,.7,"#e8643c")}{spark(486,330,.8,"#fff")}</g>
<path d="M0 640V260C0 116 116 0 260 0s260 116 260 260v380z" fill="none" stroke="#1b2a25" stroke-width="2.5"/></svg>'''

def badge():
    return '''<svg viewBox="0 0 160 160" class="badge" aria-hidden="true"><defs><path id="cp" d="M80 80m-58 0a58 58 0 1 1 116 0a58 58 0 1 1-116 0"/></defs>
<circle cx="80" cy="80" r="78" fill="#e8643c"/><g class="spin"><text font-family="Fraunces,Georgia,serif" font-size="13.5" letter-spacing="3.2" fill="#fff7ea" font-weight="600"><textPath href="#cp">24K GOLD • 99.9% SILVER • UAE • KSA • </textPath></text></g>
<g transform="translate(80 80)"><circle r="26" fill="#fff7ea"/><text y="7" text-anchor="middle" font-family="Fraunces,Georgia,serif" font-weight="700" font-size="22" fill="#e8643c">Au</text></g></svg>'''

def ring():
    return '''<svg viewBox="0 0 240 260"><ellipse cx="120" cy="190" rx="70" ry="52" fill="none" stroke="url(#gR)" stroke-width="16"/><ellipse cx="120" cy="190" rx="70" ry="52" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3" transform="translate(-3 -3)"/>
<polygon points="120,40 152,70 120,112 88,70" fill="#dff3fb" stroke="#7fb4c9" stroke-width="2.5"/><polygon points="88,70 152,70 120,112" fill="#bfe3f2" opacity=".7"/><polygon points="120,40 152,70 88,70" fill="#fff" opacity=".7"/>
<path d="M104 122l16-10 16 10" fill="none" stroke="url(#gR)" stroke-width="9" stroke-linecap="round"/>
<g fill="#fff"><use href="#spark" transform="translate(190 50) scale(.8)"/><use href="#spark" transform="translate(48 100) scale(.6)"/></g></svg>'''

def necklace():
    beads = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="url(#gC)"/>' for x,y in [(40,60),(52,92),(68,118),(88,138),(108,150),(132,150),(152,138),(172,118),(188,92),(200,60)])
    return f'''<svg viewBox="0 0 240 260"><path d="M30 28C34 120 80 160 120 160s86-40 90-132" fill="none" stroke="url(#gR)" stroke-width="4" stroke-linecap="round"/>{beads}
<path d="M120 160v26" stroke="url(#gR)" stroke-width="4"/><path d="M120 186c-26 0-34 28-34 40 0 22 34 30 34 30s34-8 34-30c0-12-8-40-34-40z" fill="url(#gC)" stroke="#a8661a" stroke-opacity=".5" stroke-width="2"/>
<circle cx="120" cy="216" r="13" fill="#ffd6cc" stroke="#e8643c" stroke-width="2"/><g fill="#fff"><use href="#spark" transform="translate(200 190) scale(.7)"/></g></svg>'''

def bangle():
    dashes = "".join(f'<circle cx="{120+82*__import__("math").cos(a*0.5236):.1f}" cy="{150+52*__import__("math").sin(a*0.5236):.1f}" r="3.2" fill="#fff" opacity=".7"/>' for a in range(12))
    return f'''<svg viewBox="0 0 240 260"><ellipse cx="120" cy="150" rx="88" ry="58" fill="none" stroke="url(#gR)" stroke-width="22"/>{dashes}
<ellipse cx="120" cy="150" rx="88" ry="58" fill="none" stroke="#a8661a" stroke-opacity=".4" stroke-width="1.5" transform="scale(1)"/>
<ellipse cx="124" cy="104" rx="70" ry="44" fill="none" stroke="url(#gR)" stroke-width="12" opacity=".9" transform="rotate(-8 124 104)"/>
<g fill="#fff"><use href="#spark" transform="translate(30 50) scale(.8)"/><use href="#spark" transform="translate(206 70) scale(.6)"/></g></svg>'''

def earrings():
    def drop(x):
        return f'<path d="M{x} 40v26" stroke="url(#gR)" stroke-width="4"/><circle cx="{x}" cy="34" r="8" fill="url(#gC)"/><path d="M{x} 70c-26 20-30 50-30 70a30 30 0 0 0 60 0c0-20-4-50-30-70z" fill="url(#gC)" stroke="#a8661a" stroke-opacity=".5" stroke-width="2"/><ellipse cx="{x-8}" cy="120" rx="6" ry="14" fill="#fff" opacity=".45"/><circle cx="{x}" cy="172" r="9" fill="#ffd6cc" stroke="#e8643c" stroke-width="2"/>'
    return f'<svg viewBox="0 0 240 260">{drop(72)}{drop(168)}</svg>'

def vault():
    import math
    spokes = "".join(f'<line x1="0" y1="0" x2="{70*math.cos(a*math.pi/3):.1f}" y2="{70*math.sin(a*math.pi/3):.1f}" stroke="#d9dfe2" stroke-width="10" stroke-linecap="round"/>' for a in range(6))
    bolts = "".join(f'<circle cx="{150*math.cos(a*math.pi/8):.1f}" cy="{150*math.sin(a*math.pi/8):.1f}" r="6" fill="#aab3b8"/>' for a in range(16))
    return f'''<svg viewBox="0 0 400 400" role="img" aria-label="Vault door illustration"><rect x="20" y="20" width="360" height="360" rx="40" fill="#0b4535"/>
<g transform="translate(200 200)"><circle r="170" fill="#16694f" stroke="#0a3a2c" stroke-width="6"/><circle r="150" fill="none" stroke="#2c8a6c" stroke-width="3"/>{bolts}
<circle r="110" fill="#e9eef0" stroke="#aab3b8" stroke-width="4"/><circle r="100" fill="#f7fafb"/><g class="spin2">{spokes}<circle r="22" fill="#e8643c"/><circle r="9" fill="#fff7ea"/></g>
<circle cx="0" cy="0" r="104" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2" stroke-dasharray="4 8"/></g>
<g transform="translate(300 300)"><rect x="-36" y="-14" width="72" height="34" rx="6" fill="url(#gF)"/><polygon points="-30,-14 30,-14 40,-26 -20,-26" fill="url(#gT)"/></g></svg>'''

def jar():
    coins = "".join(coin(x,y,r,False,"M",rot) for x,y,r,rot in [(95,250,22,-10),(150,262,22,8),(205,250,22,-6),(120,215,22,12),(180,210,22,-14),(150,170,22,6)])
    return f'''<svg viewBox="0 0 300 340"><ellipse cx="150" cy="320" rx="100" ry="10" fill="#000" opacity=".1"/>
<path d="M70 70h160v22c18 14 26 38 26 62v120c0 22-18 38-40 38H84c-22 0-40-16-40-38V154c0-24 8-48 26-62z" fill="#e9f3ef" fill-opacity=".75" stroke="#1b2a25" stroke-width="2.5"/>
{coins}<rect x="62" y="40" width="176" height="34" rx="10" fill="#e8643c" stroke="#1b2a25" stroke-width="2.5"/>
<path d="M78 120c-10 18-12 40-12 70" stroke="#fff" stroke-opacity=".8" stroke-width="6" stroke-linecap="round" fill="none"/>
<g fill="#e8643c"><use href="#spark" transform="translate(262 80) scale(.9)"/></g><use href="#spark" transform="translate(30 60) scale(.7)" fill="#1b2a25"/></svg>'''

def dubai():
    return '''<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g fill="#0f5b46"><path d="M196 0l5 60 8 25 6 65h-38l6-65 8-25 5-60z"/><rect x="20" y="96" width="34" height="54"/><rect x="60" y="70" width="28" height="80"/><rect x="96" y="104" width="40" height="46"/><rect x="250" y="84" width="30" height="66"/><rect x="286" y="108" width="40" height="42"/><rect x="332" y="78" width="34" height="72"/><path d="M146 150v-40a18 18 0 0 1 36 0v40z"/></g><g fill="#f6dfb8"><rect x="28" y="108" width="6" height="8"/><rect x="40" y="108" width="6" height="8"/><rect x="68" y="84" width="6" height="8"/><rect x="258" y="98" width="6" height="8"/><rect x="340" y="92" width="6" height="8"/></g></svg>'''

def jeddah():
    return '''<svg viewBox="0 0 400 150" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g fill="#0f5b46"><path d="M168 0l12 40 8 110h-40l8-110z"/><rect x="24" y="100" width="36" height="50"/><rect x="66" y="78" width="30" height="72"/><rect x="104" y="110" width="40" height="40"/><path d="M230 150V92a26 26 0 0 1 52 0v58z"/><rect x="258" y="40" width="8" height="60"/><path d="M262 28l5 12h-10z"/><rect x="300" y="88" width="34" height="62"/><rect x="340" y="108" width="40" height="42"/></g><g fill="#f6dfb8"><rect x="32" y="112" width="6" height="8"/><rect x="74" y="92" width="6" height="8"/><rect x="308" y="102" width="6" height="8"/><circle cx="256" cy="94" r="5"/></g></svg>'''

def icon(name):
    p = {"bolt":'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',"lock":'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',"box":'<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',"card":'<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>',"id":'<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.2"/><path d="M6 16c.6-2 4.4-2 5 0M14 10h4M14 14h3"/>',"coin":'<circle cx="12" cy="12" r="9"/><path d="M12 7v10M9.5 9.5C9.5 8 14.5 8 14.5 10s-5 2-5 4 5 2 5 .5"/>'}[name]
    return f'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

def bracelet():
    import math
    beads="".join(f'<circle cx="{120+84*math.cos(i*math.pi/10):.1f}" cy="{150+54*math.sin(i*math.pi/10):.1f}" r="7.5" fill="url(#gC)" stroke="#a8661a" stroke-opacity=".4"/>' for i in range(20))
    return f'''<svg viewBox="0 0 240 260"><ellipse cx="120" cy="150" rx="84" ry="54" fill="none" stroke="url(#gR)" stroke-width="3"/>{beads}<g transform="translate(120 206)"><circle r="13" fill="#d4d9fb" stroke="#06124b" stroke-width="2"/><path d="M-5 0l4 4 7-8" fill="none" stroke="#06124b" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g><g fill="#fff"><use href="#spark" transform="translate(34 60) scale(.8)"/><use href="#spark" transform="translate(206 84) scale(.6)"/></g></svg>'''

def logo_mark():
    return '''<svg viewBox="0 0 48 48" width="38" height="38" aria-hidden="true"><defs><linearGradient id="lm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#27d0e6"/><stop offset=".5" stop-color="#5b7cf5"/><stop offset="1" stop-color="#b17cf0"/></linearGradient></defs><g fill="none" stroke="url(#lm)" stroke-width="3" stroke-linecap="round"><path d="M38 14a18 18 0 1 0 2 14"/><path d="M33 17a12 12 0 1 0 1 10"/><path d="M28 21a6 6 0 1 0 0 6h-7"/></g></svg>'''
