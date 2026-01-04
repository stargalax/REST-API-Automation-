import requests

class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    def _build_url(self, endpoint):
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def get(self, endpoint="", params=None):
        url = self._build_url(endpoint)
        return requests.get(url, params=params)

    def post(self, endpoint="", payload=None):
        url = self._build_url(endpoint)
        return requests.post(url, json=payload)

    def put(self, endpoint="", payload=None):
        url = self._build_url(endpoint)
        return requests.put(url, json=payload)

    def delete(self, endpoint=""):
        url = self._build_url(endpoint)
        return requests.delete(url)
