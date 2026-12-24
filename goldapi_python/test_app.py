import time
import pytest, app as m

class R:
    def __init__(s, code=200, js=None): s.status_code, s._j = code, js
    def json(s):
        if s._j is None: raise ValueError
        return s._j

@pytest.fixture(autouse=True)
def env(monkeypatch):
    monkeypatch.setenv("METALS_API_KEY", "k1"); monkeypatch.setenv("GOLDAPI_KEY", "k2")
    m._cache.clear(); m._paused.clear()
    return m.app.test_client()

def ok_metals(): return R(200, {"success": True, "timestamp": 1, "rates": {"XAU": 0.000227, "AED": 3.6725}})
def ok_gold(): return R(200, {"price": 4000.0, "price_gram_24k": 128.6, "timestamp": 2})

def route(monkeypatch, metals, gold):
    def get(url, **k): return metals() if "metals-api" in url else gold()
    monkeypatch.setattr(m.requests, "get", get)

def test_primary_used(monkeypatch, env):
    route(monkeypatch, ok_metals, lambda: 1/0)
    j = env.get("/price/XAU/AED").get_json()
    assert j["provider"] == "metals-api" and abs(j["price"] - 16178.4) < 5

def test_quota_switches_to_goldapi(monkeypatch, env):
    route(monkeypatch, lambda: R(200, {"success": False, "error": {"code": 104}}), ok_gold)
    j = env.get("/price/XAU/AED").get_json()
    assert j["provider"] == "goldapi" and "metals-api" in m._paused

def test_goldapi_403_switches_back(monkeypatch, env):
    route(monkeypatch, ok_metals, lambda: R(403))
    m._paused["metals-api"] = 0
    assert env.get("/price/XAU/AED").get_json()["provider"] == "metals-api"

def test_both_down_503(monkeypatch, env):
    route(monkeypatch, lambda: R(200, {"success": False, "error": {"code": 104}}), lambda: R(403))
    r = env.get("/price/XAU/AED"); assert r.status_code == 503

def test_stale_when_both_down(monkeypatch, env):
    route(monkeypatch, ok_metals, ok_gold); env.get("/price/XAU/AED")
    m._cache[("XAU", "AED")]["t"] -= 100
    route(monkeypatch, lambda: R(429), lambda: R(429))
    j = env.get("/price/XAU/AED").get_json(); assert j["stale"] is True

def test_validation(env):
    assert env.get("/price/XXX/AED").status_code == 400
    assert env.get("/price/XAU/12").status_code == 400
