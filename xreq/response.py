"""A small wrapper around httpx.Response."""

from .exceptions import HTTPStatusError


class Response:
    """Simplified HTTP response returned by XReq."""

    def __init__(self, response):
        self._response = response

    @property
    def status(self):
        return self._response.status_code

    @property
    def status_code(self):
        return self._response.status_code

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
    def ok(self):
        return self._response.is_success

    def json(self):
        """Decode the response body as JSON."""
        return self._response.json()

    def raise_for_status(self):
        """Raise HTTPStatusError for 4xx/5xx responses."""
        try:
            self._response.raise_for_status()
        except Exception as exc:
            raise HTTPStatusError(
                str(exc),
                status=self.status,
                url=self.url,
                response=self,
            ) from exc
        return self

    def __repr__(self):
        return f"<XReq Response [{self.status}]>"
