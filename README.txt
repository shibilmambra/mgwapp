mgwapp.com – static website (HTML/CSS/JS)

Pages: index, about, buy-gold, buy-silver, gmiles, redeem, get-started, blogs (+4 articles), contact, stores,
terms-and-conditions, privacy-policy. Rebuild after edits with: python3 build.py

BEFORE GO-LIVE (dev team)
1. Images are temporarily hot-linked from mgwksa.com (QR, app screens, setup steps, product photos, store badges).
   Download them, put them in /img and update paths in build.py (function IMG). Create mgwapp's own QR code and badges.
2. Logo: a placeholder mark + "mgwapp" wordmark is used. Replace with the official logo (build.py header/FOOT, favicon.svg).
3. Prices: js/main.js CONFIG.API_BASE is empty so DEMO prices are shown, labelled "Demo prices".
   Set it to your price server (GET /price/XAU/AED). Checkout always confirms the final price.
4. CONFIG.APP_URL / get-started.html: connect to your web login or app store links. Social and store links are "#".
5. Trending collection tiles have no prices/names: connect to your catalogue.
6. Terms and Privacy are a DRAFT: have a UAE / Saudi lawyer review. Blog posts are general information only.
7. Jeddah street address is missing: add it in contact.html / stores.html / legal_part.py.

IMAGES: run `python3 get_images.py` once (needs internet) -> saves all 19 images into img/mgw/. Replace files that still show
"MGW"/mgwksa/mygoldwallet branding (QR code mgw-qrcode.webp, MGW_Screen.png, app screenshots, store badges) with mgwapp versions
using the same file names.
PRICES: set API_BASE in js/main.js to your price server (goldapi_python/app.py: Metals-API first, GoldAPI.io fallback).
