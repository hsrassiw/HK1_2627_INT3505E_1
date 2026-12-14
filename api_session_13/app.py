from flask import Flask, jsonify, request

app = Flask(__name__)

# đổi version để client biết
PRICING_VERSION = "2026-08-31"

TIERS = {
    "free": {"quota": 10000, "usd_per_1k_over": 0.50},
    "pro": {"quota": 1000000, "usd_per_1k_over": 0.30},
    "ent": {"quota": None, "usd_per_1k_over": 0.10},
}

call_counts = {
    "c1": 8000,
    "c2": 25000,
}


@app.get("/api/v1/pricing")
def get_pricing():
    response = jsonify(version=PRICING_VERSION, tiers=TIERS)
    response.headers["X-Pricing-Version"] = PRICING_VERSION
    response.headers["Cache-Control"] = "public, max-age=60"
    return response


@app.get("/api/v1/usage/<cid>")
def get_usage(cid):
    tier_name = request.args.get("tier", "free")
    if tier_name not in TIERS:
        return jsonify(error="unknown_tier"), 400
    if cid not in call_counts:
        return jsonify(error="customer_not_found"), 404

    tier = TIERS[tier_name]
    calls = call_counts[cid]

    if tier["quota"] is None:
        billable_calls = 0
    else:
        billable_calls = max(0, calls - tier["quota"])
    cost_usd = round(billable_calls / 1000 * tier["usd_per_1k_over"], 4)

    response = jsonify(
        cid=cid,
        tier=tier_name,
        calls=calls,
        cost_usd=cost_usd,
        version=PRICING_VERSION,
    )
    response.headers["Cache-Control"] = "no-store"
    return response


if __name__ == "__main__":
    app.run(port=5000)
