import asyncio


async def probe(name, delay, mode):
    await asyncio.sleep(delay)
    if mode == "error":
        raise ConnectionError
    return "pong"


async def check_one(service, timeout=0.2):
    name, delay, mode = service
    try:
        async with asyncio.timeout(timeout):
            await probe(name, delay, mode)
    except TimeoutError:
        return name, "TIMEOUT"
    except ConnectionError:
        return name, "ERROR"
    return name, "OK"


async def audit(services, timeout=0.2):
    return list(await asyncio.gather(*(check_one(service, timeout) for service in services)))
