import asyncio


class TicketOffice:
    def __init__(self, tickets):
        self.tickets = tickets
        self._lock = asyncio.Lock()

    async def buy(self):
        async with self._lock:
            if self.tickets == 0:
                return False
            await asyncio.sleep(0)
            self.tickets -= 1
            return True
