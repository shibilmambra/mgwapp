"""Run ONCE on a computer with internet access:  python3 get_images.py
Downloads every image the site uses from the original MGW site into img/mgw/ (same folder layout),
so mgwapp.com serves them itself. Then upload the whole folder.
After that, replace the files that still show old branding (logo, app screenshots, QR code, store badges)
with mgwapp versions using the SAME file names - no code change needed."""
import os, re, urllib.request
BASE = "https://mgwksa.com/"
paths = sorted(set(re.findall(r'(media/[\w\-/\.]+\.(?:png|jpg|webp|svg))', open("build.py").read())))
for p in paths:
    out = os.path.join("img", "mgw", p); os.makedirs(os.path.dirname(out), exist_ok=True)
    try:
        req = urllib.request.Request(BASE + p, headers={"User-Agent": "Mozilla/5.0"})
        open(out, "wb").write(urllib.request.urlopen(req, timeout=30).read()); print("ok  ", p)
    except Exception as e:
        print("FAIL", p, e)
