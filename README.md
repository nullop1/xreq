
# XReq

A small, friendly HTTP client for Python, powered by [httpx](https://www.python-httpx.org/).

> XReq is an early development release (0.1.0). APIs may change before 1.0.

## Features

- Simple and clean API
- Synchronous and asynchronous clients
- All common HTTP methods
- Reusable clients
- Default headers, cookies and query parameters
- Custom timeouts and transports
- Response inspection
- Synchronous and asynchronous streaming
- Friendly exception hierarchy
- Powered by HTTPX

## Installation

```bash
pip install xreq
```

## Quick Start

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

print(response.json())
```

## HTTP Methods

```python
xreq.get(url)
xreq.post(url)
xreq.put(url)
xreq.patch(url)
xreq.delete(url)
xreq.head(url)
xreq.options(url)
```

All methods accept additional request arguments supported by HTTPX.

## Reusable Client

```python
import xreq

with xreq.Client(
    timeout=15,
    headers={"User-Agent": "MyApp/1.0"},
) as client:
    response = client.get("https://httpbin.org/get")
    print(response.status)
```

Reusable clients keep connections alive between requests.

## Async Client

```python
import asyncio
import xreq

async def main():
    async with xreq.AsyncClient(timeout=10) as client:
        response = await client.get(
            "https://httpbin.org/get"
        )

        print(response.json())

asyncio.run(main())
```

## Streaming

For large responses, use streaming instead of loading the
entire response into memory.

### Synchronous Streaming

```python
import xreq

with xreq.Client() as client:
    with client.stream(
        "GET",
        "https://httpbin.org/stream/10",
    ) as response:
        for chunk in response.iter_bytes():
            print(chunk)
```

### Asynchronous Streaming

```python
import asyncio
import xreq

async def main():
    async with xreq.AsyncClient() as client:
        async with client.stream(
            "GET",
            "https://httpbin.org/stream/10",
        ) as response:
            async for chunk in response.aiter_bytes():
                print(chunk)

asyncio.run(main())
```

Streaming responses should be consumed inside their context
manager so their connections are properly closed.

## Response

XReq provides a simplified response object.

### Properties

- `status`
- `status_code`
- `ok`
- `is_success`
- `is_error`
- `is_redirect`
- `is_client_error`
- `is_server_error`
- `reason_phrase`
- `text`
- `content`
- `headers`
- `url`
- `encoding`
- `elapsed`
- `request`
- `history`
- `links`
- `cookies`

### Methods

- `json()`
- `raise_for_status()`
- `iter_bytes()`
- `iter_text()`
- `iter_lines()`
- `iter_raw()`
- `aiter_bytes()`
- `aiter_text()`
- `aiter_lines()`
- `aiter_raw()`
- `close()`
- `aclose()`

Note: Streaming methods are intended for streaming responses.
Reading `content`, `text` or `json()` before consuming a
streaming response may raise an error.

## Exceptions

XReq provides its own exception hierarchy:

- `XReqError`: Base exception
- `RequestError`: Network or request-related error
- `Timeout`: Request timeout
- `TooManyRedirects`: Too many redirects
- `HTTPStatusError`: Unsuccessful HTTP response

Example:

```python
import xreq

try:
    response = xreq.get("https://httpbin.org/status/404")
    response.raise_for_status()

except xreq.HTTPStatusError as error:
    print(error)
    print(error.response.status)

except xreq.RequestError as error:
    print("Request failed:", error)
```

## Development

Clone the repository and install development dependencies:

```bash
python -m pip install -e ".[test]"
```

Run the test suite:

```bash
python -m pytest -v
```

## License

MIT. See [LICENSE](LICENSE).
