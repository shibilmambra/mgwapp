"""Run ONCE on a computer with internet:  python3 get_partner_images.py
Copies the Caratore / Regal / Hira logos and jewellery images used on the site into img/partners/
so mgwapp.com serves them itself (faster, and keeps working if a partner changes their website).
Ask each partner to confirm they are happy for the assets to be used."""
import os, re, urllib.request
txt = open("build.py").read()
urls = sorted(set(re.findall(r'https://(?:caratore\.ae|regalgoldanddiamonds\.com|hiragoldanddiamonds\.com)/[^"\')\s]+\.(?:png|jpg|svg)', txt)))
os.makedirs("img/partners", exist_ok=True)
for u in urls:
    name = u.split("//", 1)[1].replace("/", "_").split("?")[0]
    try:
        r = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        open("img/partners/" + name, "wb").write(urllib.request.urlopen(r, timeout=30).read()); print("ok  ", name)
    except Exception as e:
        print("FAIL", u, e)
