import unicodedata


def unique_nicknames(names: list[str]) -> list[str]:
    seen = set()
    result = []
    for name in names:
        normalized = unicodedata.normalize("NFC", name.strip().casefold())
        if not normalized or normalized in seen:
            continue
        seen.add(normalized)
        result.append(normalized)
    return result
