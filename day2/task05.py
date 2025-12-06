import asyncio
from time import perf_counter


async def coro() -> int:
    await asyncio.sleep(5)


async def main():
    start_time = perf_counter()

    task = asyncio.create_task(coro())
    run_time = 2

    while not task.done():
        await asyncio.sleep(1)
        run_time -= 1

        if run_time <= 0:
            task.cancel()
            break

    try:
        await task
        print("Task completed")
    except asyncio.CancelledError:
        print("Task was cancelled")

    print(f"Total runtime: {perf_counter() - start_time}")


if __name__ == "__main__":
    asyncio.run(main())
