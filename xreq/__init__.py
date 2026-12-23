"""XReq - a small, friendly HTTP client for Python."""

from .client import Client, get, post, put, patch, delete, head, options
from .response import Response
from .exceptions import XReqError, RequestError, HTTPStatusError

__all__ = [
    "Client", "Response",
    "get", "post", "put", "patch", "delete", "head", "options",
    "XReqError", "RequestError", "HTTPStatusError",
]

__version__ = "0.1.0"
