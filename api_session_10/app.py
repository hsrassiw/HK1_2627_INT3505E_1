import time
from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)


@app.get("/healthz")
def healthz():
    return {"status": "ok"}, 200


@app.route("/orders", methods=["POST"])
def create_order():
    return jsonify({"id": 42}), 201


@app.route("/health")
def health():
    return "ok"


@app.route("/boom")
def boom():
    return jsonify(error="boom"), 500


@app.route("/slow")
def slow():
    time.sleep(1.5)
    return "slow"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
