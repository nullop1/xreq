"""Synchronous XReq client and module-level convenience functions."""

import httpx
from contextlib import contextmanager
from .exceptions import RequestError, Timeout, TooManyRedirects
from .response import Response

def _wrap_error(exc):
    if isinstance(exc, httpx.TimeoutException):
        return Timeout(str(exc))
    if isinstance(exc, httpx.TooManyRedirects):
        return TooManyRedirects(str(exc))
    return RequestError(str(exc))


class Client:
    """Reusable synchronous client.

    Example:
        with xreq.Client(timeout=10) as client:
            response = client.get("https://example.com")
    """
    
    def __init__(
        self,
        *,
        timeout=10.0,
        headers=None,
        follow_redirects=True,
        verify=True,
        base_url=None,
        transport=None,
        params=None,
        cookies=None,
    ):
        self._client = httpx.Client(
            timeout=timeout,
            headers=headers,
            follow_redirects=follow_redirects,
            verify=verify,
            base_url=base_url or "",
            cookies=cookies,
            transport=transport,
            params=params,
        )

    def request(self, method, url, **kwargs):
        try:
            result = self._client.request(method, url, **kwargs)
            return Response(result)
        except httpx.HTTPError as exc:
            raise _wrap_error(exc) from exc
    @contextmanager
    def stream(self, method, url, **kwargs):
        try:
            with self._client.stream(method, url, **kwargs) as result:
                yield Response(result)
        except httpx.HTTPError as exc:
            raise _wrap_error(exc) from exc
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
        self._client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()


_default_client = Client()


def request(method, url, **kwargs):
    """Send a request using XReq's shared default client."""
    return _default_client.request(method, url, **kwargs)


def get(url, **kwargs):
    return request("GET", url, **kwargs)


def post(url, **kwargs):
    return request("POST", url, **kwargs)


def put(url, **kwargs):
    return request("PUT", url, **kwargs)


def patch(url, **kwargs):
    return request("PATCH", url, **kwargs)


def delete(url, **kwargs):
    return request("DELETE", url, **kwargs)


def head(url, **kwargs):
    return request("HEAD", url, **kwargs)


def options(url, **kwargs):
    return request("OPTIONS", url, **kwargs)
