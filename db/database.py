import sqlite3


class Database:
    def __init__(self, db_path: str):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row

    def fetch_one(self, query: str, params: tuple = ()):
        cur = self.conn.execute(query, params)
        return cur.fetchone()

    def fetch_all(self, query: str, params: tuple = ()):
        cur = self.conn.execute(query, params)
        return cur.fetchall()

    def close(self):
        self.conn.close()
