# XReq

**A small, friendly HTTP client for Python, powered by HTTPX.**

XReq is a lightweight HTTP client library designed to make HTTP requests simple and convenient. It provides both synchronous and asynchronous clients with a clean API.

## Installation

Install XReq using pip:

```bash
pip install xreq-client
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

## HTTP Methods

XReq supports all common HTTP methods:

```python
import xreq

# GET
response = xreq.get("https://httpbin.org/get")

# POST
response = xreq.post(
    "https://httpbin.org/post",
    json={"name": "XReq"}
)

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

```python
import xreq

with xreq.Client(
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

```python
import asyncio
import xreq

async def main():
    async with xreq.AsyncClient() as client:
        response = await client.get(
            "https://httpbin.org/get"
        )

        print(response.status)
        print(response.json())

asyncio.run(main())
```

## Response

XReq wraps HTTPX responses in its own `Response` class.

Available response properties include:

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

XReq is licensed under the MIT License.

## Links

- **PyPI:** https://pypi.org/project/xreq-client/
- **GitHub:** https://github.com/nullop1/xreq
- **Documentation:** https://null.heavenmarket.ir/docs/xreq/
