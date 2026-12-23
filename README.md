# XReq

A small, friendly HTTP client for Python, powered by [HTTPX](https://www.python-httpx.org/).

> Early development: API may change before the first stable release.

## Installation

For local development:

```bash
python -m pip install -e .
```

## Quick start

```python
import xreq

response = xreq.get("https://httpbin.org/get")

print(response.status)
print(response.ok)
print(response.text)
```

## JSON

```python
response = xreq.get("https://httpbin.org/json")
data = response.json()

print(data)
```

## Sending data

```python
response = xreq.post(
    "https://httpbin.org/post",
    json={"username": "Ducky"},
    timeout=15,
)

print(response.status)
```

## Reusable client

```python
import xreq

with xreq.Client(timeout=10, headers={"User-Agent": "MyApp/1.0"}) as api:
    response = api.get("https://httpbin.org/get")
    print(response.json())
```

## Supported methods

- `get`
- `post`
- `put`
- `patch`
- `delete`
- `head`
- `options`

All request keyword arguments supported by HTTPX can be passed through, including `params`, `headers`, `json`, `data`, `content`, `timeout`, and `follow_redirects` (where applicable).

## Errors

Network and transport errors are wrapped as `xreq.RequestError`.

HTTP error statuses are not raised automatically. Call:

```python
response.raise_for_status()
```

This raises `xreq.HTTPStatusError` for unsuccessful HTTP statuses.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
```

## License

MIT. See [LICENSE](LICENSE).
