class CryMeta(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        if namespace.get("abstract", False):
            return super().__new__(mcls, name, bases, namespace, **kwargs)
        battle_cry = namespace.get("battle_cry")
        if not isinstance(battle_cry, str) or not battle_cry.strip():
            raise TypeError(f"класс {name} должен объявить battle_cry")
        return super().__new__(mcls, name, bases, namespace, **kwargs)


class Boss(metaclass=CryMeta):
    abstract = True


class Dragon(Boss):
    battle_cry = "Верните мои дедлайны!"
