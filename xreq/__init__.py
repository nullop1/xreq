<<<<<<< HEAD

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
=======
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
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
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

<<<<<<< HEAD
__version__ = "0.1.0"
=======
__version__ = "0.1.1"
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe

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
