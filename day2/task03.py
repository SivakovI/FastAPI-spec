import asyncio
import random

CORO_COUNT = 3


async def wait_random(n: int) -> str:
    delay = random.randint(1, 5)
    await asyncio.sleep(delay)
    return f"Задача {n+1}/{CORO_COUNT} завершилась через {delay} секунд"


async def main():
    for task in asyncio.as_completed([wait_random(i) for i in range(CORO_COUNT)]):
        print(await task)


if __name__ == "__main__":
    asyncio.run(main())
