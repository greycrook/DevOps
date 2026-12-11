import asyncio


def _count_bloom_lines(path: str) -> int:
    count = 0
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip().startswith("BLOOM:"):
                count += 1
    return count


async def line_counts(
    paths: list[str],
    limit: int,
) -> list[tuple[str, int | None]]:
    if type(limit) is not int or limit < 1:
        raise ValueError("limit должен быть целым числом не меньше 1")

    semaphore = asyncio.Semaphore(limit)

    async def count_one(path: str) -> tuple[str, int | None]:
        async with semaphore:
            try:
                count = await asyncio.to_thread(_count_bloom_lines, path)
            except FileNotFoundError:
                return path, None
            return path, count

    return await asyncio.gather(*(count_one(path) for path in paths))
