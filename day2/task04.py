import asyncio
import random

CORO_COUNT = 4


async def random_int() -> int:
    await asyncio.sleep(random.randint(1, 5))
    return random.randint(0, 10)


async def main():
    results = await asyncio.gather(*[random_int() for _ in range(CORO_COUNT)])
    print(sum(results))


if __name__ == "__main__":
    asyncio.run(main())
