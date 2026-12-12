import sqlite3


def connect(path):
    db = sqlite3.connect(path, isolation_level=None, check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.execute("create table if not exists users(email text primary key,password text)")
    db.execute(
        "create table if not exists orders(id integer primary key,owner text,product text,quantity integer)"
    )
    return db
