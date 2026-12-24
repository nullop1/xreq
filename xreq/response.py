"""A small wrapper around httpx.Response."""

import httpx

from .exceptions import HTTPStatusError


class Response:
    """A friendly wrapper around an HTTPX response."""

    def __init__(self, response):
        self._response = response

    @property
    def status(self):
        return self._response.status_code

    @property
    def status_code(self):
        return self._response.status_code

    @property
    def ok(self):
        return self._response.is_success

    @property
    def is_success(self):
        return self._response.is_success

    @property
    def is_error(self):
        return self._response.is_error

    @property
    def is_redirect(self):
        return self._response.is_redirect

    @property
    def is_client_error(self):
        return self._response.is_client_error

    @property
    def is_server_error(self):
        return self._response.is_server_error

    @property
    def text(self):
        return self._response.text

    @property
    def content(self):
        return self._response.content

    @property
    def headers(self):
        return self._response.headers

    @property
    def cookies(self):
        return self._response.cookies

    @property
    def url(self):
        return str(self._response.url)

    @property
    def encoding(self):
        return self._response.encoding

    @property
    def elapsed(self):
        return self._response.elapsed

    @property
    def reason_phrase(self):
        return self._response.reason_phrase

    @property
    def request(self):
        return self._response.request

    @property
    def history(self):
        return [Response(response) for response in self._response.history]

    @property
    def links(self):
        return self._response.links

    def json(self, **kwargs):
        return self._response.json(**kwargs)

    def iter_bytes(self, chunk_size=None):
        return self._response.iter_bytes(chunk_size=chunk_size)

    def iter_text(self, chunk_size=None):
        return self._response.iter_text(chunk_size=chunk_size)

    def iter_lines(self):
        return self._response.iter_lines()

    def iter_raw(self, chunk_size=None):
        return self._response.iter_raw(chunk_size=chunk_size)

    async def aiter_bytes(self, chunk_size=None):
        async for chunk in self._response.aiter_bytes(chunk_size=chunk_size):
            yield chunk

    async def aiter_text(self, chunk_size=None):
        async for chunk in self._response.aiter_text(chunk_size=chunk_size):
            yield chunk

    async def aiter_lines(self):
        async for line in self._response.aiter_lines():
            yield line

    async def aiter_raw(self, chunk_size=None):
        async for chunk in self._response.aiter_raw(chunk_size=chunk_size):
            yield chunk

    def raise_for_status(self):
        try:
            self._response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise HTTPStatusError(
                str(exc),
                response=self,
            ) from exc

        return self

    def __repr__(self):
        return f"<Response [{self.status_code}]>"
