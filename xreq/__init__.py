"""XReq: a small, friendly HTTP client powered by HTTPX."""

from .client import (
    Client,
    delete,
    get,
    head,
    options,
    patch,
    post,
    put,
    request,
)
from .async_client import AsyncClient
from .response import Response
from .exceptions import (
    HTTPStatusError,
    RequestError,
    Timeout,
    TooManyRedirects,
    XReqError,
)

__version__ = "0.1.1"

__all__ = [
    "Client",
    "AsyncClient",
    "Response",
    "get",
    "post",
    "put",
    "patch",
    "delete",
    "head",
    "options",
    "request",
    "XReqError",
    "RequestError",
    "HTTPStatusError",
    "Timeout",
    "TooManyRedirects",
    "__version__",
]
