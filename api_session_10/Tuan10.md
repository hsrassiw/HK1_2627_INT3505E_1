# Lab01

Chạy server:
![alt text](lab1_server.png)

`GET /healthz` trả 200:
![alt text](lab1_healthz.png)

Pytest:
![alt text](lab1_pytest.png)

GitHub Actions chạy đủ 3 job `test` → `publish` → `smoke-test`:
![alt text](lab1_actions.png)

Smoke test chạy image vừa push lên GHCR, gọi `/healthz` (không có VM nên thay bước deploy SSH bằng bước này):
![alt text](lab1_smoke.png)

# Lab02

Chạy local không có HTTPS và Redis nên gửi thêm header `X-Forwarded-Proto: https` (giả lập reverse proxy có TLS) và rate-limit lưu trong RAM.

Thiếu secret trong env thì app không chạy:
![alt text](lab2_no_secret.png)

Chạy server:
![alt text](lab2_server.png)

Gọi bằng http bị chuyển sang https (302):
![alt text](lab2_https.png)

Thiếu token, token sai, token hết hạn đều trả 401:
![alt text](lab2_401.png)

Token hợp lệ trả 201, có security headers và `X-RateLimit-*`:
![alt text](lab2_201.png)

`name` rỗng trả 400:
![alt text](lab2_400.png)

Gọi quá 10 lần/phút trả 429:
![alt text](lab2_429.png)

# Lab03

Chạy app + Prometheus + Grafana bằng Docker Compose:
![alt text](lab3_up.png)

`/metrics` do `prometheus_flask_exporter` sinh ra:
![alt text](lab3_metrics.png)

Prometheus scrape được app (UP):
![alt text](lab3_targets.png)

Dashboard Grafana 4 panel RED:
![alt text](lab3_dashboard.png)

Gọi `/slow` liên tục, p95 > 1s nên alert `ApiP95High` chuyển Firing:
![alt text](lab3_alert.png)