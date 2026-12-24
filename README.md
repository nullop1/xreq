# XReq

**A small, friendly HTTP client for Python, powered by [HTTPX](https://www.python-httpx.org/).**

XReq provides a clean and simple API for making synchronous and asynchronous HTTP requests, with reusable clients, response helpers, and streaming support.

[![PyPI version](https://img.shields.io/pypi/v/xreq-client)](https://pypi.org/project/xreq-client/)
[![Python versions](https://img.shields.io/pypi/pyversions/xreq-client)](https://pypi.org/project/xreq-client/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **Status:** XReq is currently in early development (0.1.x). Its public API may change before the 1.0 release.

## Installation

Install XReq from PyPI:

```bash
python -m pip install xreq-client
```

The package is named `xreq-client` on PyPI, but the Python import name is `xreq`.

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
import xreq

response = xreq.post(
    "https://httpbin.org/post",
    json={"name": "Ducky"},
)

print(response.status)
print(response.json())
```

## Reusable client

Use `Client` when you want to reuse configuration and connections across multiple requests.

```python
import xreq

with xreq.Client(
    base_url="https://httpbin.org",
    timeout=15,
    headers={"User-Agent": "MyApp/1.0"},
) as client:
    response = client.get("/get")
    print(response.json())
```

## Asynchronous requests

XReq also supports asynchronous applications through `AsyncClient`.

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

## Streaming

XReq supports synchronous and asynchronous streaming.

### Synchronous

```python
import xreq

with xreq.Client() as client:
    with client.stream("GET", "https://httpbin.org/stream/5") as response:
        for line in response.iter_lines():
            print(line)
```

### Asynchronous

```python
import asyncio
import xreq

async def main():
    async with xreq.AsyncClient() as client:
        async with client.stream(
            "GET",
            "https://httpbin.org/stream/5",
        ) as response:
            async for line in response.aiter_lines():
                print(line)

asyncio.run(main())
```

## Features

- Simple module-level request functions.
- Synchronous and asynchronous clients.
- Reusable client configuration.
- JSON, form, query parameter, header, and content support through HTTPX.
- Response wrapper with convenient properties and helpers.
- Synchronous and asynchronous streaming.
- XReq-specific exception classes.
- Built on top of HTTPX.

## Supported request methods

```python
xreq.get(url, **kwargs)
xreq.post(url, **kwargs)
xreq.put(url, **kwargs)
xreq.patch(url, **kwargs)
xreq.delete(url, **kwargs)
xreq.head(url, **kwargs)
xreq.options(url, **kwargs)
xreq.request(method, url, **kwargs)
```

Request keyword arguments are passed to HTTPX. This includes options such as `params`, `headers`, `json`, `data`, `content`, `timeout`, and `follow_redirects`.

## Response

XReq returns a `Response` wrapper around the HTTPX response.

Some useful properties and methods:

- `status` and `status_code`
- `ok`, `is_success`, `is_error`
- `is_redirect`, `is_client_error`, `is_server_error`
- `text` and `content`
- `headers`, `cookies`, and `url`
- `encoding`, `elapsed`, and `reason_phrase`
- `request`, `history`, and `links`
- `json(**kwargs)`
- `raise_for_status()`
- Synchronous and asynchronous streaming iterators

## Exceptions

XReq exposes the following exceptions:

| Exception | Description |
|---|---|
| `XReqError` | Base class for XReq exceptions |
| `RequestError` | Request or network error |
| `Timeout` | Request timeout |
| `TooManyRedirects` | Redirect limit exceeded |
| `HTTPStatusError` | Raised by `response.raise_for_status()` |

## Documentation

For the complete guide, API reference, examples, streaming instructions, and exception handling, visit:

**[XReq Documentation](https://null.heavenmarket.ir/docs/xreq/)**

## Examples

Runnable examples are available in the [`examples/`](examples/) directory:

- `basic.py` — a simple request.
- `client.py` — using a reusable client.
- `async_example.py` — asynchronous requests.

## Development

Clone the repository:

```bash
git clone https://github.com/nullop1/xreq.git
cd xreq
```

Install the project with its test dependencies:

```bash
python -m pip install -e ".[test]"
```

Run the test suite:

```bash
python -m pytest
```

## Requirements

- Python 3.9 or newer.
- HTTPX `>=0.27,<1`.

## Links

- **Website:** https://null.heavenmarket.ir/
- **Documentation:** https://null.heavenmarket.ir/docs/xreq/
- **GitHub:** https://github.com/nullop1/xreq
- **PyPI:** https://pypi.org/project/xreq-client/
- **HTTPX:** https://www.python-httpx.org/

## License

XReq is released under the MIT License. See the [LICENSE](LICENSE) file for details.