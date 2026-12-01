import os
import bcrypt
from flask import Flask, jsonify, request
from flask_jwt_extended import (
    JWTManager, create_access_token, create_refresh_token,
    jwt_required, get_jwt_identity, get_jwt
)
from flask_talisman import Talisman
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from auth import require_roles, require_scopes, user_owns_resource
from data import ORDERS, USERS, find_user, load_permissions, orders_by_owner

app = Flask(__name__)
app.json.ensure_ascii = False
app.json.sort_keys = False

# (1) Secrets: bắt buộc lấy từ env, không còn giá trị mặc định trong code
app.config.update(
    SECRET_KEY=os.environ["FLASK_SECRET_KEY"],
    JWT_SECRET_KEY=os.environ["JWT_SECRET_KEY"],
    JWT_ACCESS_TOKEN_EXPIRES=900,
    JWT_REFRESH_TOKEN_EXPIRES=2592000,
    JWT_ALGORITHM="HS256",
    DEBUG=False,
)
jwt = JWTManager(app)

# (2) HTTPS / security headers
Talisman(app, force_https=True,
         strict_transport_security=True,
         content_security_policy={"default-src": "'none'"})

# (3) Rate limit: login theo IP, API theo user đã verify JWT
limiter = Limiter(get_remote_address, app=app,
                  storage_uri="memory://",
                  headers_enabled=True)


def user_key():
    return "u:" + get_jwt_identity()


@app.errorhandler(429)
def too_many(e):
    return jsonify(error="too_many_requests"), 429


# nap user tu token, trong auth.py dung current_user de lay ra
@jwt.user_lookup_loader
def load_user(_h, claims):
    return find_user(claims["sub"])


# ___POST /api/auth/login___ cap access + refresh kem claims
@app.post("/api/auth/login")
@limiter.limit("5/minute;20/hour")
def login():
    body = request.get_json(silent=True)
    # (4) Validate input trước khi dùng
    if not isinstance(body, dict):
        return jsonify(error="invalid_json"), 400
    email, pwd = body.get("email"), body.get("password")
    if not isinstance(email, str) or "@" not in email or len(email) > 254:
        return jsonify(error="invalid_email"), 400
    if not isinstance(pwd, str) or not 1 <= len(pwd) <= 128:
        return jsonify(error="invalid_password"), 400
    user = USERS.get(email)
    if not user or not bcrypt.checkpw(pwd.encode(), user["pwd_hash"]):
        return jsonify(error="invalid_credentials"), 401
    claims = load_permissions(user["id"])
    uid = str(user["id"])
    return jsonify(
        access=create_access_token(identity=uid, additional_claims=claims),
        refresh=create_refresh_token(identity=uid, additional_claims=claims),
    )


# ___GET /api/orders___ token + scope orders:read
@app.get("/api/orders")
@jwt_required()
@limiter.limit("10/minute", key_func=user_key)
def list_orders():
    uid = get_jwt_identity()
    claims = get_jwt()
    if "orders:read" not in claims.get("scopes", []):
        return jsonify(error="insufficient_scope"), 403
    return jsonify(orders_by_owner(uid))


# ___POST /api/auth/refresh___ refresh token lay access new
@app.post("/api/auth/refresh")
@jwt_required(refresh=True)
def refresh():
    claims = load_permissions(get_jwt_identity())
    return jsonify(access=create_access_token(
        identity=get_jwt_identity(), additional_claims=claims))


# ___DELETE /api/orders/<id>___ 3 lop check: role, scope, chu order
@app.delete("/api/orders/<int:id>")
@jwt_required()
@limiter.limit("10/minute", key_func=user_key)
@require_roles("admin", "manager")
@require_scopes("orders:write")
@user_owns_resource("id")
def delete_order(id):
    ORDERS.pop(id)
    return "", 204


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
