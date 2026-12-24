
"""Exceptions exposed by XReq."""


class XReqError(Exception):
    """Base exception for all XReq errors."""


class RequestError(XReqError):
    """A network or request-related error."""


class Timeout(RequestError):
    """The request timed out."""


class TooManyRedirects(RequestError):
    """Too many redirects were encountered."""


class HTTPStatusError(RequestError):
    """An unsuccessful HTTP response."""

    def __init__(self, message, response=None):
        super().__init__(message)
        self.response = response
