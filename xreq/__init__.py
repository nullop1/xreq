
"""XReq: a small, friendly HTTP client powered by httpx."""

from .client import (
    Client,
    get,
    post,
    put,
    patch,
    delete,
    head,
    options,
    request,
)
from .async_client import AsyncClient
from .response import Response
from .exceptions import (
    XReqError,
    RequestError,
    HTTPStatusError,
    Timeout,
    TooManyRedirects,
)

__version__ = "0.1.0"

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
