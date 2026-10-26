import sqlite3
import bcrypt
import files

db = sqlite3.connect("info.db")
db.executescript(
"""
    CREATE TABLE IF NOT EXISTS users (
        username    TEXT PRIMARY KEY,
        pw_hashed     BLOB NOT NULL
    );
    CREATE TABLE IF NOT EXISTS information (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        origin     TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """
)


def attempt_login(u,p):
    ret_info = db.execute("SELECT pw_hashed FROM users WHERE username = ?"(u,)).fetchone()
    return bool(ret_info) and bcrypt.checkpw(p.encode(), ret_info[0])




