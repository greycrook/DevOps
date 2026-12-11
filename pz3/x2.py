import asyncio


async def scout(name, delay, gold, finished):
    await asyncio.sleep(delay)
    finished.append(name)
    return name, gold


async def collect_report(routes):
    finished = []
    report = await asyncio.gather(
        *(scout(name, delay, gold, finished) for name, delay, gold in routes)
    )
    return list(report), finished
