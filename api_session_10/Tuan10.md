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
