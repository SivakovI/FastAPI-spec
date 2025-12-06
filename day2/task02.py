import asyncio

CORO_COUNT = 4


async def coro_string(n: int) -> str:
    return f"Coro {n}"


async def main():
    results = await asyncio.gather(*[coro_string(i + 1) for i in range(CORO_COUNT)])
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
