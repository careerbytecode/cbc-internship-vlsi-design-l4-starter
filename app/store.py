"""Store: every answer the app gives is saved in SQLite (one file, built into Python). Nothing to install."""
import json
import sqlite3
import time


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.execute("CREATE TABLE IF NOT EXISTS answers (id INTEGER PRIMARY KEY, at REAL, input TEXT, output TEXT, label TEXT)")
        self.db.commit()

    def save(self, inp, out):
        cur = self.db.execute("INSERT INTO answers (at, input, output, label) VALUES (?, ?, ?, ?)",
                              (time.time(), json.dumps(inp, sort_keys=True), json.dumps(out, sort_keys=True), str(out.get("label", ""))))
        self.db.commit()
        return cur.lastrowid

    def recent(self, n=10):
        rows = self.db.execute("SELECT id, input, output FROM answers ORDER BY id LIMIT ?", (int(n),)).fetchall()
        return [{"id": i, "input": json.loads(a), "output": json.loads(b)} for i, a, b in rows]

    def count(self, label=None):
        if label is None:
            return self.db.execute("SELECT COUNT(*) FROM answers").fetchone()[0]
        return self.db.execute(f"SELECT COUNT(*) FROM answers WHERE label = '{label}'").fetchone()[0]
