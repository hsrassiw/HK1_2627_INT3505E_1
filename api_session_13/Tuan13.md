# Lab01

`GET /api/v1/pricing` trả 3 tier, header `X-Pricing-Version` và `Cache-Control: public, max-age=60`:
![alt text](lab1_pricing.png)

`GET /api/v1/usage/c2?tier=free`: 25000 call, vượt quota 15000 → 15 × $0.50 = $7.5, header `no-store` (không cache):
![alt text](lab1_usage.png)

Pytest 3 case:
![alt text](lab1_pytest.png)