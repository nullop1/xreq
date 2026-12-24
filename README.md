# XReq

A small, friendly HTTP client for Python, powered by [httpx](https://www.python-httpx.org/).

> XReq is an early development release (0.1.0). APIs may change before 1.0.

## Installation

```bash
pip install xreq
```

For development:

```bash
pip install -e ".[test]"
```

## Quick start

```python
import xreq

response = xreq.get("https://httpbin.org/get")

print(response.status)
print(response.ok)
print(response.json())
```

## Send JSON

```python
response = xreq.post(
    "https://httpbin.org/post",
    json={"name": "Ducky"},
)
print(response.json())
```

## Reusable client

```python
with xreq.Client(timeout=15, headers={"User-Agent": "MyApp/1.0"}) as client:
    response = client.get("https://httpbin.org/get")
    print(response.status)
```

A reusable client keeps connections alive between requests. Close it with `close()` or use a `with` block.

## Async

```python
import asyncio
import xreq

async def main():
    async with xreq.AsyncClient(timeout=10) as client:
        response = await client.get("https://httpbin.org/get")
        print(response.json())

asyncio.run(main())
```

## Supported methods

`get`, `post`, `put`, `patch`, `delete`, `head`, `options`

Both `Client` and `AsyncClient` support these methods.

## Response

- `response.status` / `response.status_code`
- `response.ok`
- `response.text`
- `response.content`
- `response.headers`
- `response.url`
- `response.json()`
- `response.raise_for_status()`

## Exceptions

- `XReqError`: base exception
- `RequestError`: request/network error
- `Timeout`: request timeout
- `TooManyRedirects`: redirect limit exceeded
- `HTTPStatusError`: raised by `raise_for_status()` for 4xx/5xx responses

## Development

```bash
python -m pip install -e ".[test]"
pytest
```

## License

MIT. See [LICENSE](LICENSE).
