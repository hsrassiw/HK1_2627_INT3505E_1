from app import app

client = app.test_client()


def test_pricing_200():
    res = client.get("/api/v1/pricing")
    assert res.status_code == 200


def test_version_match():
    res = client.get("/api/v1/pricing")
    assert res.headers["X-Pricing-Version"] == "2026-08-31"


def test_free_zero():
    res = client.get("/api/v1/usage/c1?tier=free")
    assert res.get_json()["cost_usd"] == 0.0
