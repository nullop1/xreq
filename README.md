# XReq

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
```

## Quick start

```python
import xreq

response = xreq.get("https://httpbin.org/get")

print(response.status)
print(response.ok)
print(response.json())
```

## Sending JSON

```python
response = xreq.post(
    "https://httpbin.org/post",
    json={"name": "Ducky"},
)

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

```python
import xreq

with xreq.Client(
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

```python
import asyncio
import xreq

async def main():
    async with xreq.AsyncClient(timeout=10) as client:
        response = await client.get("https://httpbin.org/get")
        print(response.status)
        print(response.json())

asyncio.run(main())
```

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

## Exceptions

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
```

## License

XReq is released under the MIT License. See [LICENSE](LICENSE).

## Links

- [GitHub repository](https://github.com/nullop1/xreq)
- [PyPI package](https://pypi.org/project/xreq-client/)
