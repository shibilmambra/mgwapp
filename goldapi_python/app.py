"""Gold/silver price server with automatic failover (Flask).

Order: Metals-API first, GoldAPI.io second. If a provider is out of quota / rate limited /
key rejected, it is paused (cooldown) and the next one is used automatically. If both are
down, the last good price is served (marked stale) for up to STALE_MAX_SECONDS, then an
error is returned so the website can stop showing a live price.

Keys live ONLY in environment variables (.env) – never in the browser or in git.
Client call:  GET /price/<XAU|XAG>/<AED|SAR|USD...>   ->  JSON incl. price_gram_24k
"""
import os
import re
import time

import requests
from dotenv import load_dotenv
from flask import Flask, jsonify

load_dotenv()

OZ_GRAMS = 31.1034768
VALID_METALS = {"XAU", "XAG", "XPT", "XPD"}
CURRENCY_RE = re.compile(r"^[A-Z]{3}$")
TIMEOUT = 10
CACHE_SECONDS = int(os.getenv("CACHE_SECONDS", "60"))
STALE_MAX_SECONDS = int(os.getenv("STALE_MAX_SECONDS", "900"))      # serve last good price up to 15 min
QUOTA_COOLDOWN = int(os.getenv("QUOTA_COOLDOWN_SECONDS", "21600"))   # 6 h after quota/key error
RATE_COOLDOWN = int(os.getenv("RATE_COOLDOWN_SECONDS", "120"))       # 2 min after 429 / network error

app = Flask(__name__)
_cache = {}      # (metal, cur) -> {"t": ts, "payload": {...}}
_paused = {}     # provider name -> unix time until which it is skipped


class ProviderError(Exception):
    """kind: 'quota' (limit/key/plan -> long pause), 'rate' (short pause), 'bad' (this request only)."""
    def __init__(self, kind, msg):
        super().__init__(msg)
        self.kind = kind


# ---------------- providers ----------------
def metals_api(metal, cur):
    key = os.getenv("METALS_API_KEY", "").strip()
    if not key:
        raise ProviderError("quota", "METALS_API_KEY not set")
    symbols = f"{metal},{cur}" if cur != "USD" else metal
    try:
        r = requests.get("https://metals-api.com/api/latest",
                         params={"access_key": key, "base": "USD", "symbols": symbols}, timeout=TIMEOUT)
    except requests.RequestException as e:
        raise ProviderError("rate", f"network: {type(e).__name__}")
    if r.status_code == 429:
        raise ProviderError("rate", "HTTP 429")
    if r.status_code in (401, 403):
        raise ProviderError("quota", f"HTTP {r.status_code}")
    try:
        d = r.json()
    except ValueError:
        raise ProviderError("rate", "invalid JSON")
    if not d.get("success"):
        err = d.get("error") or {}
        code = err.get("code")
        # 101 bad key, 102 inactive, 103 bad function, 104 monthly limit, 105 plan restriction, 106 no results, 429 rate limit
        if code in (101, 102, 104, 105, 403):
            raise ProviderError("quota", f"code {code}")
        if code == 429:
            raise ProviderError("rate", "code 429")
        raise ProviderError("bad", f"code {code}")
    rates = d.get("rates") or {}
    # Metals-API returns "ounces per 1 USD" under XAU (and USDXAU = USD per ounce in newer responses)
    usd_oz = rates.get(f"USD{metal}")
    if not usd_oz:
        per_usd = rates.get(metal)
        if not per_usd:
            raise ProviderError("bad", "no metal rate")
        usd_oz = 1.0 / per_usd
    fx = 1.0 if cur == "USD" else rates.get(cur)
    if not fx:
        raise ProviderError("bad", "no currency rate")
    oz = usd_oz * fx
    return {"provider": "metals-api", "price_oz": oz, "price_gram_24k": oz / OZ_GRAMS,
            "timestamp": d.get("timestamp")}


def gold_api(metal, cur):
    key = os.getenv("GOLDAPI_KEY", "").strip()
    if not key:
        raise ProviderError("quota", "GOLDAPI_KEY not set")
    try:
        r = requests.get(f"https://www.goldapi.io/api/{metal}/{cur}",
                         headers={"x-access-token": key, "Content-Type": "application/json"}, timeout=TIMEOUT)
    except requests.RequestException as e:
        raise ProviderError("rate", f"network: {type(e).__name__}")
    if r.status_code == 429:
        raise ProviderError("rate", "HTTP 429")
    if r.status_code in (401, 403):
        raise ProviderError("quota", f"HTTP {r.status_code}")
    if r.status_code != 200:
        raise ProviderError("bad" if r.status_code in (400, 404) else "rate", f"HTTP {r.status_code}")
    try:
        d = r.json()
    except ValueError:
        raise ProviderError("rate", "invalid JSON")
    oz = d.get("price")
    if not oz:
        raise ProviderError("bad", "no price")
    gram = d.get("price_gram_24k") or oz / OZ_GRAMS
    return {"provider": "goldapi", "price_oz": oz, "price_gram_24k": gram, "timestamp": d.get("timestamp")}


PROVIDERS = [("metals-api", metals_api), ("goldapi", gold_api)]


def fetch_live(metal, cur):
    now, tried = time.time(), []
    last_bad = None
    for name, fn in PROVIDERS:
        if _paused.get(name, 0) > now:
            tried.append(f"{name}: paused")
            continue
        try:
            return fn(metal, cur)
        except ProviderError as e:
            tried.append(f"{name}: {e}")
            if e.kind == "quota":
                _paused[name] = now + QUOTA_COOLDOWN
            elif e.kind == "rate":
                _paused[name] = now + RATE_COOLDOWN
            else:
                last_bad = e
    return None, tried, last_bad


def error(status, code, message, **extra):
    return jsonify({"error": {"code": code, "message": message, **extra}}), status


@app.get("/health")
def health():
    now = time.time()
    return jsonify({"status": "ok", "providers": {n: ("paused" if _paused.get(n, 0) > now else "active") for n, _ in PROVIDERS}})


@app.get("/price/<metal>/<currency>")
def live_price(metal, currency):
    metal, cur = metal.upper(), currency.upper()
    if metal not in VALID_METALS:
        return error(400, "invalid_metal", f"Metal must be one of {sorted(VALID_METALS)}")
    if not CURRENCY_RE.match(cur):
        return error(400, "invalid_currency", "Currency must be a 3-letter code, e.g. AED")

    now = time.time()
    c = _cache.get((metal, cur))
    if c and now - c["t"] < CACHE_SECONDS:
        return jsonify({**c["payload"], "cached": True, "stale": False})

    res = fetch_live(metal, cur)
    if isinstance(res, dict):
        payload = {"metal": metal, "currency": cur, "price": round(res["price_oz"], 4),
                   "unit": "troy_oz", "price_gram_24k": round(res["price_gram_24k"], 4),
                   "provider": res["provider"], "timestamp": res.get("timestamp") or int(now)}
        _cache[(metal, cur)] = {"t": now, "payload": payload}
        return jsonify({**payload, "cached": False, "stale": False})

    _, tried, last_bad = res
    if c and now - c["t"] < STALE_MAX_SECONDS:        # both providers down: short grace with last good price
        return jsonify({**c["payload"], "cached": True, "stale": True})
    if last_bad and not any("paused" in t for t in tried):
        return error(400, "bad_request", "Provider could not price this metal/currency")
    return error(503, "feeds_unavailable", "Live price feeds are unavailable right now", detail=tried)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.getenv("PORT", "3000")))
