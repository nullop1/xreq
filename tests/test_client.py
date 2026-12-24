import asyncio
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import httpx
import pytest

from xreq import (
    AsyncClient,
    Client,
    RequestError,
    Timeout,
    TooManyRedirects,
)


def handler(request):
    return httpx.Response(
        200,
        json={
            "method": request.method,
            "path": request.url.path,
        },
    )


def test_client_get_with_mock_transport():
    client = Client()
    client._client.close()
    client._client = httpx.Client(
        transport=httpx.MockTransport(handler)
    )

    response = client.get("https://example.com/hello")

    assert response.status == 200
    assert response.ok is True
    assert response.json() == {
        "method": "GET",
        "path": "/hello",
    }

    client.close()


def test_client_context_manager():
    with Client() as client:
        assert client._client.is_closed is False

    assert client._client.is_closed is True


def test_invalid_url_raises_request_error():
    with Client() as client:
        with pytest.raises(RequestError):
            client.get("not a valid url")


def test_post_request():
    def post_handler(request):
        return httpx.Response(
            201,
            json={"created": True},
        )

    transport = httpx.MockTransport(post_handler)

    with Client(transport=transport) as client:
        response = client.post(
            "https://example.com/users",
            json={"name": "Ducky"},
        )

    assert response.status == 201
    assert response.json()["created"] is True


def test_timeout_is_converted_to_xreq_timeout():
    def timeout_handler(request):
        raise httpx.ReadTimeout(
            "Request timed out",
            request=request,
        )

    transport = httpx.MockTransport(timeout_handler)

    with Client(transport=transport) as client:
        with pytest.raises(Timeout):
            client.get("https://example.com")


def test_too_many_redirects_is_converted():
    def redirect_handler(request):
        raise httpx.TooManyRedirects(
            "Too many redirects",
            request=request,
        )

    transport = httpx.MockTransport(redirect_handler)

    with Client(transport=transport) as client:
        with pytest.raises(TooManyRedirects):
            client.get("https://example.com")


def test_request_parameters():
    def request_handler(request):
        return httpx.Response(
            200,
            json={
                "query": request.url.params.get("q"),
                "user_agent": request.headers.get("User-Agent"),
                "cookie": request.headers.get("Cookie"),
                "body": json.loads(request.content),
            },
        )

    transport = httpx.MockTransport(request_handler)

    with Client(transport=transport) as client:
        client._client.cookies.set("session", "abc123")

        response = client.get(
            "https://example.com/search",
            params={"q": "python"},
            headers={"User-Agent": "XReq/0.1"},
            json={"name": "Ducky"},
        )

        result = response.json()

        assert result["query"] == "python"
        assert result["user_agent"] == "XReq/0.1"
        assert "session=abc123" in result["cookie"]
        assert result["body"] == {"name": "Ducky"}


def test_base_url():
    def request_handler(request):
        return httpx.Response(
            200,
            json={"url": str(request.url)},
        )

    transport = httpx.MockTransport(request_handler)

    with Client(
        base_url="https://api.example.com",
        transport=transport,
    ) as client:
        response = client.get("/users")

        assert response.json()["url"] == (
            "https://api.example.com/users"
        )


def test_async_client_base_url():
    async def run():
        def request_handler(request):
            return httpx.Response(
                200,
                json={"url": str(request.url)},
            )

        transport = httpx.MockTransport(request_handler)

        async with AsyncClient(
            base_url="https://api.example.com",
            transport=transport,
        ) as client:
            response = await client.get("/users")

            assert response.json()["url"] == (
                "https://api.example.com/users"
            )

    asyncio.run(run())


def test_default_headers():
    def request_handler(request):
        return httpx.Response(
            200,
            json={
                "user_agent": request.headers.get("User-Agent"),
                "authorization": request.headers.get("Authorization"),
            },
        )

    transport = httpx.MockTransport(request_handler)

    with Client(
        headers={
            "User-Agent": "XReq/0.1",
            "Authorization": "Bearer test-token",
        },
        transport=transport,
    ) as client:
        response = client.get("https://example.com")

        result = response.json()

        assert result["user_agent"] == "XReq/0.1"
        assert result["authorization"] == "Bearer test-token"


def test_request_headers_override_default_headers():
    def request_handler(request):
        return httpx.Response(
            200,
            json={
                "user_agent": request.headers.get("User-Agent"),
            },
        )

    transport = httpx.MockTransport(request_handler)

    with Client(
        headers={"User-Agent": "XReq/0.1"},
        transport=transport,
    ) as client:
        response = client.get(
            "https://example.com",
            headers={"User-Agent": "Custom-Agent/1.0"},
        )

        assert response.json()["user_agent"] == "Custom-Agent/1.0"


def test_default_params():
    def request_handler(request):
        return httpx.Response(
            200,
            json={
                "api_key": request.url.params.get("api_key"),
                "version": request.url.params.get("version"),
                "page": request.url.params.get("page"),
            },
        )

    transport = httpx.MockTransport(request_handler)

    with Client(
        base_url="https://api.example.com",
        params={"api_key": "123", "version": "1"},
        transport=transport,
    ) as client:
        response = client.get(
            "/users",
            params={"page": "2"},
        )

        result = response.json()

        assert result["api_key"] == "123"
        assert result["version"] == "1"
        assert result["page"] == "2"


def test_async_client_default_params():
    async def run():
        def request_handler(request):
            return httpx.Response(
                200,
                json={
                    "api_key": request.url.params.get("api_key"),
                    "page": request.url.params.get("page"),
                },
            )

        transport = httpx.MockTransport(request_handler)

        async with AsyncClient(
            base_url="https://api.example.com",
            params={"api_key": "123"},
            transport=transport,
        ) as client:
            response = await client.get(
                "/users",
                params={"page": "2"},
            )

            result = response.json()

            assert result["api_key"] == "123"
            assert result["page"] == "2"

    asyncio.run(run())


def test_request_timeout_override():
    def request_handler(request):
        return httpx.Response(200, json={"success": True})

    transport = httpx.MockTransport(request_handler)

    with Client(
        timeout=5.0,
        transport=transport,
    ) as client:
        response = client.get(
            "https://example.com",
            timeout=20.0,
        )

        assert response.json()["success"] is True


def test_async_request_timeout_override():
    async def run():
        def request_handler(request):
            return httpx.Response(200, json={"success": True})

        transport = httpx.MockTransport(request_handler)

        async with AsyncClient(
            timeout=5.0,
            transport=transport,
        ) as client:
            response = await client.get(
                "https://example.com",
                timeout=20.0,
            )

            assert response.json()["success"] is True

    asyncio.run(run())


def run_slow_server():
    class SlowHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            import time

            time.sleep(0.5)

            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")

        def log_message(self, format, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), SlowHandler)

    thread = threading.Thread(
        target=server.serve_forever,
        daemon=True,
    )
    thread.start()

    return server


def test_actual_timeout():
    server = run_slow_server()
    url = f"http://127.0.0.1:{server.server_address[1]}/slow"

    try:
        with Client(timeout=0.05) as client:
            with pytest.raises(Timeout):
                client.get(url)
    finally:
        server.shutdown()
        server.server_close()


def test_async_actual_timeout():
    async def run():
        server = run_slow_server()
        url = f"http://127.0.0.1:{server.server_address[1]}/slow"

        try:
            async with AsyncClient(timeout=0.05) as client:
                with pytest.raises(Timeout):
                    await client.get(url)
        finally:
            server.shutdown()
            server.server_close()

    asyncio.run(run())


def test_sync_client_constructor_cookies():
    def cookie_handler(request):
        return httpx.Response(
            200,
            json={"cookie": request.headers.get("cookie", "")},
        )

    transport = httpx.MockTransport(cookie_handler)

    with Client(
        cookies={"session": "sync-token"},
        transport=transport,
    ) as client:
        response = client.get("https://example.com")

    assert "session=sync-token" in response.json()["cookie"]


def test_async_client_constructor_cookies():
    async def run():
        def cookie_handler(request):
            return httpx.Response(
                200,
                json={"cookie": request.headers.get("cookie", "")},
            )

        transport = httpx.MockTransport(cookie_handler)

        async with AsyncClient(
            cookies={"session": "async-token"},
            transport=transport,
        ) as client:
            response = await client.get("https://example.com")

        assert "session=async-token" in response.json()["cookie"]

    asyncio.run(run())


def test_sync_stream_bytes():
    def stream_handler(request):
        return httpx.Response(
            200,
            content=b"Hello Streaming",
        )

    transport = httpx.MockTransport(stream_handler)

    with Client(transport=transport) as client:
        with client.stream("GET", "https://example.com") as response:
            assert response.status_code == 200
            assert b"".join(response.iter_bytes()) == b"Hello Streaming"


def test_sync_stream_text():
    def stream_handler(request):
        return httpx.Response(
            200,
            text="Hello XReq",
        )

    transport = httpx.MockTransport(stream_handler)

    with Client(transport=transport) as client:
        with client.stream("GET", "https://example.com") as response:
            assert response.text == "Hello XReq"


@pytest.mark.asyncio
async def test_async_stream_bytes():
    async def stream_handler(request):
        return httpx.Response(
            200,
            content=b"Hello Async Streaming",
        )

    transport = httpx.MockTransport(stream_handler)

    async with AsyncClient(transport=transport) as client:
        async with client.stream("GET", "https://example.com") as response:
            chunks = [
                chunk async for chunk in response.aiter_bytes()
            ]

            assert b"".join(chunks) == b"Hello Async Streaming"


@pytest.mark.asyncio
async def test_async_stream_text():
    async def stream_handler(request):
        return httpx.Response(
            200,
            text="Hello Async XReq",
        )

    transport = httpx.MockTransport(stream_handler)

    async with AsyncClient(transport=transport) as client:
        async with client.stream("GET", "https://example.com") as response:
            assert response.text == "Hello Async XReq"


def test_sync_stream_lines():
    def stream_handler(request):
        return httpx.Response(
            200,
            content=b"line1\nline2\n",
        )

    transport = httpx.MockTransport(stream_handler)

    with Client(transport=transport) as client:
        with client.stream("GET", "https://example.com") as response:
            assert list(response.iter_lines()) == ["line1", "line2"]


def test_sync_stream_raw():
    body = b"Hello Raw Streaming"

    def stream_handler(request):
        return httpx.Response(
            200,
            stream=httpx.ByteStream(body),
        )

    transport = httpx.MockTransport(stream_handler)

    with Client(transport=transport) as client:
        with client.stream("GET", "https://example.com") as response:
            assert b"".join(response.iter_raw()) == body


@pytest.mark.asyncio
async def test_async_stream_lines():
    async def stream_handler(request):
        return httpx.Response(
            200,
            content=b"line1\nline2\n",
        )

    transport = httpx.MockTransport(stream_handler)

    async with AsyncClient(transport=transport) as client:
        async with client.stream("GET", "https://example.com") as response:
            lines = [
                line async for line in response.aiter_lines()
            ]

            assert lines == ["line1", "line2"]


@pytest.mark.asyncio
async def test_async_stream_raw():
    body = b"Hello Async Raw Streaming"

    class AsyncBodyStream(httpx.AsyncByteStream):
        async def __aiter__(self):
            yield body

        async def aclose(self):
            pass

    async def stream_handler(request):
        return httpx.Response(
            200,
            stream=AsyncBodyStream(),
        )

    transport = httpx.MockTransport(stream_handler)

    async with AsyncClient(transport=transport) as client:
        async with client.stream("GET", "https://example.com") as response:
            chunks = [
                chunk async for chunk in response.aiter_raw()
            ]

            assert b"".join(chunks) == body


def test_sync_stream_preserves_caller_exception():
    error = httpx.HTTPError("caller error")

    transport = httpx.MockTransport(
        lambda request: httpx.Response(200, content=b"test")
    )

    with Client(transport=transport) as client:
        with pytest.raises(httpx.HTTPError) as exc_info:
            with client.stream("GET", "https://example.com"):
                raise error

    assert exc_info.value is error


@pytest.mark.asyncio
async def test_async_stream_preserves_caller_exception():
    error = httpx.HTTPError("caller error")

    async def stream_handler(request):
        return httpx.Response(200, content=b"test")

    transport = httpx.MockTransport(stream_handler)

    async with AsyncClient(transport=transport) as client:
        with pytest.raises(httpx.HTTPError) as exc_info:
            async with client.stream("GET", "https://example.com"):
                raise error

    assert exc_info.value is error
