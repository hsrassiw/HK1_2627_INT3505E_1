import os

os.environ["DB_URL"] = "sqlite://"

from app import app, limiter

client = app.test_client()

FREE_KEY = {"X-API-Key": "key_free_demo"}
PRO_KEY = {"X-API-Key": "key_pro_demo"}
ADMIN_KEY = {"X-API-Key": "key_admin_demo"}


def test_missing_api_key_returns_401():
    res = client.get("/api/v1/provinces")
    assert res.status_code == 401
    assert res.get_json()["error"] == "invalid_api_key"


def test_wrong_api_key_returns_401():
    res = client.get("/api/v1/provinces", headers={"X-API-Key": "sai_key"})
    assert res.status_code == 401


def test_list_provinces_returns_34():
    res = client.get("/api/v1/provinces", headers=PRO_KEY)
    assert res.status_code == 200
    assert res.get_json()["count"] == 34


def test_create_conversion_returns_201():
    res = client.post("/api/v1/conversions", json={"old_province": "Bình Dương"}, headers=PRO_KEY)
    assert res.status_code == 201
    assert res.get_json()["new_province"] == "Hồ Chí Minh"


def test_create_conversion_accepts_name_without_accents():
    res = client.post("/api/v1/conversions", json={"old_province": "binh duong"}, headers=PRO_KEY)
    assert res.status_code == 201
    assert res.get_json()["old_province"] == "Bình Dương"


def test_convert_ward_to_new_ward():
    body = {"old_province": "Bạc Liêu", "old_ward": "Xã Vĩnh Mỹ A"}
    res = client.post("/api/v1/conversions", json=body, headers=PRO_KEY)
    assert res.status_code == 201
    assert res.get_json()["new_province"] == "Cà Mau"
    assert res.get_json()["new_wards"] == ["xã Hòa Bình"]


def test_split_ward_returns_all_new_wards():
    body = {"old_province": "Cà Mau", "old_ward": "Tạ An Khương"}
    res = client.post("/api/v1/conversions", json=body, headers=PRO_KEY)
    assert res.status_code == 201
    assert res.get_json()["new_wards"] == ["xã Tạ An Khương", "xã Đầm Dơi"]


def test_unknown_ward_returns_400():
    body = {"old_province": "Cà Mau", "old_ward": "Xã Không Có"}
    res = client.post("/api/v1/conversions", json=body, headers=PRO_KEY)
    assert res.status_code == 400
    assert res.get_json()["error"] == "unknown_ward"


def test_ward_of_unsupported_province_returns_400():
    body = {"old_province": "Bình Dương", "old_ward": "Phú Cường"}
    res = client.post("/api/v1/conversions", json=body, headers=PRO_KEY)
    assert res.status_code == 400
    assert res.get_json()["error"] == "ward_not_supported"


def test_create_conversion_unknown_province_returns_400():
    res = client.post("/api/v1/conversions", json={"old_province": "Sài Gòn"}, headers=PRO_KEY)
    assert res.status_code == 400
    assert res.get_json()["error"] == "unknown_province"


def test_create_conversion_missing_field_returns_400():
    res = client.post("/api/v1/conversions", json={}, headers=PRO_KEY)
    assert res.status_code == 400
    assert res.get_json()["error"] == "missing_field"


def test_get_conversion_by_id():
    created = client.post("/api/v1/conversions", json={"old_province": "Hà Giang"}, headers=PRO_KEY)
    conversion_id = created.get_json()["id"]

    res = client.get("/api/v1/conversions/" + str(conversion_id), headers=PRO_KEY)
    assert res.status_code == 200
    assert res.get_json()["new_province"] == "Tuyên Quang"


def test_other_customer_cannot_see_conversion():
    created = client.post("/api/v1/conversions", json={"old_province": "Nam Định"}, headers=PRO_KEY)
    conversion_id = created.get_json()["id"]

    res = client.get("/api/v1/conversions/" + str(conversion_id), headers=ADMIN_KEY)
    assert res.status_code == 404


def test_list_conversions_only_own():
    client.post("/api/v1/conversions", json={"old_province": "Quảng Nam"}, headers=PRO_KEY)
    res = client.get("/api/v1/conversions", headers=PRO_KEY)
    assert res.get_json()["count"] >= 1

    res = client.get("/api/v1/conversions", headers=ADMIN_KEY)
    assert res.get_json()["count"] == 0


def test_response_has_rate_limit_header():
    limiter.reset()
    res = client.get("/api/v1/provinces", headers=FREE_KEY)
    assert res.headers["X-RateLimit-Remaining"] == "4"


def test_free_plan_hits_rate_limit():
    limiter.reset()
    for i in range(5):
        res = client.get("/api/v1/provinces", headers=FREE_KEY)
        assert res.status_code == 200

    res = client.get("/api/v1/provinces", headers=FREE_KEY)
    assert res.status_code == 429
    assert res.get_json()["error"] == "rate_limited"
    assert res.headers["X-RateLimit-Remaining"] == "0"


def test_admin_metrics_needs_admin_key():
    res = client.get("/api/v1/admin/metrics", headers=PRO_KEY)
    assert res.status_code == 403


def test_admin_metrics_counts_calls():
    client.get("/api/v1/provinces", headers=PRO_KEY)
    client.get("/api/v1/provinces")

    res = client.get("/api/v1/admin/metrics", headers=ADMIN_KEY)
    assert res.status_code == 200
    metrics = res.get_json()
    assert metrics["today_calls"] > 0
    assert metrics["today_errors"] > 0
    assert metrics["api_mau_30d"] >= 1
