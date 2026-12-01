# Lab01

Chạy server:
![alt text](lab1_server.png)

`GET /healthz` trả 200:
![alt text](lab1_healthz.png)

Pytest:
![alt text](lab1_pytest.png)

GitHub Actions chạy đủ 3 job `test` → `publish` → `smoke-test`:
![alt text](lab1_actions.png)

Smoke test chạy image vừa push lên GHCR, gọi `/healthz`:
![alt text](lab1_smoke.png)

## Deploy lên VM Ubuntu (AWS EC2)

Job `deploy` SSH vào EC2 (secrets `PROD_HOST`, `PROD_USER`, `SSH_KEY`), chạy `/opt/api/deploy.sh <sha>`: pull image theo SHA, chạy container mới, gọi `/healthz`, lỗi thì rollback về image cũ.

Pipeline 4 job:
![alt text](lab1_vm_actions.png)

Log job `deploy`:
![alt text](lab1_vm_deploy.png)

Gọi API trên VM:
![alt text](lab1_vm_healthz.png)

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
# Bài tập về nhà

Bài 1 làm ở Lab01 (workflow `.github/workflows/ci.yml`, image tag theo git SHA), Bài 3 làm ở Lab03.

## Bài 2

Lấy code Buổi 6 (`btvn2/`: login JWT + CRUD orders), thêm 4 lớp: secrets từ env, Talisman, Flask-Limiter (login 5/phút theo IP, orders 10/phút theo user), validate input login.

Thiếu secret trong env thì app không chạy:
![alt text](btvn_no_secret.png)

Chạy server:
![alt text](btvn_server.png)

Gọi bằng http bị chuyển sang https (302):
![alt text](btvn_https.png)

Login sai quá 5 lần/phút theo IP trả 429:
![alt text](btvn_login_429.png)

Login đúng trả 200, có security headers và `X-RateLimit-*`:
![alt text](btvn_login.png)

Input sai kiểu/độ dài trả 400:
![alt text](btvn_validate.png)

`/api/orders` quá 10 lần/phút theo user trả 429:
![alt text](btvn_orders_429.png)
