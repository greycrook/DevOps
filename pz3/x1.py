import asyncio


async def brew(name, delay):
    print(f"Готовлю {name}")
    await asyncio.sleep(delay)
    print(f"{name} готов")
    return name


async def make_order(order, concurrent=False):
    if not order:
        return []
    if concurrent:
        tasks = [asyncio.create_task(brew(name, delay)) for name, delay in order]
        return [await task for task in tasks]
    return [await brew(name, delay) for name, delay in order]
