# uetshop-sdk

## Cài đặt

```
pip install ./sdk
```

## Dùng

```python
from uetshop_sdk import UetShopClient, APIError

client = UetShopClient(api_key="sk_test_123")
print(client.pricing())
print(client.usage("c2", tier="free"))

try:
    client.usage("c2", tier="gold")
except APIError as error:
    print(error.status, error.code)
```

SDK tự gửi lại khi gặp 429/5xx (chờ 1s, 2s), lỗi 4xx thì báo `APIError` ngay.
