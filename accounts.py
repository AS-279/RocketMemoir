import sqlite3
import bcrypt
import files

AccountLim = 1
FileLimit = None



db = sqlite3.connect("info.db")
db.executescript(
"""
    CREATE TABLE IF NOT EXISTS users (
        username   TEXT PRIMARY KEY NOT NULL,
        pw_hashed  BLOB NOT NULL
    );

    CREATE TABLE IF NOT EXISTS information (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        origin     TEXT DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS file_info (
    owner   PRIMARY KEY TEXT,
    path    PRIMARY KEY TEXT NOT NULL
    );
"""
)

def reg_att(u,p)->int:
    hashed_pw = bcrypt.hashpw(p.encode(), bcrypt.gensalt())
    Exist1 = db.execute("SELECT username FROM users WHERE username = ?",(u,)).fetchone()
    limit = db.execute("SELECT COUNT(*) FROM users").fetchone()
    if (bool(Exist1)):
        return 1
    elif limit[0] >= AccountLim:
        return 2
    else:
        db.execute("INSERT INTO users VALUES(?,?)", (u, hashed_pw))
        db.commit()
        return 0


def attempt_login(u,p):
    ret_info = db.execute("SELECT pw_hashed FROM users WHERE username = ?", (u,)).fetchone()
    return bool(ret_info) and bcrypt.checkpw(p.encode(), ret_info[0])




