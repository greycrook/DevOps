def typed_counts(values: list) -> dict:
    result = {}
    for value in values:
        key = (type(value), value)
        result[key] = result.get(key, 0) + 1
    return result
