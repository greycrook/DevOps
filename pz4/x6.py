import sqlite3
from contextlib import closing


def book_trip(db_path, bookings):
    with closing(sqlite3.connect(db_path, autocommit=False)) as con:
        with con:
            for seat, name in bookings:
                con.execute(
                    "INSERT INTO tickets (seat, name) VALUES (?, ?)",
                    (seat, name),
                )
