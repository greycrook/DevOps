import asyncio


async def prepare(name, delay, fail, started, cleaned):
    started.append(name)
    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(name)
        return name
    finally:
        cleaned.append(name)


async def main():
    members = [("маг", 0.4, False), ("танк", 0.1, True), ("лекарь", 0.6, False)]

    started = []
    cleaned = []
    try:
        async with asyncio.TaskGroup() as group:
            for name, delay, fail in members:
                group.create_task(prepare(name, delay, fail, started, cleaned))
    except* RuntimeError as errors:
        for error in errors.exceptions:
            print(error)

    started = []
    cleaned = []
    tasks = []
    async with asyncio.TaskGroup() as group:
        for name, delay, _ in members:
            tasks.append(group.create_task(prepare(name, delay, False, started, cleaned)))
    names = [task.result() for task in tasks]
    print(names)
