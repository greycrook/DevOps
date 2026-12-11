import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def portal(log):
    await asyncio.sleep(0)
    gate = {"open": True}
    log.append("open")
    try:
        yield gate
    finally:
        await asyncio.sleep(0)
        gate["open"] = False
        log.append("close")
