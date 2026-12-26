mgwapp.com – static website (HTML/CSS/JS), team design
Pages: index (one-pager), gold-bloom (monthly plan, formerly G-Miles), terms-and-conditions, privacy-policy.
Rebuild after edits:  python3 build.py   (settings at the top of build.py: PLAN name, STATS, REVIEWS, PARTNERS)

GET THE APP: every "Get The App" / "Start in the app" button opens a country picker (UAE or KSA).
 iPhone/iPad -> App Store, Android -> Google Play, desktop -> both store buttons. Links are in CONFIG.APPS in js/main.js.
 UAE = MyGoldWallet, KSA = MGW KSA.

BEFORE GO-LIVE
1. Prices: set API_BASE in js/main.js to the price server (shows "Demo prices" until then).
2. Partner images: Regal logo is already included in img/partners. Run get_partner_images.py once to save the rest (Caratore, Hira, jewellery photos).
   once to save them into img/partners/ and upload that folder. Get each partner's OK to use their assets.
3. STATS (21M+, 50,000+, 24K, "100% insured and Shariah compliant") come from the team's design: confirm every figure,
   and have a Shariah certificate/insurance document before publishing the last one.
4. REVIEWS is empty on purpose (no invented testimonials). Add real ones to REVIEWS in build.py to show the section.
5. "GIFT" tab wording is generic: confirm gifting really exists in the app. Social links are "#".
6. Terms and Privacy are a draft: have a UAE / Saudi lawyer review. Jeddah street address still missing.
7. Delete old pages from the repo (about, blogs, buy-gold, buy-silver, contact, redeem, stores, gmiles, get-started).
