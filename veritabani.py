import sqlite3
from contextlib import closing

DOSYA = "dersler.db"


def calistir(sorgu, degerler=()):
    with closing(sqlite3.connect(DOSYA)) as db, db:
        return db.execute(sorgu, degerler).fetchall()


def tablo_olustur():
    calistir("""CREATE TABLE IF NOT EXISTS dersler (
        id INTEGER PRIMARY KEY,
        sahip TEXT NOT NULL,
        ad TEXT NOT NULL,
        kredi INTEGER NOT NULL,
        harf TEXT NOT NULL
    )""")