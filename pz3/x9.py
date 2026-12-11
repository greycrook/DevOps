import asyncio


STOP = object()


async def parcels(n):
    for number in range(1, n + 1):
        await asyncio.sleep(0.01)
        yield number


async def deliver(number):
    await asyncio.sleep(0.05)
    if number % 5 == 0:
        raise ValueError("посылка шипит")


async def dispatch(n, workers=2, capacity=3):
    queue = asyncio.Queue(maxsize=capacity)
    results = {}

    async def worker():
        while True:
            item = await queue.get()
            try:
                if item is STOP:
                    return
                try:
                    await deliver(item)
                except ValueError:
                    results[item] = "ERROR"
                else:
                    results[item] = "OK"
            finally:
                queue.task_done()

    async with asyncio.TaskGroup() as group:
        for _ in range(workers):
            group.create_task(worker())

        async for number in parcels(n):
            await queue.put(number)

        for _ in range(workers):
            await queue.put(STOP)

        await queue.join()

    return results
