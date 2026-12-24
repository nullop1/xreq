"""Synchronous XReq client."""

from contextlib import contextmanager
import sys

import httpx

from .exceptions import RequestError, Timeout, TooManyRedirects
from .response import Response


def _wrap_error(exc):
    if isinstance(exc, httpx.TimeoutException):
        return Timeout(str(exc))

    if isinstance(exc, httpx.TooManyRedirects):
        return TooManyRedirects(str(exc))

    return RequestError(str(exc))


class Client:
    """Reusable synchronous HTTP client."""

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
            transport=transport,
            params=params,
            cookies=cookies,
        )

    def request(self, method, url, **kwargs):
        try:
            response = self._client.request(method, url, **kwargs)
            return Response(response)
        except httpx.HTTPError as exc:
            raise _wrap_error(exc) from exc

    @contextmanager
    def stream(self, method, url, **kwargs):
        manager = self._client.stream(method, url, **kwargs)

        try:
            response = manager.__enter__()
        except httpx.HTTPError as exc:
            raise _wrap_error(exc) from exc

        try:
            yield Response(response)
        finally:
            manager.__exit__(*sys.exc_info())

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
