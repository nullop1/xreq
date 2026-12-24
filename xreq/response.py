"""A small wrapper around httpx.Response."""

import httpx

from .exceptions import HTTPStatusError


class Response:
    """Simplified HTTP response with access to useful HTTPX response data."""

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

    @property
    def cookies(self):
        return self._response.cookies
    @property
    def is_success(self):
        return 200 <= self.status_code < 300

    @property
    def is_redirect(self):
        return 300 <= self.status_code < 400

    @property
    def is_client_error(self):
        return 400 <= self.status_code < 500

    @property
    def is_server_error(self):
        return 500 <= self.status_code < 600
    def json(self, **kwargs):
        return self._response.json(**kwargs)

    def raise_for_status(self):
        try:
            self._response.raise_for_status()
        except httpx.HTTPStatusError as exc:
            raise HTTPStatusError(str(exc), response=self) from exc
        return self

    def __repr__(self):
        return f"<XReq Response [{self.status}]>"
