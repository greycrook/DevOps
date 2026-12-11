def boss_settings(config: dict) -> dict:
    result = {}
    defaults = {"hp": 100, "nickname": "Гоблин", "friendly_fire": True}
    for key, default in defaults.items():
        value = config.get(key)
        result[key] = default if value is None else value
    return result
