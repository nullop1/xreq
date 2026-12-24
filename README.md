# XReq

<<<<<<< HEAD
**A small, friendly HTTP client for Python, powered by HTTPX.**

XReq is a lightweight HTTP client library designed to make HTTP requests simple and convenient. It provides both synchronous and asynchronous clients with a clean API.

## Installation

Install XReq using pip:

```bash
pip install xreq-client
=======
A small, friendly HTTP client for Python, powered by [HTTPX](https://www.python-httpx.org/).

XReq provides a simple API for making synchronous and asynchronous HTTP requests, with reusable clients and a lightweight response wrapper.

> **Current status:** XReq is in early development (0.1.x). The public API may change before 1.0.

## Installation

Install the package from PyPI:

```bash
python -m pip install xreq-client
```

The package is named `xreq-client` on PyPI, but you import it as `xreq` in Python.

For local development:

```bash
python -m pip install -e ".[test]"
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
```

## Quick Start

Making your first request:

```python
import xreq

response = xreq.get("https://httpbin.org/get")

print(response.status)
print(response.json())
print(response.ok)
```

<<<<<<< HEAD
## HTTP Methods

XReq supports all common HTTP methods:
=======
## Sending JSON
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe

```python
import xreq

# GET
response = xreq.get("https://httpbin.org/get")

# POST
response = xreq.post(
    "https://httpbin.org/post",
    json={"name": "XReq"}
)

<<<<<<< HEAD
# PUT
response = xreq.put(
    "https://httpbin.org/put",
    json={"name": "Updated"}
)

# PATCH
response = xreq.patch(
    "https://httpbin.org/patch",
    json={"name": "Changed"}
)

# DELETE
response = xreq.delete("https://httpbin.org/delete")

# HEAD
response = xreq.head("https://httpbin.org/get")

# OPTIONS
response = xreq.options("https://httpbin.org/get")
```

## Using a Client

Use `Client` when you want to reuse configuration across multiple requests.
=======
print(response.status)
print(response.json())
```

## Supported request methods

The module-level API supports:

- `xreq.get(url, **kwargs)`
- `xreq.post(url, **kwargs)`
- `xreq.put(url, **kwargs)`
- `xreq.patch(url, **kwargs)`
- `xreq.delete(url, **kwargs)`
- `xreq.head(url, **kwargs)`
- `xreq.options(url, **kwargs)`
- `xreq.request(method, url, **kwargs)`

Request keyword arguments are passed to HTTPX. This includes options such as `params`, `headers`, `json`, `data`, `content`, `timeout`, and `follow_redirects`.

## Reusable synchronous client

Use `Client` when you want to share configuration and connections across multiple requests:
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe

```python
import xreq

with xreq.Client(
<<<<<<< HEAD
    base_url="https://httpbin.org",
    timeout=10
) as client:
    response = client.get("/get")
    print(response.json())
```

You can configure the client with options such as:

- `timeout`
- `headers`
- `follow_redirects`
- `verify`
- `base_url`
- `cookies`
- `transport`
- `params`

## Async Requests

XReq also supports asynchronous HTTP requests through `AsyncClient`.
=======
    timeout=15,
    headers={"User-Agent": "MyApp/1.0"},
) as client:
    response = client.get("https://httpbin.org/get")
    print(response.status)
```

A client can be configured with `timeout`, `headers`, `follow_redirects`, `verify`, `base_url`, `cookies`, `params`, and an HTTPX `transport`.

Use `close()` to close it manually, or use it as a context manager as shown above.

## Asynchronous requests

Use `AsyncClient` in asynchronous applications:
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe

```python
import asyncio
import xreq

async def main():
<<<<<<< HEAD
    async with xreq.AsyncClient() as client:
        response = await client.get(
            "https://httpbin.org/get"
        )

=======
    async with xreq.AsyncClient(timeout=10) as client:
        response = await client.get("https://httpbin.org/get")
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
        print(response.status)
        print(response.json())

asyncio.run(main())
```

<<<<<<< HEAD
## Response

XReq wraps HTTPX responses in its own `Response` class.
=======
The asynchronous client supports the same request methods and configuration options. It is closed automatically when the `async with` block exits.

## Response

XReq returns a `Response` wrapper around the HTTPX response. The currently exposed properties and methods are:

- `status` and `status_code`
- `ok` and `is_error`
- `text` and `content`
- `headers`, `url`, `encoding`, and `elapsed`
- `reason_phrase`, `request`, `history`, and `links`
- `json(**kwargs)`
- `raise_for_status()`

`raise_for_status()` returns the response when the status is successful. For an unsuccessful status, it raises XReq's `HTTPStatusError`, which provides the wrapped response through its `response` attribute.
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe

Available response properties include:

<<<<<<< HEAD
| Property | Description |
|---|---|
| `status` | HTTP status code |
| `status_code` | HTTP status code |
| `ok` | Whether the response is successful |
| `is_success` | Whether the status is successful |
| `is_error` | Whether the status indicates an error |
| `is_redirect` | Whether the response is a redirect |
| `is_client_error` | Whether the status is a 4xx error |
| `is_server_error` | Whether the status is a 5xx error |
| `text` | Response body as text |
| `content` | Response body as bytes |
| `headers` | Response headers |
| `url` | Response URL |
| `encoding` | Response text encoding |
| `elapsed` | Time taken for the request |
| `reason_phrase` | HTTP reason phrase |
| `request` | Associated request |
| `history` | Previous redirect responses |
| `links` | Parsed response links |
| `cookies` | Response cookies |

Example:

```python
response = xreq.get("https://httpbin.org/get")

print(response.status)
print(response.headers)
print(response.text)
print(response.json())
=======
XReq exposes the following exceptions:

- `XReqError`: base class for XReq exceptions
- `RequestError`: request or network error
- `Timeout`: request timeout
- `TooManyRedirects`: redirect limit exceeded
- `HTTPStatusError`: raised by `response.raise_for_status()`

## Examples

Runnable examples are available in the [examples](examples/) directory:

- `basic.py`: a simple request
- `client.py`: using a reusable client
- `async_example.py`: asynchronous requests

## Development and tests

Clone the repository, then install the project with its test dependencies:

```bash
python -m pip install -e ".[test]"
python -m pytest
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
```

## Error Handling

XReq provides custom exceptions:

- `XReqError`
- `RequestError`
- `HTTPStatusError`
- `Timeout`
- `TooManyRedirects`

Example:

```python
import xreq

try:
    response = xreq.get(
        "https://httpbin.org/delay/15",
        timeout=2
    )
except xreq.Timeout:
    print("The request timed out.")
except xreq.RequestError as error:
    print(f"Request failed: {error}")
```

You can also check HTTP status codes:

```python
response = xreq.get("https://httpbin.org/status/404")

response.raise_for_status()
```

## Streaming

XReq supports synchronous streaming:

```python
import xreq

with xreq.Client() as client:
    with client.stream(
        "GET",
        "https://httpbin.org/stream/5"
    ) as response:
        for line in response.iter_lines():
            print(line)
```

Available synchronous streaming methods:

- `iter_bytes()`
- `iter_text()`
- `iter_lines()`
- `iter_raw()`

Asynchronous streaming methods are also available on `Response`:

- `aiter_bytes()`
- `aiter_text()`
- `aiter_lines()`
- `aiter_raw()`

## License

<<<<<<< HEAD
XReq is licensed under the MIT License.

## Links

- **PyPI:** https://pypi.org/project/xreq-client/
- **GitHub:** https://github.com/nullop1/xreq
- **Documentation:** https://null.heavenmarket.ir/docs/xreq/
=======
XReq is released under the MIT License. See [LICENSE](LICENSE).

## Links

- [GitHub repository](https://github.com/nullop1/xreq)
- [PyPI package](https://pypi.org/project/xreq-client/)
>>>>>>> 22ffae16bf631e457ad49c08f71ce20a71635d72b426d290b07807ff857a83fe
