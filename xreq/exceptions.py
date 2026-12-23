"""Exceptions raised by XReq."""


class XReqError(Exception):
    """Base exception for XReq."""


class RequestError(XReqError):
    """Raised when a request cannot be completed."""


class HTTPStatusError(XReqError):
    """Raised when a response has an unsuccessful HTTP status.

    Attributes:
        status: HTTP status code.
        url: Request URL.
        response: The XReq Response object.
    """

    def __init__(self, message, *, status=None, url=None, response=None):
        super().__init__(message)
        self.status = status
        self.url = url
        self.response = response
