"""HTTP client implementation powered by HTTPX."""

import httpx

from .exceptions import RequestError
from .response import Response


class Client:
    """Reusable XReq client.

    Example:
        client = Client(timeout=10)
        response = client.get("https://example.com")
        client.close()
    """

    def __init__(self, *, timeout=10.0, headers=None, follow_redirects=True):
        self._client = httpx.Client(
            timeout=timeout,
            headers=headers,
            follow_redirects=follow_redirects,
        )

    def request(self, method, url, **kwargs):
        """Send an HTTP request and return an XReq Response."""
        try:
            result = self._client.request(method, url, **kwargs)
        except httpx.HTTPError as exc:
            raise RequestError(f"Request failed: {exc}") from exc
        return Response(result)

    def get(self, url, **kwargs):
        return self.request("GET", url, **kwargs)

    def post(self, url, **kwargs):
        return self.request("POST", url, **kwargs)

    def put(self, url, **kwargs):
        return self.request("PUT", url, **kwargs)

    def patch(self, url, **kwargs):
        return self.request("PATCH", url, **kwargs)

    def delete(self, url, **kwargs):
        return self.request("DELETE", url, **kwargs)

    def head(self, url, **kwargs):
        return self.request("HEAD", url, **kwargs)

    def options(self, url, **kwargs):
        return self.request("OPTIONS", url, **kwargs)

    def close(self):
        """Close the underlying connection pool."""
        self._client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()


# Simple module-level API for quick one-off requests.
_default_client = Client()


def request(method, url, **kwargs):
    return _default_client.request(method, url, **kwargs)


def get(url, **kwargs):
    return _default_client.get(url, **kwargs)


def post(url, **kwargs):
    return _default_client.post(url, **kwargs)


def put(url, **kwargs):
    return _default_client.put(url, **kwargs)


def patch(url, **kwargs):
    return _default_client.patch(url, **kwargs)


def delete(url, **kwargs):
    return _default_client.delete(url, **kwargs)


def head(url, **kwargs):
    return _default_client.head(url, **kwargs)


def options(url, **kwargs):
    return _default_client.options(url, **kwargs)
