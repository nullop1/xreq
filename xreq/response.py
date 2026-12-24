"""A small wrapper around httpx.Response."""

import httpx

<<<<<<< HEAD

class Response:
    """Simplified HTTP response with sync and async streaming support."""
=======
from .exceptions import HTTPStatusError


class Response:
    """Simplified HTTP response with access to useful HTTPX response data."""
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe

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
    def is_error(self):
        return self._response.is_error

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
    def url(self):
        return str(self._response.url)

    @property
    def encoding(self):
        return self._response.encoding

    @property
    def elapsed(self):
        return self._response.elapsed

<<<<<<< HEAD
    @property
    def is_error(self):
        return self._response.is_error

    @property
    def is_success(self):
        return self._response.is_success

    @property
    def is_redirect(self):
        return self._response.is_redirect

    @property
    def is_client_error(self):
        return self._response.is_client_error

    @property
    def is_server_error(self):
        return self._response.is_server_error

=======
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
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

<<<<<<< HEAD
    @property
    def cookies(self):
        return self._response.cookies

=======
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
    def json(self, **kwargs):
        return self._response.json(**kwargs)

    def raise_for_status(self):
        try:
            self._response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise HTTPStatusError(str(exc), response=self) from exc
        return self

<<<<<<< HEAD
    # Synchronous streaming

    def iter_bytes(self, chunk_size=None):
        return self._response.iter_bytes(chunk_size)

    def iter_text(self, chunk_size=None):
        return self._response.iter_text(chunk_size)

    def iter_lines(self):
        return self._response.iter_lines()

    def iter_raw(self, chunk_size=None):
        return self._response.iter_raw(chunk_size)

    # Asynchronous streaming

    def aiter_bytes(self, chunk_size=None):
        return self._response.aiter_bytes(chunk_size)

    def aiter_text(self, chunk_size=None):
        return self._response.aiter_text(chunk_size)

    def aiter_lines(self):
        return self._response.aiter_lines()

    def aiter_raw(self, chunk_size=None):
        return self._response.aiter_raw(chunk_size)

    def close(self):
        self._response.close()

    async def aclose(self):
        await self._response.aclose()

=======
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
    def __repr__(self):
        return f"<XReq Response [{self.status}]>"