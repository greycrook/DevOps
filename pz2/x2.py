class Dungeon:
    def __init__(self, rooms):
        self._rooms = tuple(rooms)

    def __iter__(self):
        return DungeonIterator(self._rooms)


class DungeonIterator:
    def __init__(self, rooms):
        self._rooms = rooms
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._rooms):
            raise StopIteration
        room = self._rooms[self._index]
        self._index += 1
        return room
