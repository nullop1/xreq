import httpx
import pytest
from xreq import Response, HTTPStatusError, RequestError
from xreq import Response, HTTPStatusError


def make_response(status=200, json_data=None):
    request = httpx.Request("GET", "https://example.com")
    response = httpx.Response(status, json=json_data, request=request)
    return Response(response)


def test_response_properties():
    response = make_response(json_data={"hello": "world"})
    assert response.status == 200
    assert response.status_code == 200
    assert response.ok is True
    assert response.json() == {"hello": "world"}
    assert response.url == "https://example.com"


def test_error_status_is_not_ok():
    response = make_response(status=404)
    assert response.ok is False
    with pytest.raises(HTTPStatusError):
        response.raise_for_status()


def test_raise_for_status_returns_response_on_success():
    response = make_response()
    assert response.raise_for_status() is response


def test_http_status_error_contains_response():
    response = make_response(status=404)

    with pytest.raises(HTTPStatusError) as error:
        response.raise_for_status()

    assert error.value.response is response
    assert isinstance(error.value, RequestError)
def test_raise_for_status_raises_http_status_error():
    import httpx
    import pytest
    from xreq import Response, HTTPStatusError

    raw_response = httpx.Response(
        404,
        request=httpx.Request("GET", "https://example.com"),
    )

    response = Response(raw_response)

    with pytest.raises(HTTPStatusError) as exc:
        response.raise_for_status()

    assert exc.value.response is response
def test_is_error():
    import httpx
    from xreq import Response

    success = Response(httpx.Response(200))
    redirect = Response(httpx.Response(301))
    not_found = Response(httpx.Response(404))
    server_error = Response(httpx.Response(500))

    assert success.is_error is False
    assert redirect.is_error is False
    assert not_found.is_error is True
    assert server_error.is_error is True
def test_reason_phrase():
    import httpx
    from xreq import Response

    response = Response(httpx.Response(200))

    assert response.reason_phrase == "OK"
def test_response_request():
    import httpx
    from xreq import Response

    request = httpx.Request("GET", "https://example.com")
    raw_response = httpx.Response(200, request=request)
    response = Response(raw_response)

    assert response.request.method == "GET"
    assert str(response.request.url) == "https://example.com"
def test_response_history():
    import httpx
    from xreq import Response

    request = httpx.Request("GET", "https://example.com")

    redirect_response = httpx.Response(
        301,
        request=request,
    )

    final_response = httpx.Response(
        200,
        request=request,
        history=[redirect_response],
    )

    response = Response(final_response)

    assert len(response.history) == 1
    assert isinstance(response.history[0], Response)
    assert response.history[0].status == 301
def test_response_links():
    import httpx
    from xreq import Response

    raw_response = httpx.Response(
        200,
        headers={
            "Link": '<https://example.com/page/2>; rel="next", '
                    '<https://example.com/page/1>; rel="previous"'
        },
    )

    response = Response(raw_response)

    assert response.links["next"]["url"] == "https://example.com/page/2"
    assert response.links["previous"]["url"] == "https://example.com/page/1"
def test_response_status_categories_and_cookies():
    import httpx
    from xreq import Response

    success = Response(httpx.Response(200))
    redirect = Response(httpx.Response(302))
    client_error = Response(httpx.Response(404))
    server_error = Response(httpx.Response(500))

    assert success.is_success is True
    assert success.is_redirect is False
    assert success.is_client_error is False
    assert success.is_server_error is False

    assert redirect.is_redirect is True

    assert client_error.is_client_error is True
    assert client_error.is_error is True

    assert server_error.is_server_error is True
    assert server_error.is_error is True

request = httpx.Request("GET", "https://example.com")

cookie_response = Response(
    httpx.Response(
        200,
        request=request,
        headers={"Set-Cookie": "session=abc123; Path=/"}
    )
)

assert cookie_response.cookies["session"] == "abc123"

def test_response_cookies():
    request = httpx.Request("GET", "https://example.com")

    cookie_response = Response(
        httpx.Response(
            200,
            request=request,
            headers={"Set-Cookie": "session=abc123; Path=/"}
        )
    )

    assert cookie_response.cookies["session"] == "abc123"