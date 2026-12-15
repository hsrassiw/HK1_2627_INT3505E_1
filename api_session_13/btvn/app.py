import os
from datetime import datetime
from flask import Flask, jsonify, request, g
from flask_limiter import Limiter
from sqlalchemy import create_engine, Column, Integer, String, DateTime, JSON
from sqlalchemy.orm import declarative_base, Session

from analytics import install_analytics, get_metrics
from provinces import NEW_PROVINCES, find_province
from wards import NEW_WARDS, find_new_wards

API_KEYS = {
    "key_free_demo": {"customer_id": "shop_a", "plan": "free"},
    "key_pro_demo": {"customer_id": "shop_b", "plan": "pro"},
    "key_admin_demo": {"customer_id": "admin", "plan": "admin"},
}

PLAN_LIMITS = {
    "free": "5 per minute",
    "pro": "60 per minute",
    "admin": "60 per minute",
}

app = Flask(__name__)
app.json.ensure_ascii = False 

engine = create_engine(os.environ.get("DB_URL", "sqlite:///mvp.db"))

Base = declarative_base()


class Conversion(Base):
    __tablename__ = "conversions"
    id = Column(Integer, primary_key=True)
    customer_id = Column(String(64), index=True)
    old_province = Column(String(64))
    old_ward = Column(String(64))
    new_province = Column(String(64))
    new_wards = Column(JSON)
    created_at = Column(DateTime)


Base.metadata.create_all(engine)

install_analytics(app, engine)


def get_api_key():
    return request.headers.get("X-API-Key", "")


@app.before_request
def check_api_key():
    key_info = API_KEYS.get(get_api_key())
    if key_info is None:
        return jsonify(error="invalid_api_key", message="Thiếu hoặc sai header X-API-Key"), 401
    g.customer_id = key_info["customer_id"]
    g.plan = key_info["plan"]


def get_rate_limit():
    return PLAN_LIMITS[g.plan]


limiter = Limiter(
    get_api_key,
    app=app,
    application_limits=[get_rate_limit],
    headers_enabled=True,
    storage_uri="memory://",
)


@app.errorhandler(429)
def too_many_requests(error):
    return jsonify(error="rate_limited", message="Vượt giới hạn " + str(error.description)), 429


def conversion_to_dict(conversion):
    return {
        "id": conversion.id,
        "old_province": conversion.old_province,
        "old_ward": conversion.old_ward,
        "new_province": conversion.new_province,
        "new_wards": conversion.new_wards,
        "created_at": conversion.created_at.isoformat(timespec="seconds"),
    }


@app.get("/api/v1/provinces")
def list_provinces():
    provinces = []
    for new_name in NEW_PROVINCES:
        provinces.append({"name": new_name, "merged_from": NEW_PROVINCES[new_name]})
    return jsonify(count=len(provinces), data=provinces)


@app.get("/api/v1/conversions")
def list_conversions():
    with Session(engine) as db:
        conversions = (
            db.query(Conversion)
            .filter(Conversion.customer_id == g.customer_id)
            .order_by(Conversion.id)
            .all()
        )
        data = []
        for conversion in conversions:
            data.append(conversion_to_dict(conversion))
    return jsonify(count=len(data), data=data)


@app.post("/api/v1/conversions")
def create_conversion():
    body = request.get_json(silent=True)
    if body is None or "old_province" not in body:
        return jsonify(error="missing_field", message="Cần trường old_province"), 400

    province = find_province(body["old_province"])
    if province is None:
        return jsonify(error="unknown_province", message="Không có tỉnh cũ: " + body["old_province"]), 400

    old_ward = body.get("old_ward")
    new_wards = []
    if old_ward is not None:
        if province["old_name"] not in NEW_WARDS:
            return jsonify(error="ward_not_supported", message="Mới có dữ liệu xã của Cà Mau và Bạc Liêu"), 400
        new_wards = find_new_wards(province["old_name"], old_ward)
        if len(new_wards) == 0:
            return jsonify(error="unknown_ward", message="Không có xã cũ: " + old_ward), 400

    conversion = Conversion(
        customer_id=g.customer_id,
        old_province=province["old_name"],
        old_ward=old_ward,
        new_province=province["new_name"],
        new_wards=new_wards,
        created_at=datetime.now(),
    )
    with Session(engine) as db:
        db.add(conversion)
        db.commit()
        result = conversion_to_dict(conversion)
    return jsonify(result), 201


@app.get("/api/v1/conversions/<int:conversion_id>")
def get_conversion(conversion_id):
    with Session(engine) as db:
        conversion = db.get(Conversion, conversion_id)
        if conversion is None or conversion.customer_id != g.customer_id:
            return jsonify(error="not_found", message="Không có conversion " + str(conversion_id)), 404
        result = conversion_to_dict(conversion)
    return jsonify(result)


@app.get("/api/v1/admin/metrics")
def admin_metrics():
    if g.plan != "admin":
        return jsonify(error="forbidden", message="Cần key admin"), 403
    return jsonify(get_metrics(engine))


if __name__ == "__main__":
    app.run(port=5000)
