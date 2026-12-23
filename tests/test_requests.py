import httpx
import pytest

import xreq
from xreq.response import Response


def test_response_properties():
    raw = httpx.Response(
        200,
        request=httpx.Request("GET", "https://example.com"),
        text="hello",
    )
    response = Response(raw)

    assert response.status == 200
    assert response.status_code == 200
    assert response.ok is True
    assert response.text == "hello"
    assert response.url == "https://example.com"


def test_response_json():
    raw = httpx.Response(
        200,
        request=httpx.Request("GET", "https://example.com"),
        json={"answer": 42},
    )
    assert Response(raw).json() == {"answer": 42}


def test_raise_for_status():
    raw = httpx.Response(
        404,
        request=httpx.Request("GET", "https://example.com/missing"),
    )
    response = Response(raw)

    with pytest.raises(xreq.HTTPStatusError) as error:
        response.raise_for_status()

    assert error.value.status == 404
