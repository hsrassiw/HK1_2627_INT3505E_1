# Address Converter API (MVP)

Từ 1/7/2025, Việt Nam còn 34 tỉnh/thành và sắp xếp lại xã/phường. API này đổi tỉnh cũ, xã cũ trong địa chỉ sang tỉnh mới, xã mới.

Dữ liệu: 34 tỉnh (Nghị quyết 202/2025/QH15) và xã/phường của tỉnh Cà Mau, gồm cả Bạc Liêu cũ (Nghị quyết 1655/NQ-UBTVQH15).

## Chạy

```
pip install -r requirements.txt
python app.py
pytest -q
```

API key demo (header `X-API-Key`): `key_free_demo` (5 req/phút), `key_pro_demo` (60 req/phút), `key_admin_demo` (xem metrics).

## Endpoint

| Method | Path | Mô tả |
|---|---|---|
| GET | `/api/v1/provinces` | 34 tỉnh mới và các tỉnh cũ gộp vào |
| POST | `/api/v1/conversions` | Đổi `old_province`, `old_ward` (không bắt buộc) sang tên mới |
| GET | `/api/v1/conversions` | Danh sách conversion của mình |
| GET | `/api/v1/conversions/<id>` | Xem một conversion |
| GET | `/api/v1/admin/metrics` | Số call, lỗi, latency, MAU (cần key admin) |

Xã cũ bị tách hoặc trùng tên thì `new_wards` trả về nhiều xã để khách chọn.

## Ví dụ

```
$ curl -H "X-API-Key: key_free_demo" -H "Content-Type: application/json" \
    -d '{"old_province": "Bac Lieu", "old_ward": "Vinh My A"}' localhost:5000/api/v1/conversions
201 {"created_at":"2026-12-15T14:08:38","id":1,"new_province":"Cà Mau","new_wards":["xã Hòa Bình"],"old_province":"Bạc Liêu","old_ward":"Vinh My A"}

$ curl localhost:5000/api/v1/provinces
401 {"error":"invalid_api_key","message":"Thiếu hoặc sai header X-API-Key"}

$ curl -i -H "X-API-Key: key_free_demo" localhost:5000/api/v1/provinces   # lần thứ 6 trong 1 phút
429 X-RateLimit-Remaining: 0
    {"error":"rate_limited","message":"Vượt giới hạn 5 per 1 minute"}
```
