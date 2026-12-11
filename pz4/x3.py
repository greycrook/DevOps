from contextlib import contextmanager


@contextmanager
def temporary_settings(settings, **changes):
    original = {key: (key in settings, settings.get(key)) for key in changes}
    settings.update(changes)
    try:
        yield settings
    finally:
        for key, (existed, value) in original.items():
            if existed:
                settings[key] = value
            else:
                settings.pop(key, None)
