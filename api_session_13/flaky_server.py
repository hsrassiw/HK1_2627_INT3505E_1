from flask import Flask, jsonify

app = Flask(__name__)

request_count = 0


@app.get("/api/v1/pricing")
def get_pricing():
    global request_count
    request_count = request_count + 1

    if request_count <= 2:
        print("lan", request_count, "-> tra 503")
        return jsonify(error="service_unavailable"), 503

    print("lan", request_count, "-> tra 200")
    return jsonify(version="2026-08-31")


if __name__ == "__main__":
    app.run(port=5001)
