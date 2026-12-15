# Lab01

`GET /api/v1/pricing` trả 3 tier, header `X-Pricing-Version` và `Cache-Control: public, max-age=60`:
![alt text](lab1_pricing.png)

`GET /api/v1/usage/c2?tier=free`: 25000 call, vượt quota 15000 → 15 × $0.50 = $7.5, header `no-store` (không cache):
![alt text](lab1_usage.png)

Pytest 3 case:
![alt text](lab1_pytest.png)

# Lab02

SDK trong `sdk/uetshop_sdk/client.py`, cài bằng pip:
![alt text](lab2_install.png)

Gọi API qua SDK: `pricing`, `usage` trả JSON; tier sai trả 400 thì SDK báo `APIError` ngay, không gửi lại; server lỗi 503 thì SDK tự gửi lại:
![alt text](lab2_demo.png)

`flaky_server.py` trả 503 hai lần rồi 200, SDK gửi lại sau 1s rồi 2s:
![alt text](lab2_retry.png)

# Lab03

Gọi 4 request rồi xem metrics, MAU không tính khách ẩn danh:
![alt text](lab3_metrics.png)

# Bài tập về nhà

## Flask MVP

Code trong [btvn/](btvn/), đổi địa chỉ cũ sang tỉnh, xã mới.

Pytest 18 case:
![alt text](btvn_pytest.png)

Đổi xã, xã bị tách trả nhiều xã mới, xem theo id, thiếu key trả 401:
![alt text](btvn_curl.png)

Free key quá 5 req/phút trả 429, metrics admin:
![alt text](btvn_429.png)

## Business plan

[business_plan.pdf](business_plan.pdf): 4 trang, mô hình Freemium cho API đổi địa chỉ.
