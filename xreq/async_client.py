"""Asynchronous XReq client powered by httpx.AsyncClient."""

import httpx

from .client import _wrap_error
from .response import Response
from contextlib import asynccontextmanager

class AsyncClient:
    """Reusable asynchronous client.

    Example:
        async with xreq.AsyncClient() as client:
            response = await client.get("https://example.com")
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
        self._client = httpx.AsyncClient(
            timeout=timeout,
            headers=headers,
            follow_redirects=follow_redirects,
            verify=verify,
            base_url=base_url or "",
            cookies=cookies,
            transport=transport,
            params=params,
        )

    async def request(self, method, url, **kwargs):
        try:
            result = await self._client.request(method, url, **kwargs)
            return Response(result)
        except httpx.HTTPError as exc:
            raise _wrap_error(exc) from exc
    @asynccontextmanager
    async def stream(self, method, url, **kwargs):
        try:
            async with self._client.stream(method, url, **kwargs) as result:
                yield Response(result)
        except httpx.HTTPError as exc:
            raise _wrap_error(exc) from exc
    async def get(self, url, **kwargs):
        return await self.request("GET", url, **kwargs)

    async def post(self, url, **kwargs):
        return await self.request("POST", url, **kwargs)

    async def put(self, url, **kwargs):
        return await self.request("PUT", url, **kwargs)

    async def patch(self, url, **kwargs):
        return await self.request("PATCH", url, **kwargs)

    async def delete(self, url, **kwargs):
        return await self.request("DELETE", url, **kwargs)

    async def head(self, url, **kwargs):
        return await self.request("HEAD", url, **kwargs)

    async def options(self, url, **kwargs):
        return await self.request("OPTIONS", url, **kwargs)

    async def aclose(self):
        await self._client.aclose()

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.aclose()
