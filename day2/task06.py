import asyncio
from time import perf_counter

import aiohttp

urls = {"https://www.yandex.com", "https://www.google.com", "https://www.python.org"}


async def fetch(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return url, response.status


async def main():
    start_time = perf_counter()
    tasks = [asyncio.create_task(fetch(url)) for url in urls]
    try:
        for task in asyncio.as_completed(tasks):
            url, status = await task
            for t in tasks:
                t.cancel()
            print(f"Received code {status} for {url} in {perf_counter() - start_time}s")
    except asyncio.CancelledError:
        print("All tasks were cancelled")


if __name__ == "__main__":
    asyncio.run(main())
