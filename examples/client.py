import xreq

with xreq.Client(
    timeout=15,
    headers={"User-Agent": "XReq-example/0.1"},
) as client:
    response = client.post(
        "https://httpbin.org/post",
        json={"name": "Ducky"},
    )
    print(response.status)
    print(response.json())
