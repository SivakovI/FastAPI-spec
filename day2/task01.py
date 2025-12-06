import asyncio
import random

CORO_COUNT = 3


async def wait_random() -> None:
    delay = random.randint(1, 5)
    await asyncio.sleep(delay)
    print(f"Задача завершилась через {delay} секунд")


async def main():
    await asyncio.gather(*[wait_random() for _ in range(CORO_COUNT)])


if __name__ == "__main__":
    asyncio.run(main())
