from uetshop_sdk import UetShopClient, APIError

client = UetShopClient(api_key="sk_test_123")
print("pricing:", client.pricing())
print("usage:", client.usage("c2", tier="free"))

try:
    client.usage("c2", tier="gold")
except APIError as error:
    print("loi 4xx:", error.status, error.code)

flaky_client = UetShopClient(api_key="sk_test_123", base_url="http://127.0.0.1:5001")
print("retry:", flaky_client.pricing())
