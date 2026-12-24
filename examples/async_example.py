import asyncio
import xreq


async def main():
    async with xreq.AsyncClient(timeout=10) as client:
        response = await client.get("https://httpbin.org/get")
        print(response.status)
        print(response.json())


if __name__ == "__main__":
    asyncio.run(main())
