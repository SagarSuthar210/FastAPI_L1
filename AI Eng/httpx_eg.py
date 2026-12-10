import asyncio, httpx

async def main():
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get("https://pypi.org/pypi/httpx/json")
        print(r.status_code)
        print(r.headers["content-type"])
        data = r.json()
        print(data["info"]["name"], data["info"]["version"])
        print(data["info"]["summary"])

asyncio.run(main())