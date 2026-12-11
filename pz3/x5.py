import asyncio


scenarios = {
    "сундук": ["temporary", "temporary", "ok"],
    "замок": ["forbidden"],
    "мост": ["temporary", "temporary", "temporary"],
}

attempt_log = []


async def request(name, attempt):
    await asyncio.sleep(0.03)
    answers = scenarios[name]
    result = answers[attempt - 1] if attempt <= len(answers) else answers[-1]
    if result == "ok":
        return "добыча: " + name
    if result == "temporary":
        raise ConnectionError
    raise PermissionError


async def retry(name, attempts=3, base_delay=0.05):
    if attempts < 1:
        raise ValueError
    attempt_log.clear()
    for attempt in range(1, attempts + 1):
        attempt_log.append(attempt)
        try:
            return await request(name, attempt)
        except ConnectionError:
            if attempt == attempts:
                raise
        except (PermissionError, asyncio.CancelledError):
            raise
        await asyncio.sleep(base_delay * (2 ** (attempt - 1)))
