import sqlite3
import bcrypt
import files

AccountLim = 2
FileLimit = None


info_tables = [
    """CREATE TABLE IF NOT EXISTS users (
        username   TEXT PRIMARY KEY DEFAULT 'ALL',
        pw_hashed  BLOB NOT NULL
    );""",

    """CREATE TABLE IF NOT EXISTS file_info (
        file_path          TEXT NOT NULL,
        file_name          TEXT UNIQUE,
        file_id            INT PRIMARY KEY,
        file_scores        DOUBLE,
        file_owner         TEXT,
        CONSTRAINT fk_owner
        FOREIGN KEY(file_owner)
        REFERENCES users(username)
        ON DELETE CASCADE
    );"""  
]


db = sqlite3.connect("info.db")
cursor = db.cursor()


for tables in info_tables:
    cursor.execute(tables)
#Curr_accounts = cursor.execute("SELECT COUNT(*) FROM users").fetchone()[0]


def del_lookup(u,p) -> int:
    if (attempt_login(u,p)):
        cursor.execute("DELETE FROM users WHERE username = ?", (u,))
        return 0
    elif not attempt_login(u,p):
        return 2
    else:
        return 1


def reg_att(u,p)->int:
    hashed_pw = bcrypt.hashpw(p.encode(), bcrypt.gensalt())
    Exist1 = cursor.execute("SELECT username FROM users WHERE username = ?",(u,)).fetchone()
    limit = cursor.execute("SELECT COUNT(*) FROM users").fetchone()

    if (bool(Exist1)):
        return 1
    elif limit[0] == AccountLim:
        return 2
    else:
        cursor.execute("INSERT INTO users VALUES(?,?)", (u, hashed_pw))
        cursor.connection.commit()
        return 0


def attempt_login(u,p):
    ret_info = cursor.execute("SELECT pw_hashed FROM users WHERE username = ?", (u,)).fetchone()
    return bool(ret_info) and bcrypt.checkpw(p.encode(), ret_info[0])
