import xreq

response = xreq.get("https://httpbin.org/get", timeout=10)

print(response.status)
print(response.ok)
print(response.json())
