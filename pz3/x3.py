import asyncio


async def teleport_all(passengers, limit=3):
    if limit < 1:
        raise ValueError
    semaphore = asyncio.Semaphore(limit)
    active = 0
    peak = 0

    async def travel(name):
        nonlocal active, peak
        async with semaphore:
            active += 1
            peak = max(peak, active)
            try:
                await asyncio.sleep(0.1)
            finally:
                active -= 1
        return name

    tasks = [asyncio.create_task(travel(name)) for name in passengers]
    arrived = [await task for task in tasks]
    return arrived, peak
