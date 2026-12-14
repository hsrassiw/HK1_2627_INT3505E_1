import time
import requests


class APIError(Exception):
    def __init__(self, code, status):
        super().__init__(str(status) + " " + code)
        self.code = code
        self.status = status


class UetShopClient:
    def __init__(self, api_key, base_url="http://127.0.0.1:5000", retries=3, timeout=10):
        if not (api_key.startswith("sk_test_") or api_key.startswith("sk_live_")):
            raise ValueError("api_key phải bắt đầu bằng sk_test_ hoặc sk_live_")
        self.session = requests.Session()
        self.session.headers["Authorization"] = "Bearer " + api_key
        self.base_url = base_url.rstrip("/")
        self.retries = retries
        self.timeout = timeout

    def pricing(self):
        return self._request("GET", "/api/v1/pricing")

    def usage(self, cid, tier="free"):
        return self._request("GET", "/api/v1/usage/" + cid, {"tier": tier})

    def _request(self, method, path, params=None):
        wait_seconds = 1
        for attempt in range(1, self.retries + 1):
            response = self.session.request(
                method,
                self.base_url + path,
                params=params,
                timeout=self.timeout,
            )

            if response.status_code < 400:
                return response.json()

            if response.status_code < 500 and response.status_code != 429:
                raise APIError(response.json()["error"], response.status_code)

            if attempt == self.retries:
                raise APIError("max_retries", response.status_code)
            time.sleep(wait_seconds)
            wait_seconds = wait_seconds * 2
